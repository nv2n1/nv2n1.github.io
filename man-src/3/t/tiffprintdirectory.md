---
title: "TIFFPrintDirectory(3)"
name: "tiffprintdirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffprintdirectory/"
description: "TIFFPrintDirectory – print a description of a TIFF directory"
---

<p>TIFFPrintDirectory – print a description of a TIFF directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>void TIFFPrintDirectory(TIFF *tif, FILE *fd, long flags)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFPrintDirectory()</b> prints a description of the current directory in the specified TIFF file to the standard I/O output stream <i>fd</i>. The <i>flags</i> parameter is used to control the &quot;level of detail&quot; of the printed information; it is a bitwise-or of the flags defined in <b>tiffio.h</b>:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIFFPRINT_NONE</b></td> <td style="border-right-style: solid;">0x0</td> <td>no extra info</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIFFPRINT_STRIPS</b></td> <td style="border-right-style: solid;">0x1</td> <td>strips/tiles info</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIFFPRINT_CURVES</b></td> <td style="border-right-style: solid;">0x2</td> <td>color/gray response curves</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIFFPRINT_COLORMAP</b></td> <td style="border-right-style: solid;">0x4</td> <td>colormap</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIFFPRINT_JPEGQTABLES</b></td> <td style="border-right-style: solid;">0x100</td> <td>JPEG Q matrices</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TIFFPRINT_JPEGACTABLES</b></td> <td style="border-right-style: solid;">0x200</td> <td>JPEG AC tables</td> </tr> <tr> <td style="border-right-style: solid;"><b>TIFFPRINT_JPEGDCTABLES</b></td> <td style="border-right-style: solid;">0x200</td> <td>JPEG DC tables</td> </tr>
</table> <h2>NOTES</h2>
<p>In C++ the <i>flags</i> parameter defaults to 0.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFOpen (3tiff), TIFFReadDirectory (3tiff), TIFFSetDirectory (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
