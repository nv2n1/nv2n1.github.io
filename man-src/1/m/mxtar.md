---

title: "mxtar(1)"
name: "mxtar"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mxtar/"
description: "mxtar – Wrapper for using GNU tar directly from a floppy disk"
---

<p>mxtar – Wrapper for using GNU tar directly from a floppy disk</p> <h2>SYNOPSIS</h2>
<pre><code>mxtar [ - ] [ tar-options ] file</code></pre><h2>DESCRIPTION</h2>
<p><b>mxtar</b> let you use GNU <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) on a floppy disk without mounting it using <b><a href="/docs/linux/man/1-mtools/">mtools</a></b>(1). It is not strictly necessary on Debian GNU/Linux, because the GNU <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) program provides the same capability after copying the file locally with</p>
<p><b>mcopy</b> <i>file</i> <i>destination</i></p>
<p>but this utility is provided in the mtools package for other platforms and is retained here for completeness.</p>
 <h2>AUTHOR</h2>
<p>Luis Bustamante &lt;luferbu@fluidsignal.com&gt; wrote this page for the <i>Debian/GNU</i> mtools package.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mtools/">mtools</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-mcopy/">mcopy</a></b>(1)</p>
