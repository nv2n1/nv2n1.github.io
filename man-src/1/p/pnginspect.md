---
title: "pnginspect(1)"
name: "pnginspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnginspect/"
description: "pnginspect – print contents of PNG files"
---

<p>pnginspect – print contents of PNG files</p> <h2>SYNOPSIS</h2>
<pre><code>    pnginspect a.png b.png c.png</code></pre><h2>DESCRIPTION</h2>
<p>Print a text representation of the data within a PNG image file to standard output. It reads the PNG file, prints out its header information and its valid chunks, and then attempts to read all the chunks. Most of the chunks are printed using Data::Dumper. Modification time and text segments are printed specially.</p>
<p>The image data is not currently printed out.</p>
<p>If you have Data::Validate::URI and LWP::Simple installed, you can also use it to examine PNG files on the web, like this:</p>

<pre>    pnginspect http://libpng.org/pub/png/img_png/libpng-88x31.png
</pre>
<p>These modules are not installed automatically by Image::PNG::Libpng, so please install them yourself if you would like to use this facility.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--verbose</dt> 
<dd>Print verbose information for debugging.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Image::PNG::Libpng</dt> 

</dl> <h2>AUTHOR</h2>
<p>Ben Bullock &lt;bkb@cpan.org&gt;</p>
