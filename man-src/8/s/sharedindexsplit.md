---
title: "sharedindexsplit(8)"
name: "sharedindexsplit"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sharedindexsplit/"
description: "sharedindexsplit – Splits a shared index file into multiple ones"
---

<p>sharedindexsplit – Splits a shared index file into multiple ones</p> <h2>SYNOPSIS</h2>
<pre><code>sharedindexsplit directory [ number ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><i>directory</i></dt> 
<dd>The directory where the shared index files should be created.</dd> 
<dt><i>number</i></dt> 
<dd>The number of characters to consider when splitting the index file.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>sharedindexsplit</b> takes a list of accounts from standard input and splits them into multiple shared index files based on the first character of the username or, if the second argument is given, on that number of characters.</p>
<p>The full documentation of shared folders with courier-imap and sqwebmail is located at <i>/usr/share/doc/courier-base/README.sharedfolders.txt.gz</i>.</p> <h2>SEE ALSO</h2>
<p>authenumerate(8), sharedindexinstall(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Willi Mann &lt;willi@wm1.at&gt; for the Debian GNU/Linux system.</p>
