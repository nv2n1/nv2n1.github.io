---
title: "tgainfo(1)"
name: "tgainfo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tgainfo/"
description: "tgainfo – display information about a Targa image"
---

<p>tgainfo – display information about a Targa image</p> <h2>SYNOPSIS</h2>
<pre><code>tgainfo [options] [--] [tgafile]</code></pre><h2>DESCRIPTION</h2>
<p><b>tgainfo</b> is a simple program which will display information from the TGA header. This information may be useful for determining if a file is in the correct format for <b>bnibuild</b>(1) or other programs.</p>
<p>If <i>tgafile</i> is not specified or is specified as &quot;-&quot;, the standard input will be used.</p> <h2>OPTIONS</h2>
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
<p>Only a subset of all the possible Targa formats are recognized properly.</p> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1), <b>bni2tga</b>(1), <b>bnibuild</b>(1), <b>bniextract</b>(1), <b>bnilist</b>(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Ross Combs (<i>ross@bnetd.org</i>)</dt> 

</dl>
