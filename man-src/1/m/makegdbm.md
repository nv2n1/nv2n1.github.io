---
title: "makegdbm(1)"
name: "makegdbm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makegdbm/"
description: "makegdbm – Make a GDBM database from stdin"
---

<p>makegdbm – Make a GDBM database from stdin</p> <h2>SYNOPSIS</h2>
<pre><code>makegdbm [options] gdbmname</code></pre><h2>DESCRIPTION</h2>
<p><b>makegdbm</b> allows a GBDM database to be formed from input read from stdin. <b>gdbmname</b> is the name of the GBDM database to create, ususally the name of this file will end in .db. If the file allready exists is will be overwritten. The format of the input is key, value pairs separated by a colon (:).</p>
<p>Example:</p>
<p>this is a key:this is a value</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help:</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-u, --undo:</b></dt> 
<dd>Print content of database file, one entry a line.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-gdbm/">gdbm</a>(3)</p> <h2>AUTHOR</h2>
<p>Horms &lt;horms@verge.net.au&gt;</p>
