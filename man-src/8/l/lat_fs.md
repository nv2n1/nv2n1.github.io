---
title: "lat_fs(8)"
name: "lat_fs"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_fs/"
description: "lat_fs – measure file system create/delete performance"
---

<p>lat_fs – measure file system create/delete performance</p> <h2>SYNOPSIS</h2>
<pre><code>lat_fs [ dir ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_fs</b> is a program that creates a number of small files in the current working directory and then removes the files. Both the creation and removal of the files is timed.</p> <h2>OPTIONS</h2>
<p>If <i>dir</i> is specified, <b>lat_fs</b> will change to that directory first and do the creates and deletes there. Otherwise the creates and deletes are done in $PWD.</p> <h2>OUTPUT</h2>
<p>The results are in terms of creates per second and deletes per second as a function of file size. The output is in 4 column form and is the size of the file, the number created, the creations per second, and the removals per second. Output format looks like:</p>

<pre>0k      500     1304    2740
1k      500     904     1663
4k      500     861     1647
10k     500     674     1516</pre> <h2>SEE ALSO</h2>
<p>lmbench(8).</p>
