---
title: "nfc-emulate-forum-tag2(1)"
name: "nfc-emulate-forum-tag2"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-emulate-forum-tag2/"
description: "nfc-emulate-forum-tag2 – NFC Forum tag type 2 emulation command line demonstration tool"
---

<p><code>nfc-emulate-forum-tag2</code> – NFC Forum tag type 2 emulation command line demonstration tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfc-emulate-forum-tag2</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfc-emulate-forum-tag2</code> is a demonstration tool that emulates a NFC-Forum Tag Type 2 with NDEF content.</p>
<p>Some devices compliant with NFC-Forum Tag Type 2 can be used with this example, in read mode only.</p> <h2>IMPORTANT</h2>
<p>This example has been developed using PN533 USB hardware as target and Google Nexus S phone as initiator.</p>
<p>This is know to NOT work with Nokia 6212 Classic and could fail with several NFC Forum compliant devices due to the following reasons:</p>
<p>- The emulated target has only a 4-byte UID while most devices assume a Tag Type 2 has always a 7-byte UID (as a real Mifare Ultralight tag);</p>
<p>- The chip is emulating an ISO/IEC 14443-3 tag, without any hardware helper. If the initiator have too strict timeouts for software-based emulation (which is usually the case), this example will fail. This is not a bug and we can't do anything using this hardware (PN531/PN533).</p>
<p>ACR122 devices (like touchatag, etc.) can be used by this example, but if something goes wrong, you will have to unplug/replug your device. This is not a <i>libnfc's</i> bug, this problem is due to ACR122's internal MCU in front of NFC chip (PN532).</p> <h2>BUGS</h2>
<p>Please report any bugs on the <i>libnfc</i> issue tracker at: <i>https://github.com/nfc-tools/libnfc/issues</i></p> <h2>LICENCE</h2>
<p><i>libnfc</i> is licensed under the GNU Lesser General Public License (LGPL), version 3. <i>libnfc-utils</i> and <i>libnfc-examples</i> are covered by the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult ⟨roel@libnfc.org⟩ <br/> Romain Tartière ⟨romain@libnfc.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
<p>This manual page was written by Romuald Conty. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
