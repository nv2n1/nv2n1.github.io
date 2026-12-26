---

title: "eqn2graph(1)"
name: "eqn2graph"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eqn2graph/"
description: "eqn2graph – convert an eqn equation into a cropped image"
---

<p>eqn2graph - convert an <i>eqn</i> equation into a cropped image</p> <h2>Synopsis</h2>
<table> <tr> <td><code>eqn2graph</code></td> <td>[<b>-format </b><i>output-format</i>] [<i>convert-argument</i> ...]</td> </tr>
</table><table> <tr> <td><code>eqn2graph</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>eqn2graph</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>eqn2graph</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>eqn2graph</i> reads a one-line <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1) equation from the standard input and writes an image file, by default in Portable Network Graphics (PNG) format, to the standard output.</p>
<p>The input EQN code should <i>not</i> be preceded by the <b>.EQ</b> macro that normally precedes it within <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) macros; nor do you need to have dollar-sign or other delimiters around the equation.</p>
<p>Arguments not recognized by <i>eqn2graph</i> are passed to the ImageMagick or GraphicsMagick program <i><a href="/docs/linux/man/1-convert/">convert</a></i>(1). By specifying these, you can give your image a border, set the image's pixel density, or perform other useful transformations.</p>
<p>The output image is clipped using <i>convert</i>'s <b>-trim</b> option to the smallest possible bounding box that contains all the black pixels.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-format </b><i>output-format</i></dt> 
<dd>Write the image in <i>output-format</i>, which must be understood by <i>convert</i>; the default is PNG.</dd>
</dl> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_TMPDIR</i></dt> 
 
<dt><i>TMPDIR</i></dt> 
 
<dt><i>TMP</i></dt> 
 
<dt><i>TEMP</i></dt> 
<dd>These environment variables are searched in the order shown to determine the directory where temporary files will be created. If none are set, <i>/tmp</i> is used.</dd>
</dl> <h2>Authors</h2>
<p><i>eqn2graph</i> was written by <a href="mailto:esr@thyrsus.com">Eric S. Raymond</a>, based on a recipe for <i><a href="/docs/linux/man/1-pic2graph/">pic2graph</a></i>(1), by W. Richard Stevens.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-pic2graph/">pic2graph</a></i>(1), <i><a href="/docs/linux/man/1-grap2graph/">grap2graph</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-convert/">convert</a></i>(1)</p>
