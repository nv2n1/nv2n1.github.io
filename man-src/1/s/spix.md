---

title: "spix(1)"
name: "spix"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spix/"
description: "spix – Compile a .tex file, executing commands that are set inside the file itself."
---

<p>spix – Compile a .tex file, executing commands that are set inside the file itself.</p> <h2>SYNOPSIS</h2>
<pre><code>spix [--version] [-h] [-n] file</code></pre><h2>DESCRIPTION</h2>
<p><b>spix</b> parses a .tex file to find lines starting with <i>%$</i> (before the preambule). Those lines are shell commands that are executed by <b>spix</b>.</p>
<p>Commands are executed as-is, excepted that:</p> <p>- command are run from the directory of the file given in argument;</p>
<p>- shell variables <i>$texname</i> and <i>$basename</i> are set to the name of the tex file (respectively with and without the .tex extension).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Print the commands that would be executed, but do not execute them.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help, and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version, and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Let <i>foo.tex</i> be the following file.</p>
 <pre>% Compile this file twice with lualatex.
%$ lualatex foo.tex
%$ lualatex foo.tex
\documentclass{article}
\begin{document}
Hello, world!
\end{document}</pre> 
<p>When running <b>spix</b> on this file, it is compiled twice using <b><a href="/docs/linux/man/1-lualatex/">lualatex</a>(1)</b> (as written in lines 2 and 3 of the file).</p>
