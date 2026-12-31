---

title: "e2pall(1)"
name: "e2pall"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2pall/"
description: "e2pall – convert all EPS files in a LaTeX document to PDF"
---

<p>e2pall – convert all EPS files in a LaTeX document to PDF</p> <h2>SYNOPSIS</h2>
<pre><code>e2pall TEXFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>e2pall</b> searches through <i>TEXFILE</i> for \includegraphics commands to find the base names of image files. When it finds one, <b>e2pall</b> runs <b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1) to create a PDF file from the EPS file.</p>
<p><b>e2pall</b> will check to be sure that an existing PDF file is up-to-date with the EPS file, and will not run <b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1) if the PDF file is newer than the EPS file.</p> <h2>BUGS</h2>
<p>Email bug reports to &lt;https://lists.tug.org/tex-k&gt; (public mailing list).</p>
<dl> 
 
<dd>Seems to be broken</dd> 
 
<dd>Cannot handle \input{<i>filename</i>} or \includegraphics{<i>filename</i>} split over more than one line</dd> 
 
<dd>Must be run from same directory as the LaTeX file</dd> 
 
<dd>Does not look down $TEXINPUTS</dd> 
 
<dd>Cannot handle documents that use \include commands</dd> 
 
<dd>Assumes <i>all</i> files included with \includegraphics are EPS files</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>e2pall</b> was written by Jody Klymak and published in a posting to the &lt;pdftex@tug.org&gt; (mailing list).</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. It is now maintained as part of TeX Live.</p>
