---
title: "ibrdf(3)"
name: "ibrdf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrdf/"
description: "ibrdf – read data bytes to file (board or device)"
---

<p>ibrdf – read data bytes to file (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrdf(int ud, const char *file_path);</code></pre><h2>DESCRIPTION</h2>
<p>ibrdf() is similar to ibrd() except that the data bytes read are stored in a file instead of an array in memory. <i>file_path</i> specifies the save file. If the file already exists, the data will be appended onto the end of the file.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
