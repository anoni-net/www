---
title: QR Code Frame Stream Format and Capacity Trade-offs
description: How the docs site's QR code frame stream splits a file into frames, the byte layout of each frame, and how resolution and glare tests set its five sizes.
date: 2026-12-24
---

Some computers are kept offline on purpose, such as a machine that only stores keys or makes signatures. Plugging in a USB stick breaks the isolation that is the reason for having one. The docs site's [QR code frame stream](docs:utils/qr-stream/) lets one device play a file as a sequence of QR codes while another collects them with its camera, with no network, pairing or server on either side. Hardware wallets use the same kind of air-gapped transfer to have an offline device sign a transaction.

This page is for anyone who wants to implement the other end, or to check what the tool does. How to use it, and what file sizes suit it, are on the tool page.

## Transfer steps

<ol class="flow" aria-label="Steps from choosing a file to receiving all of it">
  <li><span class="n" aria-hidden="true">1</span><span class="b"><b>Compress and hash</b><span class="d">Take the SHA-256 of the original, and send a deflate-raw version instead if it is smaller</span></span></li>
  <li><span class="n" aria-hidden="true">2</span><span class="b"><b>Split</b><span class="d">Cut the data to the chosen size. Frame 0 holds the file details, and frames from 1 hold the content</span></span></li>
  <li><span class="n" aria-hidden="true">3</span><span class="b"><b>Play</b><span class="d">Draw each frame as a QR code and loop through them on screen</span></span></li>
  <li><span class="n" aria-hidden="true">4</span><span class="b"><b>Receive</b><span class="d">Check the CRC of each frame read and store it by number, in any order. Missed frames come round again</span></span></li>
  <li class="ok"><span class="n" aria-hidden="true">✓</span><span class="b"><b>Reassemble and verify</b><span class="d">Join the frames by number, decompress, and compare the SHA-256</span></span></li>
</ol>

## Byte layout of a frame

QR codes can pack data in several ways. The frame stream uses byte mode, which takes arbitrary bytes, so archives and signature files work as well as text.

| Offset | Size | Field |
|---|---|---|
| 0 | 1 | `0xA1`, marker and version |
| 1–2 | 2 | sessionId, random, used to notice that the sender switched files |
| 3–4 | 2 | Total number of frames, including frame 0 |
| 5–6 | 2 | This frame's number |
| 7 on | variable | Content |
| Last 2 | 2 | CRC-16/CCITT-FALSE over every byte before it |

Frame 0 carries a piece of JSON:

- `n`: file name
- `s`: original size
- `c`: number of bytes actually sent, omitted when uncompressed
- `h`: SHA-256 of the original file
- `z`: whether deflate-raw compression was used

When the sessionId or the total changes, the receiver has to discard everything collected so far and start again. Without that check, frames from two files mix together into a file nobody sent.

### What the CRC is for

QR codes have their own error correction, so misreads are rare. With a 2-byte CRC, a misread frame is dropped on the spot and collected again on the next pass. Without it, the problem only shows up once every frame is in and the SHA-256 does not match, with no way to tell which frame was wrong, and the whole file has to be received again.

## The five sizes

| Setting | QR version | Modules | Error correction | Content per frame |
|---|---|---|---|---|
| Small | `10` | 57 × 57 | M | 204 bytes |
| Medium (default) | `15` | 77 × 77 | M | 403 bytes |
| Large | `20` | 97 × 97 | L | 849 bytes |
| Extra large | `25` | 117 × 117 | L | 1,264 bytes |
| Maximum | `40` | 177 × 177 | L | 2,944 bytes |

The QR specification tops out at 2,953 bytes, at version 40 and level L. Subtracting 9 bytes of header and CRC gives the 2,944 of the Maximum setting. Higher settings have smaller modules, which are harder for a camera to resolve. Resolution limits the version, and glare decides the error correction level.

## Resolution limits

Decoding depends on how many pixels each module takes up in the camera image. In a simulation at version 25, every attempt succeeded at 5.1 pixels per module and none did at 4.1. Levels L and M gave the same result, because at low resolution the whole code becomes unreadable and error correction has nothing to work with.

The tool used to scale the camera image down to 1280 pixels wide, which leaves a height of only 720. Version 40 with its quiet zone is 185 modules across, so a code filling the height of the image gets fewer than 4 pixels per module. At 1920 × 1080 it gets about 5.8. These are the results in a real browser with a 1080p image, five attempts per version:

| Version | Modules | Content per frame | 1280 wide | 1920 wide |
|---|---|---|---|---|
| `25` | 117 × 117 | 1,264 bytes | 5 of 5 | 5 of 5 |
| `30` | 137 × 137 | 1,723 bytes | 5 of 5 | 5 of 5 |
| `35` | 157 × 157 | 2,294 bytes | 0 of 5 | 5 of 5 |
| `40` | 177 × 177 | 2,944 bytes | 0 of 5 | 5 of 5 |

Decoding one image takes about 70 milliseconds at 1920 wide and about 40 at 1280. The receiver starts at 1280 and moves to 1920 only after repeated failures, so the lower settings keep a higher scan rate. A device whose camera cannot capture 1080p will collect nothing at the Maximum setting and needs the next one down.

## Glare and error correction

Error correction protects against local damage, such as the white patch left by a ceiling light reflecting off the screen. The table simulates a white patch covering part of the code, with 25 attempts per cell, and shows the share that decoded:

| Version | Level | No glare | 5% covered | 10% covered | 15% covered |
|---|---|---|---|---|---|
| `20` | L | 100% | 100% | 0% | 0% |
| `20` | M | 100% | 100% | 44% | 0% |
| `25` | L | 100% | 96% | 0% | 0% |
| `25` | M | 100% | 100% | 92% | 0% |

At the same version, L fits about 28% more content than M. In exchange it tolerates less glare, and fails completely with a tenth of the code covered.

- **Large, Extra large and Maximum use L**: people choose these for speed, and they need good light and distance anyway
- **Small and Medium use M**: these are what people fall back to when nothing is being read, so they keep more tolerance for glare

The simulation covers defocus, sensor noise and glare. It leaves out moiré, perspective distortion and hand shake, so real conditions are worse than the table.

## No fountain code

Frames play in a loop, so a missed frame has to wait for the next pass, and in poor conditions a transfer can take three or four passes. A fountain code would shorten the wait, because any sufficiently large set of frames is enough to rebuild the file. The frame stream does not use one because its format cannot be checked by hand, and the tool is meant to let anyone inspect what was sent. In the current format, joining the content by frame number gives you the file.

## Code and tests

Encoding uses [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) and decoding uses [jsQR](https://github.com/cozmo/jsQR), both unmodified. The rest of the code and its tests are in anoni-net/docs:

- [`docs/zh-TW/js/qrstream.js`](https://github.com/anoni-net/docs/blob/main/docs/zh-TW/js/qrstream.js): splitting, reassembly and the interface
- [`tools/test_qrstream.mjs`](https://github.com/anoni-net/docs/blob/main/tools/test_qrstream.mjs): tests for missing frames, reordering, altered bytes and switching files midway
- [`tools/measure_qrstream_density.mjs`](https://github.com/anoni-net/docs/blob/main/tools/measure_qrstream_density.mjs): the resolution and glare simulation, last rerun in December 2026

## Related reading

- [QR code frame stream](docs:utils/qr-stream/): the tool itself and how to use it
- [Technical Design of Offline Reading and Local Encryption on the Docs Site](/articles/offline-first-docs/): encryption and offline design in the same set of tools
- [Gears File Workbench and Its Local-Processing Design](/articles/gears-local-first/): processing files in the browser
