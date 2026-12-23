---
title: "rwarray(3)"
name: "rwarray"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rwarray/"
description: "writea, reada, writeall, readall – write and read gawk arrays to/from files"
---

<p>writea, reada, writeall, readall – write and read gawk arrays to/from files</p> <h2>SYNOPSIS</h2>
<p>@load "rwarray"</p><pre><code>ret = writea(file, array)
  
  ret = reada(file, array)
  
  ret = writeall(file)
  
  ret = readall(file)</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rwarray</i> extension adds functions named <b>writea()</b>, <b>reada()</b>, <b>writeall()</b>, and <b>readall()</b>, as follows.</p>
<dl> 
<dt><b>writea()</b></dt> 
<dd>This function takes a string argument, which is the name of the file to which dump the array, and the array itself as the second argument. <b>writea()</b> understands multidimensional arrays. It returns one on success, or zero upon failure.</dd> 
<dt><b>reada()</b></dt> 
<dd>is the inverse of <b>writea()</b>; it reads the file named as its first argument, filling in the array named as the second argument. It clears the array first. Here too, the return value is one on success and zero upon failure.</dd> 
<dt><b>writeall()</b></dt> 
<dd>This function takes a string argument, which is the name of the file to which dump the state of all variables. Calling this function is completely equivalent to calling <b>writea()</b> with the second argument equal to <b>SYMTAB</b>. It returns one on success, or zero upon failure.</dd> 
<dt><b>readall()</b></dt> 
<dd>This function takes a string argument, which is the name of the file from which to read the contents of various global variables. For each variable in the file, the data is loaded unless the variable already exists. If the variable already exists, the data for that variable in the file is ignored. It returns one on success, or zero upon failure.</dd>
</dl> <h2>NOTES</h2>
<p>The array created by <b>reada()</b> is identical to that written by <b>writea()</b> in the sense that the contents are the same. However, due to implementation issues, the array traversal order of the recreated array will likely be different from that of the original array. As array traversal order in AWK is by default undefined, this is not (technically) a problem. If you need to guarantee a particular traversal order, use the array sorting features in <i>gawk</i> to do so.</p>
<p>The file contains binary data. All integral values are written in network byte order. However, double precision floating-point values are written as native binary data. Thus, arrays containing only string data can theoretically be dumped on systems with one byte order and restored on systems with a different one, but this has not been tried.</p> <h2>EXAMPLE</h2>
<pre>@load &quot;rwarray&quot;
...
ret = writea(&quot;arraydump.bin&quot;, array)
...
ret = reada(&quot;arraydump.bin&quot;, array)
...
ret = writeall(&quot;globalstate.bin&quot;)
...
ret = readall(&quot;globalstate.bin&quot;)</pre> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i>filefuncs</i>(3am), <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>inplace</i>(3am), <i>ordchr</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>readfile</i>(3am), <i>revoutput</i>(3am), <i><a href="/docs/linux/man/3-time/">time</a></i>(3am).</p> <h2>AUTHOR</h2>
<p>Arnold Robbins, <b>arnold@skeeve.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2018, 2022 Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
