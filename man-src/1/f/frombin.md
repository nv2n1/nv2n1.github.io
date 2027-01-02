---
title: "frombin(1)"
name: "frombin"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frombin/"
description: "frombin – convert macbinary files into normal files"
---

<p>frombin – convert macbinary files into normal files</p> <h2>SYNOPSIS</h2>
<pre><code>frombin macbinaryfile...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>frombin</b> reads a series of macbinary files and unwraps them. On the mac it will produce a file similar to the original one. On non-macs it will create (up to) three files, one for the data fork (called &lt;filename&gt;.data), one for the resource fork (called &lt;filename&gt;.rsrc) and one containing random information in a human readable format (called &lt;filename&gt;.info).</p> <h2>AUTHOR</h2>
<p>George Williams (gww@silcom.com).</p>
