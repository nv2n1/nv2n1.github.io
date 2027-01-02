---
title: "bni2tga(1)"
name: "bni2tga"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bni2tga/"
description: "bni2tga – convert a Battle.net icon file to a Targa file"
---

<p>bni2tga – convert a Battle.net icon file to a Targa file</p> <h2>SYNOPSIS</h2>
<pre><code>bni2tga [options] [--] [bnifile [tgafile]]</code></pre><h2>DESCRIPTION</h2>
<p><b>bni2tga</b> is a simple program which will convert the icons in a Battle.net icon file into a TGA file with the icons arranged vertically.</p>
<p>The specific variant of TGA that is used will depend on the input file, but typically it will be a 28 pixel wide, true-color, 24bit, run-length encoded image with no attributes.</p>
<p>If <i>bnifile</i> is not specified or is specified as &quot;-&quot;, the standard input will be used. If <i>tgafile</i> is not specified or is specified as &quot;-&quot;, the standard output will be used.</p> <h2>OPTIONS</h2>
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
<p><b>bnetd</b>(1), <b>bnibuild</b>(1), <b>bniextract</b>(1), <b>bnilist</b>(1), <b>tgainfo</b>(1)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Marco Ziech (<i>mmz@gmx.net</i>) and</dt> 
<dd>Ross Combs (<i>ross@bnetd.org</i>)</dd>
</dl>
