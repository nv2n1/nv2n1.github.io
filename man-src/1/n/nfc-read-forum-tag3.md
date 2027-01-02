---
title: "nfc-read-forum-tag3(1)"
name: "nfc-read-forum-tag3"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-read-forum-tag3/"
description: "nfc-read-forum-tag3 – Extract NDEF Message from a NFC Forum Tag Type 3"
---

<p>nfc-read-forum-tag3 – Extract NDEF Message from a NFC Forum Tag Type 3</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-read-forum-tag3 [ -q ] -o FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-read-forum-tag3</b> This utility extracts (if available) NDEF Messages contained in a NFC Forum Tag Type 3 to <i>FILE</i></p> <h2>OPTIONS</h2>
<p><b>-o</b> <i>FILE</i> : output extracted NDEF Message to <i>FILE</i> (use <b>-o -</b> to output to stdout)</p>
<p><b>-q</b> : be quiet, don't display Attribute Block parsing info</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;, <br/> Romain Tartière &lt;romain@libnfc.org&gt;, <br/> Romuald Conty &lt;romuald@libnfc.org&gt;.</p>
<p>This manual page was written by Audrey Diacre &lt;adiacre@il4p.fr&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
