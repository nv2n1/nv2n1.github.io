---
title: "maruku(1)"
name: "maruku"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maruku/"
description: "maruku – converts markdown files to various output"
---

<p>maruku – converts markdown files to various output</p> <h2>SYNOPSIS</h2>
<pre><code>maruku [options] [file1.md [file2.md ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>maruku</b> is a markdown interpreter: it accepts files written in the markdown language and transforms them into HTML, TeX of PDF (using pdflatex). If no file is given on the command-line, <b>maruku</b> acts as a filter and converts standard input to standard output.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--[no-]verbose</b></dt> 
<dd>Run verbosely</dd> 
<dt><b>-u</b>, <b>--[no-]unsafe</b></dt> 
<dd>Use unsafe features</dd> 
<dt><b>-b</b></dt> 
<dd>Break on error</dd> 
<dt><b>-i</b>, <b>--math-images</b> ENGINE</dt> 
<dd>Uses ENGINE to render TeX to PNG.</dd> 
<dt><b>-m</b>, <b>--math-engine</b> ENGINE</dt> 
<dd>Uses ENGINE to render MathML</dd> 
<dt><b>-o</b>, <b>--output</b> FILE</dt> 
<dd>Output filename</dd> 
<dt><b>--pdf</b></dt> 
<dd>Creates PDF output using pdflatex. Please see the <b>NOTE</b> below.</dd> 
<dt><b>--s5</b></dt> 
<dd>Write S5 slideshow</dd> 
<dt><b>--html</b></dt> 
<dd>Write HTML output.</dd> 
<dt><b>--html-frag</b></dt> 
<dd>Write the contents of the BODY.</dd> 
<dt><b>--tex</b></dt> 
<dd>Write LaTeX</dd> 
<dt><b>--inspect</b></dt> 
<dd>Shows the parsing result</dd> 
<dt><b>--version</b></dt> 
<dd>Show version  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>marutex</b>(1) <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1).</p>
 <h2>NOTE</h2>
<p>An important note for debian users: to prevent a lightweight library such as <i>libmaruku-ruby</i> to pull in heavy dependencies like <i>texlive</i>, <i>libmaruku-ruby</i> does not depend on <i>texlive</i> (but only recommends it). This means that if you do not install <i>texlive</i>, you will not have PDF output.</p>

 <h2>AUTHOR</h2>
<p>maruku was written by Andrea Censi &lt;andrea@rubyforge.org&gt;.</p>
<p>This manual page was written by Vincent Fourmond &lt;fourmond@debian.org&gt;, for the Debian project (but may be used by others).</p>
