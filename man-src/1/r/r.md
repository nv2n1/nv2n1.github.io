---

title: "r(1)"
name: "r"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r/"
description: "R – a language for data analysis and graphics"
---

<p>R – a language for data analysis and graphics</p> <h2>SYNOPSIS</h2>
<pre><code>R [options] [&lt; infile] [&gt; outfile]
R CMD command [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Start R, a system for statistical computation and graphics, with the specified options, or invoke an R tool via the 'R CMD' interface.</p>
<p>R is a language which bears a passing resemblance to the S language developed at AT&amp;T Bell Laboratories. It provides support for a variety of statistical and graphical analyses. R is a true computer language which contains a number of control-flow constructions for iteration and alternation. It allows users to add additional functionality by defining new functions.</p>
<p>On systems which have the GNU <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) library, R will maintain a command history, so that commands can be recalled, edited and re-executed.</p> <h2>OPTIONS</h2>
<p>Most options control what happens at the beginning and at the end of an R session, in particular which files are being read and written, and how much memory is reserved for the R process.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print short help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version info and exit</dd> 
<dt><b>--encoding</b>=<i>ENC</i></dt> 
<dd>Specify encoding to be used for stdin</dd>
</dl>
<p><b>--encoding</b> ENC</p>
<dl> 
<dt>RHOME</dt> 
<dd>Print path to R home directory and exit</dd> 
<dt><b>--save</b></dt> 
<dd>Do save workspace at the end of the session</dd> 
<dt><b>--no-save</b></dt> 
<dd>Don't save it</dd> 
<dt><b>--no-environ</b></dt> 
<dd>Don't read the site and user environment files</dd> 
<dt><b>--no-site-file</b></dt> 
<dd>Don't read the site-wide Rprofile</dd> 
<dt><b>--no-init-file</b></dt> 
<dd>Don't read the user R profile</dd> 
<dt><b>--restore</b></dt> 
<dd>Do restore previously saved objects at startup</dd> 
<dt><b>--no-restore-data</b></dt> 
<dd>Don't restore previously saved objects</dd> 
<dt><b>--no-restore-history</b></dt> 
<dd>Don't restore the R history file</dd> 
<dt><b>--no-restore</b></dt> 
<dd>Don't restore anything</dd> 
<dt><b>--vanilla</b></dt> 
<dd>Combine <b>--no-save</b>, <b>--no-restore</b>, <b>--no-site-file</b>, <b>--no-init-file</b> and <b>--no-environ</b></dd> 
<dt><b>--no-readline</b></dt> 
<dd>Don't use readline for command-line editing</dd> 
<dt><b>--max-connections</b>=<i>N</i></dt> 
<dd>Set max number of connections to N</dd> 
<dt><b>--max-ppsize</b>=<i>N</i></dt> 
<dd>Set max size of protect stack to N</dd> 
<dt><b>--min-nsize</b>=<i>N</i></dt> 
<dd>Set min number of fixed size obj's (&quot;cons cells&quot;) to N</dd> 
<dt><b>--min-vsize</b>=<i>N</i></dt> 
<dd>Set vector heap minimum to N bytes; '4M' = 4 MegaB</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print startup message</dd> 
<dt><b>--silent</b></dt> 
<dd>Same as <b>--quiet</b></dd> 
<dt><b>-s</b>, <b>--no-echo</b></dt> 
<dd>Make R run as quietly as possible</dd> 
<dt><b>--interactive</b></dt> 
<dd>Force an interactive session</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print more information about progress</dd> 
<dt><b>-d</b>, <b>--debugger</b>=<i>NAME</i></dt> 
<dd>Run R through debugger NAME</dd> 
<dt><b>--debugger-args</b>=<i>ARGS</i></dt> 
<dd>Pass ARGS as arguments to the debugger</dd> 
<dt><b>-g</b> TYPE, <b>--gui</b>=<i>TYPE</i></dt> 
<dd>Use TYPE as GUI; possible values are 'X11' (default) and 'Tk'.</dd> 
<dt><b>--arch</b>=<i>NAME</i></dt> 
<dd>Specify a sub-architecture</dd> 
<dt><b>--args</b></dt> 
<dd>Skip the rest of the command line</dd> 
<dt><b>-f</b> FILE, <b>--file</b>=<i>FILE</i></dt> 
<dd>Take input from 'FILE'</dd> 
<dt><b>-e</b> EXPR</dt> 
<dd>Execute 'EXPR' and exit</dd>
</dl>
<p>FILE may contain spaces but not shell metacharacters.</p> <h3>Commands:</h3>
<dl> 
<dt>BATCH</dt> 
<dd>Run R in batch mode</dd> 
<dt>COMPILE</dt> 
<dd>Compile files for use with R</dd> 
<dt>SHLIB</dt> 
<dd>Build shared library for dynamic loading</dd> 
<dt>INSTALL</dt> 
<dd>Install add-on packages</dd> 
<dt>REMOVE</dt> 
<dd>Remove add-on packages</dd> 
<dt>build</dt> 
<dd>Build add-on packages</dd> 
<dt>check</dt> 
<dd>Check add-on packages</dd> 
<dt>LINK</dt> 
<dd>Front-end for creating executable programs</dd> 
<dt>Rprof</dt> 
<dd>Post-process R profiling files</dd> 
<dt>Rdconv</dt> 
<dd>Convert Rd format to various other formats</dd> 
<dt>Rd2pdf</dt> 
<dd>Convert Rd format to PDF</dd> 
<dt>Rd2txt</dt> 
<dd>Convert Rd format to pretty text</dd> 
<dt>Stangle</dt> 
<dd>Extract S/R code from Sweave documentation</dd> 
<dt>Sweave</dt> 
<dd>Process Sweave documentation</dd> 
<dt>Rdiff</dt> 
<dd>Diff R output ignoring headers etc</dd> 
<dt>config</dt> 
<dd>Obtain configuration information about R</dd> 
<dt>javareconf</dt> 
<dd>Update the Java configuration variables</dd> 
<dt>rtags</dt> 
<dd>Create Emacs-style tag files from C, R, and Rd files</dd>
</dl>
<p>Please use 'R CMD command <b>--help</b>' to obtain further information about the usage of 'command'.</p>
<p>Options <b>--arch</b>, <b>--no-environ</b>, <b>--no-init-file</b>, <b>--no-site-file</b> and <b>--vanilla</b> can be placed between R and CMD, to apply to R processes run by 'command'</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;https://bugs.R-project.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 The R Foundation for Statistical Computing Platform: aarch64-unknown-linux-gnu</p>
<p>R is free software and comes with ABSOLUTELY NO WARRANTY. You are welcome to redistribute it under the terms of the GNU General Public License versions 2 or 3. For more information about these matters see https://www.gnu.org/licenses/.</p> <h2>SEE ALSO</h2>
<p>The full documentation for R is provided by a collection of Texinfo manuals and individual help for R objects which is also available on-line.</p>
<p>Start R and type <b>?</b><i>topic</i> at the R prompt to obtain on-line information for `<i>topic</i>'.</p>
<p>If the processed manuals have been installed they will be available as DVI and/or PDF files in the doc/manual subdirectory of the documentation directory tree (default `R RHOME`).</p>
<p>If the <b>info</b> program and the R manuals are installed on your system, typing <b>info -f R-intro</b>, <b>info -f R-data</b>, <b>info -f R-exts</b>, <b>info -f R-FAQ</b>, <b>info -f R-lang</b> and <b>info -f R-ints</b> should give you access to ``An Introduction to R'' (the basic manual), the ``R Data Import/Export'' Guide, the ``R Extension Writer's Guide'', the ``R FAQ'', the ``The R Language Definition'', and the ``R Internals''.</p>
