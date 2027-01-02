---
title: "nfc-relay(1)"
name: "nfc-relay"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-relay/"
description: "nfc-relay – Relay attack command line tool based on libnfc"
---

<p>nfc-relay – Relay attack command line tool based on libnfc</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-relay</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-relay</b> is a utility that demonstrates a relay attack.</p>
<p>This tool requires two NFC devices. One device (configured as target) will emulate an ISO/IEC 14443 type A tag, while the second device (configured as initiator) will act as a reader. The genuine tag can be placed on the second device (initiator) and the tag emulator (target) can be placed close to the original reader. All communication is now relayed and shown in the screen on real-time.</p>
<p>This tool has the same issues regarding timing as <b>nfc-emulate-uid</b> has, therefore we advise you to try it against e.g. an OmniKey CardMan 5321 reader.</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
