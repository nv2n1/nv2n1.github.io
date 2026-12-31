---

title: "tiffdump(1)"
name: "tiffdump"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffdump/"
description: "tiffdump – print verbatim information about TIFF files"
---

<p>tiffdump – print verbatim information about TIFF files</p> <h2>SYNOPSIS</h2>
<pre><code>tiffdump [ options ] name …</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffdump</b> displays directory information from files created according to the Tag Image File Format, Revision 6.0. The header of each TIFF file (magic number, version, and first directory offset) is displayed, followed by the tag contents of each directory in the file. For each tag, the name, data type, count, and value(s) is displayed. When the symbolic name for a tag or data type is known, the symbolic name is displayed followed by it's numeric (decimal) value. Tag values are displayed enclosed in <b>&lt;&gt;</b> characters immediately preceded by the value of the count field. For example, an <b>ImageWidth</b> tag might be displayed as <b>ImageWidth (256) SHORT (3) 1&lt;800&gt;</b>.</p>
<p><b>tiffdump</b> is particularly useful for investigating the contents of TIFF files that <b>libtiff</b> does not understand.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Force numeric data to be printed in hexadecimal rather than the default decimal.</dd>
</dl><dl> 
<dt><b>-m items</b></dt> 
<dd>Change the number of indirect data items that are printed. By default, this will be 24.</dd>
</dl><dl> 
<dt><b>-o offset</b></dt> 
<dd>Dump the contents of the IFD at the a particular file offset. The file offset may be specified using the usual C-style syntax; i.e. a leading <b>0x</b> for hexadecimal and a leading <b>0</b> for octal.</dd>
</dl><h2>SEE ALSO</h2>
<p>tiffinfo (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
