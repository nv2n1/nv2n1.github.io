---

title: "gendiff(1)"
name: "gendiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gendiff/"
description: "gendiff – Utility to aid in error-free diff file generation"
---

<p>gendiff – Utility to aid in error-free diff file generation</p> <h2>SYNOPSIS</h2>
<pre><code>gendiff DIRECTORY DIFF-EXTENSION</code></pre><h2>DESCRIPTION</h2>
<p><b>gendiff</b> is a tool for generating a <i>diff</i> file from a single directory. The generated <i>diff</i> can be applied with the <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) program to recreate the changes.</p>
<p><b>gendiff</b> looks for any files with <i>DIFF-EXTENSION</i> as their extension in the specified <i>DIRECTORY</i>, and runs <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) on the files with <i>DIFF-EXTENSION</i> and the counterpart without it, in that order. This allows for generating diffs from source code without making a full copy of the directory, which you'd otherwise need when using the <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) utility directly.</p>
<p><b>gendiff</b> is commonly used to creating patches for the purposes of packaging software with <b>rpmbuild</b>(1).</p> <h2>ARGUMENTS</h2>
<p><i>DIRECTORY</i></p>
<p>The directory to generate a diff from.</p>
<p><i>DIFF-EXTENSION</i></p>
<p>The diff extension to look for.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p>Assuming you need to modify a source file called <i>somefile.cpp</i> and have chosen the extension <i>fix</i>, copy it to <i>somefile.cpp.fix</i> before editing it. Then edit the original file (<i>somefile.cpp</i>).</p>
<p>After editing all the files you need to edit in this fashion, enter the directory one level above where the source code resides, and run <b>gendiff</b> on it:</p>
 <pre>gendiff myproject-1.0 .fix &gt; myproject-1.0-fix.patch</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1)</p>
