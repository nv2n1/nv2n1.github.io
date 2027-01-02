---
title: "nfc-emulate-tag(1)"
name: "nfc-emulate-tag"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-emulate-tag/"
description: "nfc-emulate-tag – Simple tag emulation command line demonstration tool"
---

<p>nfc-emulate-tag – Simple tag emulation command line demonstration tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-emulate-tag</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-emulate-tag</b> is a simple tag emulation tool that demonstrates how emulation can be done using libnfc.</p>
<p>Currently, this tool partially emulates a Mifare Mini: it is detected as Mifare Mini but internal MIFARE proprietary commands are not yet implemented.</p>
<p>To be able to emulate a target, there are two main parts: <br/> - communication: handle modulation, anticollision, etc. <br/> - computation: process commands (input) and produce results (output).</p>
<p>This demonstration tool proposes a logical structure to handle communication and a simple function to deal with computation.</p>
<p>To improve the target capabilities, we can now implement more allowed commands in a single function: target_io()</p>
<p>Please note that, due to timing issues, it is very difficult to implement an ISO14443-4 tag this way: RATS request expects a quick ATS answer. By the way, even if you implement another kind of tag, timing issues are often the source of problems like CRC or parity errors. The OmniKey CardMan 5321 is known to be very large on timings and is a good choice if you want to experiment with this emulator with a tolerant reader.</p>
 <h2>IMPORTANT</h2>
<p>ACR122 devices (like touchatag, etc.) can be used by this example (with probably timing issue), but if something goes wrong, you will have to unplug/replug your device. This is not a <b>libnfc's</b> bug, this problem is due to ACR122's internal MCU in front of NFC chip (PN532).</p> <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Romuald Conty &lt;romuald@libnfc.org&gt;</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
