---

title: "fixcvsdiff(1)"
name: "fixcvsdiff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fixcvsdiff/"
description: "fixcvsdiff – fix problematic diff files"
---

<p>fixcvsdiff – fix problematic diff files</p> <h2>SYNOPSIS</h2>
<pre><code>fixcvsdiff [-p] [-b] [file...]</code></pre><h2>DESCRIPTION</h2>
<p>fixcvsdiff modifies diff files created from the <b>cvs diff</b> command, where files have been added or removed. CVS tends to create diff files that <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) mis-interprets. The diff file must retain the lines beginning with “Index:” in order for the correction to work.</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Keep a .bak backup file.</p>
<p><b>-p</b></p>
<p>Print out the <b>cvs add</b> and <b>cvs remove</b> commands that must be made after applying the diff, but before running <b>cvs commit</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1), <b><a href="/docs/linux/man/1-cvs/">cvs</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>
<p><b>Amir Karger</b> &lt;karger@post.harvard.edu&gt;</p>
<p>Author of the original perl script and man page</p>
<p><b>John Levon</b> &lt;moz@compsoc.man.ac.uk&gt;</p>
<p>Author of the original perl script and man page</p>
