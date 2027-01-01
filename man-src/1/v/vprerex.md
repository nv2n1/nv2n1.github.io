---

title: "vprerex(1)"
name: "vprerex"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vprerex/"
description: "vprerex – graphical front-end and viewer for the prerex(1) prerequisite-chart editor"
---

<p><b>vprerex</b> - graphical front-end and viewer for the <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) prerequisite-chart editor</p> <h2>SYNOPSIS</h2>
<p>vprerex basefile[.tex] [ chartfile[.tex] ]</p><p>vprerex file.pdf</p><p>vprerex</p><h2>DESCRIPTION</h2>
<p><b>vprerex</b> (visual prerex) is a GUI front-end and viewer for the <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) interactive editor of prerequisite-chart descriptions in the <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5) format. The viewer may be used just as a minimalist viewer of arbitrary PDF files but supports editing of charts generated using <b>prerex.sty</b>(7) by allowing coordinates of course boxes, arrows, and background points to be conveyed back to the <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) command-line using the clipboard.</p> <h2>USAGE</h2>
<p>If <b>vprerex</b> is invoked on a PDF file, it simply displays that file.</p>
<p>If the (first) argument does <i>not</i> have the .pdf suffix, it is assumed to be the base file for an existing LaTeX document containing a prerequisite-chart description in <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5) format, to be edited using <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1). If a <i>second</i> argument is supplied, it is regarded as an included file containing the specific chart environment to be edited.</p>
<p>If <i>no</i> arguments are supplied, a file-opening dialog allows the user the specify the <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) base file to be edited (or the PDF file to be viewed). A second file-opening dialog allows a chart file to be specified.</p>
<p>To create an initial &quot;empty&quot; chart, cancel the file-opening dialogue, select a working directory, and enter a file name.</p>
<p>If the mouse hovers over a hyperlink in the PDF viewing window, the cursor shape will change to a pointing finger and a tooltip will display the URI. If the PDF file displayed contains a chart generated using <b>prerex.sty</b>(7) and the background coordinate grid has been enabled, left-clicking the mouse on a course box, arrow mid-point, or background point will load the relevant coordinates into the clipboard; right-clicking the mouse on a course box or arrow will <i>append</i> the relevant coordinates to the clipboard. The cursor shape changes to a plus-sign to indicate successful capture of the coordinates. Middle-clicking (or, in a Windows shell with &quot;Quick Edit&quot; mode enabled, right-clicking) the mouse at the <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) command-line will then paste those coordinates into a command being composed. If the chart file is regenerated, the updated document will be re-loaded.</p> <h2>DEPENDENCIES</h2>
<p><b>vprerex-6.5</b> is based on the qt-5 and poppler libraries. It calls <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) and <b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1) for the editing window and uses <b>poppler-qt5</b> for rendering PDF files. If an X server isn't running or there is no xterm application, the prerex editor can be started separately.</p> <h2>AUTHOR</h2>
<p>R. D. Tennent (rdt@cs.queensu.ca), adapted from David Boddie's PDFviewer, described in the QT Quarterly: <b>http://doc.trolltech.com/qq/QtQuarterly27.pdf.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-prerex/">prerex</a></b>(1), <b><a href="/docs/linux/man/5-prerex/">prerex</a></b>(5), <b>prerex.sty</b>(7), and <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1).</p>
