---

title: "makeglossaries(1)"
name: "makeglossaries"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeglossaries/"
description: "makeglossaries – Calls makeindex/xindy for LaTeX documents using glossaries package"
---

<p>makeglossaries – Calls makeindex/xindy for LaTeX documents using glossaries package</p> <h2>SYNOPSIS</h2>
<pre><code>makeglossaries [-o file] [-q] [-Q] [-k] [-n] [-s file] [-t file] [-L language] [-c] [-g] [-l] [-p num] [-r] [-d aux dir] [-m file] [-x file] [-e] [--version] [--help] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>makeglossaries</b> is designed for use with LaTeX documents that use the glossaries package.</p>
<p>The mandatory argument <i>filename</i> should be the name of the aux file. The <b>.aux</b> extension may be omitted but is best included where the filename includes additional dots in its name to avoid ambiguity.</p>
<p>Alternatively, the <i>filename</i> may be the name of a specific glossary file if only one glossary should be processed (for example, when working on a draft document). In this case, the aux file is still expected to exist and is inferred from the basename of <i>filename</i>.</p>
<p><b>makeglossaries</b> will read the auxiliary file to determine whether <b>makeindex</b> or <b>xindy</b> should be called. All the information required to be passed to the relevant indexing application should also be contained in the auxiliary file, but may be overridden by the option arguments to <b>makeglossaries</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>Don't attempt to repair multiple encaps or illegal page number (<b>makeindex</b> only).</dd> 
<dt><b>-c</b></dt> 
<dd>Compress intermediate blanks (<b>makeindex</b> only).</dd> 
<dt><b>-d</b> <i>aux dir</i></dt> 
<dd>Specify the directory the .aux, .glo etc files are located. Defaults to the parent directory of the base file <i>filename</i>.</dd> 
<dt><b>-g</b></dt> 
<dd>Employ German word ordering (<b>makeindex</b> only).</dd> 
<dt><b>-k</b></dt> 
<dd>Don't try forking with piped redirection. (Lessens the effect of -q)</dd> 
<dt><b>-l</b></dt> 
<dd>Letter ordering.</dd> 
<dt><b>-L</b> <i>language</i></dt> 
<dd>This option only has an effect if <b>xindy</b> is called. Sets the language. See <b>xindy</b> documentation for further details.</dd> 
<dt><b>-m</b> <i>file</i></dt> 
<dd>Specify the full path name for <b>makeindex</b> to <i>file</i> in the event that <b>makeindex</b> isn't on the operating system's path.</dd> 
<dt><b>-n</b></dt> 
<dd>Print the commands that would normally be executed but don't run them.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the output file. (Only suitable for documents containing a single glossary, otherwise each glossary will be overridden.)</dd> 
<dt><b>-p</b> <i>num</i></dt> 
<dd>Sets the starting page number to be <i>num</i> (<b>makeindex</b> only).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Reduces chatter to standard output.</dd> 
<dt><b>-Q</b></dt> 
<dd>Silences warning about being unable to fork.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>-s</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the style file. Note that if you use this option, you need to know whether <b>makeindex</b> or <b>xindy</b> will be called, as they have different style files.</dd> 
<dt><b>-t</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the transcript file. <p>Disable implicit page range formation (<b>makeindex</b> only).</p> </dd> 
<dt><b>-x</b> <i>file</i></dt> 
<dd>Specify the full path name for <b>xindy</b> to <i>file</i> in the event that <b>xindy</b> isn't on the operating system's path.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints version number and exits.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints help message and exits.</dd>
</dl> <h2>REQUIRES</h2>
<p>Perl, Getopt::Std, and makeindex or xindy (depending on glossaries package options).</p> <h2>LICENSE</h2>
<p>This is free software distributed under the LaTeX Project Public License. There is NO WARRANTY. See &lt;http://www.latex-project.org/lppl.txt&gt; for details.</p> <h2>AUTHOR</h2>
<p>Nicola L. C. Talbot, &lt;http://www.dickimaw-books.com/&gt;</p> <h2>RECOMMENDED READING</h2>
<p>The glossaries manual:</p>

<pre>        texdoc glossaries
</pre>
