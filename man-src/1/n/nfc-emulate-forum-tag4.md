---
title: "nfc-emulate-forum-tag4(1)"
name: "nfc-emulate-forum-tag4"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-emulate-forum-tag4/"
description: "nfc-emulate-forum-tag4 – NFC Forum tag type 4 emulation command line demonstration tool"
---

<p><code>nfc-emulate-forum-tag4</code> – NFC Forum tag type 4 emulation command line demonstration tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfc-emulate-forum-tag4</code></td> <td>[-1] [infile [outfile]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfc-emulate-forum-tag4</code> is a demonstration tool that emulates a NFC Forum tag type 4 v2.0 (or v1.0) with NDEF content.</p>
<p><var>-1</var> can be provided to force old Tag Type 4 version 1.0 behavior.</p>
<p><var>infile</var> is the file which contains NDEF message you want to share with the NFC-Forum compliant initiator device (e.g. Nokia 6212 Classic for a v1.0 tag)</p>
<p>If you want to save a shared content by the initiator device, we have to give <var>outfile</var> argument to point where the NDEF message will be saved.</p>
<p>This example uses the hardware capability of PN532 to handle ISO/IEC 14443-4 low-level frames like RATS/ATS, WTX, etc.</p>
<p>All devices compliant with NFC-Forum Tag Type 4 (Version 2.0 or 1.0) can be used with this example in read-write mode.</p>
<p>If no argument is given, a default NDEF file is available.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>You can specify the same <var>infile</var> and <var>outfile</var></p> <h2>IMPORTANT</h2>
<p>Only PN532 equipped devices can use this example. (e.g. PN532 breakout board)</p>
<p>ACR122 devices (like touchatag, etc.) can be used by this example, but if something goes wrong, you will have to unplug/replug your device. This is not a <i>libnfc's</i> bug, this problem is due to ACR122's internal MCU in front of NFC chip (PN532).</p> <h2>BUGS</h2>
<p>Please report any bugs on the <i>libnfc</i> issue tracker at: <i>https://github.com/nfc-tools/libnfc/issues</i></p> <h2>LICENCE</h2>
<p><i>libnfc</i> is licensed under the GNU Lesser General Public License (LGPL), version 3. <i>libnfc-utils</i> and <i>libnfc-examples</i> are covered by the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult ⟨roel@libnfc.org⟩ <br/> Romain Tartière ⟨romain@libnfc.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
<p>This manual page was written by Romuald Conty. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
