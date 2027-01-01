---
title: "ibwrtf(3)"
name: "ibwrtf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibwrtf/"
description: "ibwrtf – write data bytes from file (board or device)"
---

<p>ibwrtf – write data bytes from file (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibwrtf(int ud, const char *file_path);</code></pre><h2>DESCRIPTION</h2>
<p>ibwrtf() is similar to ibwrt() except that the data to be written is taken from a file instead of an array in memory. <i>file_path</i> specifies the file, which is written byte for byte onto the bus.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
