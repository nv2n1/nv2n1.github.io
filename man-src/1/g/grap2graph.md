---

title: "grap2graph(1)"
name: "grap2graph"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grap2graph/"
description: "grap2graph – convert a grap diagram into a cropped image"
---

<p>grap2graph - convert a <i>grap</i> diagram into a cropped image</p> <h2>Synopsis</h2>
<table> <tr> <td><code>grap2graph</code></td> <td>[<b>-unsafe</b>] [<b>-format </b><i>output-format</i>] [<i>convert-argument</i> ...]</td> </tr>
</table><table> <tr> <td><code>grap2graph</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>grap2graph</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>grap2graph</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>grap2graph</i> reads a <i>grap</i>(1) program from the standard input and writes an image file, by default in Portable Network Graphics (PNG) format, to the standard output.</p>
<p>The input GRAP code should <i>not</i> be wrapped with the <b>.G1</b> and <b>.G2</b> macros that normally guard it within <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) documents.</p>
<p>Arguments not recognized by <i>grap2graph</i> are passed to the ImageMagick or GraphicsMagick program <i><a href="/docs/linux/man/1-convert/">convert</a></i>(1). By specifying these, you can give your image a border, set the image's pixel density, or perform other useful transformations.</p>
<p>The output image is clipped using <i>convert</i>'s <b>-trim</b> option to the smallest possible bounding box that contains all the black pixels.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-format </b><i>output-format</i></dt> 
<dd>Write the image in <i>output-format</i>, which must be understood by <i>convert</i>; the default is PNG.</dd> 
<dt><b>-unsafe</b></dt> 
<dd>Run <i>groff</i> in <i>unsafe</i> mode, enabling the PIC command <b>sh</b> to execute arbitrary Unix shell commands. The <i>groff</i> default is to forbid this.</dd>
</dl> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_TMPDIR</i></dt> 
 
<dt><i>TMPDIR</i></dt> 
 
<dt><i>TMP</i></dt> 
 
<dt><i>TEMP</i></dt> 
<dd>These environment variables are searched in the order shown to determine the directory where temporary files will be created. If none are set, <i>/tmp</i> is used.</dd>
</dl> <h2>Authors</h2>
<p><i>grap2graph</i> was written by <a href="mailto:esr@thyrsus.com">Eric S. Raymond</a>, based on a recipe for <i><a href="/docs/linux/man/1-pic2graph/">pic2graph</a></i>(1), by W. Richard Stevens.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-pic2graph/">pic2graph</a></i>(1), <i><a href="/docs/linux/man/1-eqn2graph/">eqn2graph</a></i>(1), <i>grap</i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-convert/">convert</a></i>(1)</p>
