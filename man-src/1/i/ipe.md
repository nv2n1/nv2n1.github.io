---

title: "ipe(1)"
name: "ipe"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipe/"
description: "ipe – drawing editor for creating figures in PDF or EPS formats"
---

<p>ipe – drawing editor for creating figures in PDF or EPS formats</p> <h2>SYNOPSIS</h2>
<pre><code>ipe [ Qt options ] [ -sheet stylesheet ] filename</code></pre><h2>DESCRIPTION</h2>
<p>Ipe is a program that supports making small figures for inclusion into LaTeX documents as well as making multi-page PDF presentations.</p>

<p>This manual page only documents the command line options and environment variables. Full documentation for using Ipe can be found in HTML and PDF format; see below.</p>

<dl> 
<dt><b>-sheet</b> <i>stylesheet</i></dt> 
<dd>add the Ipe style sheet in the indicated file to all newly created Ipe documents. This option can be used more than once.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Ipe respects the following environment variables:</p>

<dl> 
<dt><b>IPELATEXDIR</b></dt> 
<dd>the directory where Ipe runs Pdflatex.  </dd> 
<dt><b>IPELATEXPATH</b></dt> 
<dd>the directory containing pdflatex and xelatex. If not set, they are searched for on the path.  </dd> 
<dt><b>IPELETPATH</b> a list of directories, separated by semicolons,</dt> 
<dd>containing ipelets. You can write a single underscore for the system-wide ipelet directory. If this variable is not set, the default consists of the system-wide ipelet directory, plus <i>~/.ipe/ipelets</i> on Unix, plus <i>~/Library/Ipe/Ipelets</i> on OS X.  </dd> 
<dt><b>EDITOR</b></dt> 
<dd>external editor to use for editing text objects.  </dd> 
<dt><b>IPESTYLES</b> a list of directories, separated by semicolons, where</dt> 
<dd>Ipe looks for stylesheets. You can write a single underscore for the system-wide stylesheet directory. If this variable is not set, the default consists of the system-wide stylesheet directory, plus <i>~/.ipe/styles</i> on Unix, plus <i>~/Library/Ipe/Styles</i> on OS X.  </dd> 
<dt><b>IPEDEBUG</b></dt> 
<dd>set this to 1 for debugging output.  </dd> 
<dt><b>IPEDOCDIR</b></dt> 
<dd>the directory containing the Ipe documentation.  </dd> 
<dt><b>IPEICONDIR</b> directory containing icons for the Ipe user</dt> 
<dd>interface.  </dd> 
<dt><b>IPELUAPATH</b></dt> 
<dd>path for searching for Ipe Lua code.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Otfried Cheong</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs using Ipe bugzilla at <i>http://ipe.otfried.org/bugzilla.html</i></p>
 <h2>SEE ALSO</h2>
<p>Ipe is documented fully in <i>The Ipe Manual</i>, which is available online at <i>http://ipe.otfried.org/manual/manual.html .</i></p>
