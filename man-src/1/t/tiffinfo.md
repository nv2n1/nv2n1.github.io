---

title: "tiffinfo(1)"
name: "tiffinfo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffinfo/"
description: "tiffinfo – print information about TIFF files"
---

<p>tiffinfo – print information about TIFF files</p> <h2>SYNOPSIS</h2>
<pre><code>tiffinfo [ options ] input.tif …</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffinfo</b> displays information about files created according to the Tag Image File Format, Revision 6.0. By default, the contents of each TIFF directory in each file are displayed, with the value of each tag shown symbolically (where sensible).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c</b></dt> 
<dd>Display the colormap and color/gray response curves, if present.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>In addition to displaying the directory tags, read and decompress all the data in each image (but not display it).</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>In addition to displaying the directory tags, print each byte of decompressed data in hexadecimal.</dd>
</dl><dl> 
<dt><b>-j</b></dt> 
<dd>Display any JPEG-related tags that are present.</dd>
</dl><dl> 
<dt><b>-o</b></dt> 
<dd>Set the initial TIFF directory according to the specified file offset. The file offset may be specified using the usual C-style syntax; i.e. a leading <b>0x</b> for hexadecimal and a leading <b>0</b> for octal.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Display the offsets and byte counts for each data strip in a directory.</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>Enable strip chopping when reading image data.</dd>
</dl><dl> 
<dt><b>-#</b></dt> 
<dd>Set the initial TIFF directory to <i>#</i>.</dd>
</dl><dl> 
<dt><b>-W</b></dt> 
<dd>Warn about unknown tags.</dd>
</dl><h2>SEE ALSO</h2>
<p>pal2rgb, tiffcp, tiffcmp, tiffmedian, libtiff</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
