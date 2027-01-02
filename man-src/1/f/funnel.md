---
title: "funnel(1)"
name: "funnel"
section: "1"
letter: "f"
url: "/docs/linux/man/1-funnel/"
description: "funnel – split one pipe stream to one or more files or programs"
---

<p>funnel – split one pipe stream to one or more files or programs</p>
 <h2>SYNOPSIS</h2>
<pre><code>funnel [|] [&gt;[&gt;]file] [|process]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>funnel</b> program will read data from standard input and write it to several output streams.</p>
<p>The <b>|</b> symbol means to copy standard input to standard output.</p>
<p>The <b>&gt;</b> symbol means that a file name immediately follows with no separating spaces, the file will be truncated if it exists or created if it doesn't. The <b>&gt;&gt;</b> means that the file is to be appended to if it exists.</p>
<p>A <b>|</b> symbol followed immediately by text indicates a command that is to be run by system() and will have all input piped to it.</p>

 <h2>EXIT STATUS</h2>
<p><b>0</b> No errors</p>
<p><b>1</b> Error opening input</p>
<p>Other errors are 100 + number of commands or files that fail</p> <h2>AUTHOR</h2>
<p>This program, its manual page, and the Debian package were written by Russell Coker &lt;russell@coker.com.au&gt;.</p>
 <h2>FEATURES</h2>
<p>Uses <b>popen (3)</b> for output so that shell expansion gets performed. If you want such shell expansion then you must ensure that you quote the parameters correctly so that they get expanded by <b>popen (3)</b> not the shell that calls <b>funnel.</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popen/">popen</a></b>(3)</p>
