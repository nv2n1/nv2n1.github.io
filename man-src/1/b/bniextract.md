---
title: "bniextract(1)"
name: "bniextract"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bniextract/"
description: "bniextract – extract a directory of Targa icon files from a Battle.net icon file"
---

<p>bniextract – extract a directory of Targa icon files from a Battle.net icon file</p> <h2>SYNOPSIS</h2>
<pre><code>bniextract [options] [--] bnifile outputdir</code></pre><h2>DESCRIPTION</h2>
<p><b>bniextract</b> is a simple program which will convert a single Battle.net icon file into a directory with a text file named <i>bniindex.lst</i> and associated Targa image file. If <i>bnifile</i> is specified as &quot;-&quot;, the standard input will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print its version number and exit.</dd> 
<dt><b>--</b></dt> 
<dd>Signal end of options. Any further arguments will be treated as filenames even if they begin with a &quot;-&quot;.</dd>
</dl> <h2>NOTES</h2>
<p>The current version is available with the bnetd distribution at:</p>

<p><i>http://www.bnetd.org/</i></p> <h2>BUGS</h2>
<p>The purpose of some of the fields in the BNI format are not known. Only true-color formats are currently supported.</p> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1), <b>bni2tga</b>(1), <b>bnibuild</b>(1), <b>bnilist</b>(1), <b>tgainfo</b>(1)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Marco Ziech (<i>mmz@gmx.net</i>) and</dt> 
<dd>Ross Combs (<i>ross@bnetd.org</i>)</dd>
</dl>
