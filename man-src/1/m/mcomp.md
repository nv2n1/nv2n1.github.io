---

title: "mcomp(1)"
name: "mcomp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcomp/"
description: "mcomp – Compares two files using mtools"
---

<p>mcomp – Compares two files using mtools</p> <h2>SYNOPSIS</h2>
<pre><code>mcomp file-on-floppy local-file</code></pre><h2>DESCRIPTION</h2>
<p><b>mcomp</b> compares two files, the first one must be on a floppy disk so it can be accessed via <b>mtools</b>. It is not strictly necessary on Debian GNU/Linux, because the diffutils <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1) program provides the same capability after copying the file locally with</p>
<p><b>mcopy</b> <i>file</i> <i>destination</i></p>
<p>but this utility is provided in the mtools package for other platforms and is retained here for completeness.</p>
 <h2>AUTHOR</h2>
<p>Luis Bustamante &lt;luferbu@fluidsignal.com&gt; wrote this page for the <i>Debian/GNU</i> mtools package.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mtools/">mtools</a></b>(1), <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1), <b><a href="/docs/linux/man/1-mcopy/">mcopy</a></b>(1)</p>
