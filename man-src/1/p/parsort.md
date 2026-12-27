---
title: "parsort(1)"
name: "parsort"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsort/"
description: "parsort – Sort (big files) in parallel"
---

<p>parsort – Sort (big files) in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>parsort options for sort</code></pre><h2>DESCRIPTION</h2>
<p><b>parsort</b> uses GNU <b>sort</b> to sort in parallel. It works just like <b>sort</b> but faster on inputs with more than 1 M lines, if you have a multicore machine.</p>
<p>Hopefully these ideas will make it into GNU <b>sort</b> in the future.</p> <h2>OPTIONS</h2>
<p>Same as <b>sort</b>. Except:</p>
<dl> 
<dt><b>--parallel=</b><i>N</i></dt> 
<dd>Change the number of sorts run concurrently to <i>N</i>. <i>N</i> will be increased to number of files if <b>parsort</b> is given more than <i>N</i> files.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sort files:</p>

<pre>  parsort *.txt &gt; sorted.txt
</pre>
<p>Sort stdin (standard input) numerically:</p>

<pre>  cat numbers | parsort -n &gt; sorted.txt
</pre> <h2>PERFORMANCE</h2>
<p><b>parsort</b> is faster on files than on stdin (standard input), because different parts of a file can be read in parallel.</p>
<p>On a 48 core machine you should see a speedup of 3x over <b>sort</b>.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2020-2024 Ole Tange, http://ole.tange.dk and Free Software Foundation, Inc.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2012 Free Software Foundation, Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>DEPENDENCIES</h2>
<p><b>parsort</b> uses <b>sort</b>, <b>bash</b>, and <b>parallel</b>.</p> <h2>SEE ALSO</h2>
<p><b>sort</b></p>
