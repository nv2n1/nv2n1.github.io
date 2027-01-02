---
title: "nfc-jewel(1)"
name: "nfc-jewel"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-jewel/"
description: "nfc-jewel – Jewel command line tool"
---

<p>nfc-jewel – Jewel command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-jewel r|w DUMP</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-jewel</b> is a Jewel tool that allows one to read or write a tag data to/from a <i>DUMP</i> file.</p>
<p>Jewel tag by Broadcom, previously Innovision, uses a binary Dump file to store data for all sectors.</p>
<p>Be cautious that some parts of a Jewel memory can be written only once and some parts are used as lock bits, so please read the tag documentation before experimenting too much!</p>
 <h2>OPTIONS</h2>
<p><b>r</b> | <b>w</b> Perform read from ( <b>r</b> ) or write to ( <b>w</b> ) card.</p>
<dl> 
<dt><i>DUMP</i></dt> 
<dd>JeWel Dump (JWD) used to write (card to JWD) or (JWD to card)  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p>
 <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;, <br/> Romuald Conty &lt;romuald@libnfc.org&gt;.</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
