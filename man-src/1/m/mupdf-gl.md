---
title: "mupdf-gl(1)"
name: "mupdf-gl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mupdf-gl/"
description: "mupdf-gl –"
---

<p>mupdf-gl -</p>
<p>The mupdf-gl viewer can show PDF, XPS, CBZ, EPUB, &amp; FB2 documents as well as typical image formats including SVG.</p> <h2>Command Line Options</h2> 
<pre>mupdf-gl [options] document [page]
</pre>
<dl> 
<dt><b><b>[options]</b></b></dt> 
<dd>The options are:</dd>
</dl> <dl> 
<dt><b><b>-p</b> password</b></dt> 
<dd>The password needed to open a password protected PDF file.</dd> 
<dt><b><b>-c</b> profile.cc</b></dt> 
<dd>Load an ICC profile to use for display (default is sRGB).</dd> 
<dt><b><b>-r</b> resolution</b></dt> 
<dd>Set the initial zoom level, specified as DPI. The default value is <b>72</b>.</dd> 
<dt><b><b>-W</b> width</b></dt> 
<dd>Set the page width in points for EPUB layout.</dd> 
<dt><b><b>-H</b> height</b></dt> 
<dd>Set the page height in points for EPUB layout.</dd> 
<dt><b><b>-S</b> size</b></dt> 
<dd>Set the default font size in points for EPUB layout.</dd> 
<dt><b><b>-U</b> stylesheet</b></dt> 
<dd>Specify a CSS file containing user styles to load for EPUB layout.</dd> 
<dt><b><b>-X</b></b></dt> 
<dd>Ignore publisher styles for EPUB layout.</dd> 
<dt><b><b>-J</b></b></dt> 
<dd>Disable Javascript in PDF forms.</dd> 
<dt><b><b>-A</b> level</b></dt> 
<dd>Set anti-aliasing level or pixel rendering rule. - <b>0</b>: off. - <b>2</b>: 4 levels. - <b>4</b>: 16 levels. - <b>8</b>: 256 levels. - <b>9</b>: using centre of pixel rule. - <b>10</b>: using any part of a pixel rule.</dd> 
<dt><b><b>-I</b></b></dt> 
<dd>Start in inverted color mode.</dd> 
<dt><b><b>-B</b> hex-color</b></dt> 
<dd>Set black tint color (default <b>303030</b>).</dd> 
<dt><b><b>-C</b> hex-color</b></dt> 
<dd>Set white tint color (default <b>FFFFF0</b>).</dd> 
<dt><b><b>-Y</b> factor</b></dt> 
<dd>Set UI scaling factor (default calculated from screen DPI).</dd>
</dl>
<dl> 
<dt><b><b>[page]</b></b></dt> 
<dd>The initial page number to show.</dd>
</dl><h2>Examples</h2>
<p>To open the viewer with a file browser, just start it:</p> 
<pre>mupdf-gl
</pre>
<p>To open a specific file, in inverted color mode, on page 10:</p> 
<pre>mupdf-gl -I mupdf_explored.pdf 10
</pre>
<h2>Mouse Bindings</h2>
<p>The middle mouse button (scroll wheel button) pans the document view.</p>
<p>The right mouse button selects a region and copies the marked text to the clipboard.</p> <h2>Key Bindings</h2>
<p>Several key bindings can take a number argument entered before the key, to modify the command. For example, to zoom to 150 dpi, type &quot;150z&quot;.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>F1</b></td> <td>Display help.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>i</b></td> <td>Show document information.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>o</b></td> <td>Show document outline.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>L</b></td> <td>Highlight links.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>F</b></td> <td>Highlight form fields.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>a</b></td> <td>Show annotation editor.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>r</b></td> <td>Reload document.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>S</b></td> <td>Save document (only for PDF).</td> </tr> <tr> <td style="border-right-style: solid;"><b>q</b></td> <td>Quit viewer.</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;</b></td> <td>Decrease E-book font size.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&gt;</b></td> <td>Increase E-book font size.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>I</b></td> <td>Toggle inverted color mode.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>C</b></td> <td>Toggle tinted color mode.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>E</b></td> <td>Toggle ICC color management.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>e</b></td> <td>Toggle spot color emulation.</td> </tr> <tr> <td style="border-right-style: solid;"><b>A</b></td> <td>Toggle anti-aliasing.</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>f</b></td> <td>Toggle fullscreen.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>w</b></td> <td>Shrinkwrap window to fit page.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>W</b></td> <td>Fit page width to window.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>H</b></td> <td>Fit page height to window.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Z</b></td> <td>Fit page size to window.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[number] z</b></td> <td>Set zoom resolution in DPI.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>+</b></td> <td>Zoom in.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>-</b></td> <td>Zoom out.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[</b></td> <td>Rotate counter-clockwise.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>]</b></td> <td>Rotate clockwise.</td> </tr> <tr> <td style="border-right-style: solid;"><b>⬅️➡️⬆️⬇️</b> or <b>h</b>, <b>j</b>, <b>k</b>, <b>l</b></td> <td>Pan page in small increments.</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>b</b></td> <td>Smart move one screenful backward.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[space]</b></td> <td>Smart move one screenful forward.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[comma]</b> or <b>[page up]</b></td> <td>Go one page backward.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[period]</b> or <b>[page down]</b></td> <td>Go one page forward.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[number] g</b></td> <td>Go to page number.</td> </tr> <tr> <td style="border-right-style: solid;"><b>G</b></td> <td>Go to last page.</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>m</b></td> <td>Save current page to navigation history.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>t</b></td> <td>Go back in navigation history.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>T</b></td> <td>Go forward in navigation history.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[number] m</b></td> <td>Save current page in numbered bookmark.</td> </tr> <tr> <td style="border-right-style: solid;"><b>[number] t</b></td> <td>Go to numbered bookmark.</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>/</b></td> <td>Start searching forward.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>?</b></td> <td>Start searching backward.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>n</b></td> <td>Continue searching forward.</td> </tr> <tr> <td style="border-right-style: solid;"><b>N</b></td> <td>Continue searching backward.</td> </tr>
</table>
