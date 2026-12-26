---

title: "xtotroff(1)"
name: "xtotroff"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtotroff/"
description: "xtotroff – convert X font metrics into groff font metrics"
---

<p>xtotroff - convert X font metrics into <i>groff</i> font metrics</p> <h2>Synopsis</h2>
<table> <tr> <td><code>xtotroff</code></td> <td>[<b>-d </b><i>destination-directory</i>] [<b>-r </b><i>resolution</i>] [<b>-s </b><i>type-size</i>] <i>font-map</i></td> </tr>
</table><table> <tr> <td><code>xtotroff</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>xtotroff</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>xtotroff</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>xtotroff</i> uses <i>font-map</i> to create <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) font description files from X11 fonts. Each line in <i>font-map</i> pairs a <i>groff</i> font name with an X font name as an X Logical Font Description (XLFD) pattern. The pair's members are separated by spaces and/or tabs. For example, an input <i>font-map</i> file consisting of the line</p> <pre>TB -adobe-times-bold-r-normal--*-*-*-*-p-*-iso8859-1
</pre><p>maps the XLFD on the right to the <i>groff</i> font name <b>TB</b>, conventionally “Times bold”.</p><p><i>xtotroff</i> opens a connection to the running X server to query its font catalog, and aborts if it cannot. If necessary, the wildcards in the XLFD patterns are populated with the arguments to the <b>-r</b> and <b>-s</b> options. If a font name is still ambiguous, <i>xtotroff</i> aborts. For each successful mapping, <i>xtotroff</i> creates a <i>groff</i> font description file in the current working directory (or that specified by the <b>-d</b> option) named for each <i>groff</i> font, and reports the mapping to the standard output stream.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-d </b><i>destination-directory</i></dt> 
<dd>Write font descriptions to <i>destination-directory</i> rather than the current working directory.</dd> 
<dt><b>-r </b><i>resolution</i></dt> 
<dd>Set the resolution for all font patterns in <i>font-map</i>. The value is used for both the horizontal and vertical motion quanta. If not specified, a resolution of 75dpi is assumed.</dd> 
<dt><b>-s </b><i>type-size</i></dt> 
<dd>Set the type size in points for all font patterns in <i>font-map</i>. If not specified, a size of 10 points is assumed.</dd>
</dl> <h2>Exit status</h2>
<p><i>xtotroff</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/FontMap-X11</i></dt> 
<dd>is the font mapping file used to produce the pre-generated font description files, supplied with <i>groff</i>, of X11 core fonts corresponding to the 13 base Type 1 fonts for PostScript level 1.</dd>
</dl> <h2>Bugs</h2>
<p>The only supported font encodings are “iso8859-1” and “adobe-fontspecific”.</p> <h2>See also</h2>
<p><a href="https://www.x.org/releases/X11R7.6/doc/xorg-docs/specs/XLFD/xlfd.html">“X Logical Font Description Conventions”</a>, by Jim Flowers and Stephen Gildea.</p>
<p><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-gxditview/">gxditview</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</p>
