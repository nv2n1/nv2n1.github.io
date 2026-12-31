---

title: "arlatex(1)"
name: "arlatex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arlatex/"
description: "arlatex – archive a number of ancillary LaTeX files into a master .tex file"
---

<p>arlatex – archive a number of ancillary LaTeX files into a master .tex file</p> <h2>SYNOPSIS</h2>
<p>arlatex [--outfile=filename.tex] --document=filename.tex filename ...</p><p>arlatex --version</p><p>arlatex --help</p><h2>DESCRIPTION</h2>
<p><b>arlatex</b> is an archiving program like <b>shar</b>, <b>tar</b>, <b>zip</b>, etc. Unlike those other archivers, however, <b>arlatex</b> is designed specifically for use with LaTeX. <b>arlatex</b> takes the name of a master <i>.tex</i> file and a number of ancillary files used by that master file (e.g., <i>.tex</i>, <i>.sty</i>, <i>.cls</i>, and <i>.eps</i> files). From these, <b>arlatex</b> outputs a single file that, when it's run through <b>latex</b>, both regenerates the ancillary files and compiles the document into a <i>.dvi</i> file.</p>
<p><b>arlatex</b> has a few advantages over other archiving programs:</p>
<ul> <li>The <i>.tex</i> files produced by <b>arlatex</b> are in a plain-text format. They are therefore perfectly portable and trivial to e-mail to colleagues.</li> <li><b>arlatex</b> needs only LaTeX to run. There is no dependence on any external tools.</li> <li>There is no explicit extraction step. As the generated document is run through <b>latex</b>, it extracts the ancillary files and builds the document in the same step. The user running <b>latex</b> may not even notice that additional files are being produced.</li>
</ul>
<p><b>arlatex</b> works by writing a number of &quot;\begin{filecontents*}&quot; ... &quot;\end{filecontents*}&quot; blocks to the output file, followed by the contents of the master file. (In fact, any LaTeX comments at the beginning of the master file are hoisted to the top of the generated file. This enables the author to draw attention, if so desired, to the fact that ancillary files will be generated.) The &quot;filecontents*&quot; environment, part of standard LaTeX2e, writes its contents verbatim to a specified file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Output the <b>arlatex</b> script's version number.</dd> 
<dt><b>--help</b></dt> 
<dd>Output brief <b>arlatex</b> usage information.</dd> 
<dt><b>--document</b>=<i>.tex file</i></dt> 
<dd>Specify the master document. The output from <b>arlatex</b> is this file with all of the other files named on the command line prepended to it. Note that &quot;--document&quot; is a <i>mandatory</i> parameter; <b>arlatex</b> will abort with an error message if &quot;--document&quot; is not specified.</dd> 
<dt><b>--outfile</b>=<i>.tex file</i></dt> 
<dd>Specify the output file. The output file looks just like the master document, but with a number of &quot;filecontents*&quot; environments preceding the &quot;\documentclass&quot; line. If &quot;--outfile&quot; is not specified, output will be written to the standard output device.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose you have a paper called <i>paper.tex</i> that loads a custom package with &quot;\usepackage{mypackage}&quot;. You want to submit the paper to a conference, but you want to be absolutely certain that <i>mypackage.sty</i> doesn't get lost as your paper is shuttled from person to person. Here's how <b>arlatex</b> can be of use:</p>

<pre>    arlatex --document=paper.tex mypackage.sty --outfile=paper-submit.tex
</pre>
<p>When <i>paper-submit.tex</i> is processed with <b>latex</b>, it builds just like the original <i>paper.tex</i>, except that it additionally creates a <i>mypackage.sty</i> in the current directory:</p>

<pre>    This is TeX, Version 3.14159 (Web2C 7.3.1)
    (paper-submit.tex
    LaTeX2e &lt;1999/12/01&gt; patch level 1
    Babel &lt;v3.6Z&gt; and hyphenation patterns for american, french, german,
    ngerman, italian, nohyphenation, loaded.
    LaTeX Warning: Writing file `./mypackage.sty'.
    (/usr/share/texmf/tex/latex/base/article.cls
    Document Class: article 1999/09/10 v1.4a Standard LaTeX document class
    (/usr/share/texmf/tex/latex/base/size12.clo)) (mypackage.sty)
                                  .
                                  .
                                  .
</pre>
<p>As another example, here's how you could bundle together all of the files needed to build a large document for longevity:</p>

<pre>    arlatex --document=thesis.tex abstract.tex introduction.tex
      background.tex approach.tex experiments.tex relatedwork.tex
      conclusions.tex before.eps after.eps fast.eps slow.eps
      podunkUthesis.cls --outfile=thesis-all.tex
</pre>
<p>As the number of files to archive together increases it becomes more cumbersome to run <b>arlatex</b> manually. Fortunately, using <b>arlatex</b> with <b>bundledoc</b> is straightforward. <b>bundledoc</b> finds all of the files needed to build the document, and <b>arlatex</b> combines them into a single file. The following are examples of the &quot;bundle:&quot; line you might use in a <b>bundledoc</b> configuration file:</p>
<dl> 
<dt>Unix:</dt> 
<dd> <pre>   bundle: (arlatex --document=$BDBASE.tex $BDINPUTS \
     --outfile=$BDBASE-all.tex)
    </pre> </dd> 
<dt>Windows:</dt> 
<dd> <pre>   bundle: arlatex --document=%BDBASE%.tex %BDINPUTS% \
     --outfile=%BDBASE%-all.tex
    </pre> </dd>
</dl>
<p>See the <b>bundledoc</b> documentation for more information.</p> <h2>CAVEATS</h2>
<p><b>arlatex</b> makes use of LaTeX's &quot;filecontents*&quot; environment. It passes &quot;filecontents*&quot; the &quot;overwrite&quot; option to indicate that existing files with the same name should be overwritten. Be forewarned that building the generated file will overwrite the files used to create it.</p>
<p>It is best to avoid bundling binary files (e.g., included graphics) with <b>arlatex</b>. These typically do not extract cleanly.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bundledoc/">bundledoc</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b>shar</b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Scott Pakin, <i>scott+bdoc@pakin.org</i></p>
