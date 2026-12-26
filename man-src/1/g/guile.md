---

title: "guile(1)"
name: "guile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guile/"
description: "guile – The GNU Project Extension Language"
---

<p>guile – The GNU Project Extension Language</p> <h2>SYNOPSIS</h2>
<p>guile [-L DIRECTORY] [-l FILE] [-e FUNCTION] [\] [-c EXPR] [-s SCRIPT] [--] [SCRIPT [ARGs for SCRIPT]]</p><p>Only the most useful options are listed here; see below for the remainder.</p><h2>DESCRIPTION</h2>
<p>GNU Guile is an implementation of the Scheme programming language. It extends the R5RS and R6RS language standards, providing additional features necessary for real-world use.</p>
<p>Guile works well for interactive use, basic scripting, and extension of larger applications, as well as for stand-alone Scheme application development.</p>
<p>The <b>guile</b> executable itself provides a stand-alone interactive compiler and run-time for Scheme programs, both for interactive use and for executing Scheme scripts or programs.</p>
<p>This manual page provides only brief instruction in invoking <b>guile</b> from the command line. Please consult the Guile info documentation for more information, (type <b> info &quot;(guile)Invoking Guile&quot;</b> at a command prompt).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-L</b><i> DIRECTORY</i></dt> 
<dd>Add <i>DIRECTORY</i> to the front of Guile's module load path. The given directories are searched in the order given on the command line and before any directories in the <b>GUILE_LOAD_PATH</b> environment variable. Paths added here are not in effect during execution of the user's <i>~/.guile</i> file.</dd> 
<dt><b>-C</b><i> DIRECTORY</i></dt> 
<dd>Like <b>-L</b>, but adjusts the load path for compiled files.</dd> 
<dt><b>-l</b><i> FILE</i></dt> 
<dd>Load Scheme source code from <i>FILE</i>, and continue processing the command line.</dd> 
<dt><b>-e</b><i> FUNCTION</i></dt> 
<dd>After reading <i>SCRIPT</i>, apply <i>FUNCTION</i> to command-line arguments. Note that <i>FUNCTION</i> is evaluated, so, for example, <b>(@ (my-module) my-proc)</b> is valid here.</dd> 
<dt><b>\</b></dt> 
<dd>The &quot;meta switch&quot;, used to work around limitations in #! scripts. See &quot;The Meta Switch&quot; in the texinfo documentation for more details.</dd> 
<dt><b>--</b></dt> 
<dd>Stop argument processing, and start <b>guile</b> in interactive mode.</dd> 
<dt><b>-c</b><i> EXPR</i></dt> 
<dd>Stop argument processing, and evaluate <i>EXPR</i> as a Scheme expression.</dd> 
<dt><b>-s</b><i> SCRIPT-FILE</i></dt> 
<dd>Load Scheme source from <i>SCRIPT-FILE</i> and execute as a script. Note that in many cases it is not necessary to use <b>-s</b>; one may invoke <b>guile</b> simply as <b>guile</b> <i>SCRIPT-FILE ARG...</i></dd> 
<dt><b>-ds</b></dt> 
<dd>Carry out <b>-s </b><i>SCRIPT</i> at this point in the option sequence. Note that this argument must be used in conjunction with <b>-s</b>.</dd> 
<dt><b>--debug</b></dt> 
<dd>Start <b>guile</b> with the debugging VM. By default, debugging is on when <b>guile</b> is invoked interactively; it is off otherwise.</dd> 
<dt><b>--no-debug</b></dt> 
<dd>Start <b>guile</b> without the debugging VM, even if <b>guile</b> is being run interactively.</dd> 
<dt><b>--auto-compile</b></dt> 
<dd>Compile source files automatically (default behavior).</dd> 
<dt><b>--fresh-auto-compile</b></dt> 
<dd>Treat the auto-compilation cache as invalid, forcing recompilation.</dd> 
<dt><b>--no-auto-compile</b></dt> 
<dd>Disable automatic source file compilation.</dd> 
<dt><b>--language</b><i> LANG</i></dt> 
<dd>For the remainder of the command line arguments, assume that files mentioned with <b>-l</b> and expressions passed with <b>-c</b> are written in <i>LANG</i>, which must be the name of one of the languages supported by the compiler. When run interactively, set the REPL's language to <i>LANG</i>.</dd> 
<dt><b>--listen</b>[=<i>P</i>]</dt> 
<dd>Listen on a port or socket for remote REPL connections. See the manual for more details.</dd> 
<dt><b>--use-srfi</b>=<i>N,M</i>...</dt> 
<dd>Load SRFI extensions <i>N</i>, <i>M</i>, etc. For example, <b> --use-srfi</b>=<i>8,13</i>.</dd> 
<dt><b>--r6rs</b>, <b>--r7rs</b></dt> 
<dd>Adapt Guile's initial environment to better support R6RS or R7RS. See &quot;R6RS Incompatibilities&quot; and &quot;R7RS Incompatibilities&quot; in the info pages for some caveats.</dd> 
<dt><b>-x</b><i> EXTENSION</i></dt> 
<dd>Add <i>EXTENSION</i> to the <b>guile</b> load extension list.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Describe command-line options and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display guile version and exit.</dd> 
<dt><b>-q</b></dt> 
<dd>In interactive mode, suppress loading the user's initialization file, <i>~/.guile.</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GUILE_LOAD_PATH</b></dt> 
<dd>If $<b>GUILE_LOAD_PATH</b> is set before <b>guile</b> is started, its value is used to augment the path to search for Scheme files when loading. It should be a colon-separated list of directories, which will be prefixed to the default <b>%load-path.</b></dd> 
<dt><b>GUILE_LOAD_COMPILED_PATH</b></dt> 
<dd>If $<b>GUILE_LOAD_COMPILED_PATH</b> is set before <b>guile</b> is started, its value is used to augment the path to search for compiled Scheme files (.go files) when loading. It should be a colon-separated list of directories, which will be prefixed to the default <b>%load-compiled-path.</b></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.guile</i></dt> 
<dd>A Guile script that is executed before any other processing occurs. For example, the following <i>.guile</i> activates guile's readline interface:  </dd>
</dl>
<p><b>(use-modules (ice-9 readline))</b></p><p><b>(activate-readline)</b></p> <h2>SEE ALSO</h2>
<p>The full documentation for Guile is maintained as a Texinfo manual. If the <b>info</b> and <b>guile</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info guile</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
<p>http://www.schemers.org provides a general introduction to the Scheme language.</p> <h2>REPORTING BUGS</h2>
<p>There is a mailing list, bug-guile@gnu.org, for reporting Guile bugs and fixes. But before reporting something as a bug, please try to be sure that it really is a bug, not a misunderstanding or a deliberate feature. We ask you to read the section ``Reporting Bugs'' in the Guile reference manual (or Info system) for hints on how and when to report bugs. Also, include the version number of the Guile you are running in every bug report that you send in. Bugs tend actually to get fixed if they can be isolated, so it is in your interest to report them in such a way that they can be easily reproduced.</p> <h2>COPYING</h2>
<p>Copyright (C) 2010, 2011, 2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this document provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this document under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this document into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Free Software Foundation.</p> <h2>AUTHORS</h2>
<p>Robert Merkel &lt;rgmerk@mira.net&gt; wrote this manpage. Rob Browning &lt;rlb@defaultvalue.org&gt; has added to it.</p>
<p><b>guile</b> is GNU software. Guile is originally based on Aubrey Jaffer's SCM interpreter, and is the work of many individuals.</p>
