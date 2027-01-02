---
title: "icebram(1)"
name: "icebram"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icebram/"
description: "icebram – Replace BRAM initialization data in a .asc file"
---

<p><b>icebram </b>- Replace BRAM initialization data in a .asc file <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>icebram [options] &lt;from_hexfile&gt; &lt;to_hexfile&gt;
icebram [options] -g &lt;width&gt; &lt;depth&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Replace BRAM initialization data in a .asc file. This can be used for example to replace firmware images without re-running synthesis and place&amp;route.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-g</b></b></dt> 
<dd>generate a hex file with random contents. use this to generate the hex file used during synthesis, then use the same file as &lt;from_hexfile&gt; later.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>verbose (repeat to increase verbosity)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>icepack</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>
