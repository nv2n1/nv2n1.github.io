---
title: "nfc-anticol(1)"
name: "nfc-anticol"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-anticol/"
description: "nfc-anticol – Demonstration of NFC anti-collision command line tool based on libnfc"
---

<p>nfc-anticol – Demonstration of NFC anti-collision command line tool based on libnfc</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-anticol</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-anticol</b> is an anti-collision demonstration tool for ISO/IEC 14443-A tags, performed by custom constructed frames. The first frame must be a short frame which is only 7 bits long. Commercial SDK's often don't support a feature to send frames that are not a multiple of 8 bits (1 byte) long. This makes it impossible to do the anti-collision yourself. The developer has to rely on closed proprietary software and should hope it does not contain vulnerabilities during the anti-collision phase. Performing the anti-collision using custom frames could protect against a malicious tag that, for example, violates the standard by sending frames with unsupported lengths. Note that this is only a demonstration tool, which can not handle multiple tags as real life anti-collisions with multiple tags generate &quot;messy&quot; bits which are neither 0 nor 1.</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
