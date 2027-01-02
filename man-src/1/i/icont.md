---
title: "icont(1)"
name: "icont"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icont/"
description: "icont – translate Icon program"
---

<p>icont – translate Icon program</p> <h2>SYNOPSIS</h2>
<pre><code>icont [ option ... ] file ... [ -x arg ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Icont translates and links programs written in the Icon language. Translation produces <i>ucode</i> files, suffixed <b>.u1</b> and <b>.u2</b>, which are linked to produce executable files. Icon executables are shell scripts containing binary data; this data is interpreted by <b>iconx</b>, which must be present at execution time.</p>
<p>File names ending in <b>.icn</b> are Icon source files; the <b>.icn</b> suffix may be omitted from command arguments. An argument of <b>-</b> reads from standard input. A name ending in <b>.u</b>, <b>.u1</b>, or <b>.u2</b> selects both files of a ucode pair. The specified files are combined to produce a single program, which is named by removing the suffix from the first input file.</p>
<p>An argument of <b>-x</b> may appear <i>after</i> the file arguments to execute the linked program. Any subsequent arguments are passed to the program.</p>
<p>Ucode files produced by translation are normally deleted after linking. If the <b>-c</b> option is given, processing stops after translation and the ucode files are left behind. A directory of such files functions as a linkable library.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <i>icont</i>:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Stop after producing ucode files.</dd> 
<dt><b>-f s</b></dt> 
<dd>Enable full string invocation by preserving unreferenced procedures during linking.</dd> 
<dt><b>-o </b><i>file</i><b></b></dt> 
<dd>Write the executable program to the specified file.</dd> 
<dt><b>-p</b></dt> 
<dd>Enable execution-time profiling; implied if <b>ICONPROFILE</b> is set and not empty.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress informative messages during translation and linking.</dd> 
<dt><b>-t</b></dt> 
<dd>Activate runtime tracing by arranging for <b>&amp;trace</b> to have an initial value of -1 upon execution.</dd> 
<dt><b>-u</b></dt> 
<dd>Diagnose undeclared identifiers.</dd> 
<dt><b>-v </b><i>i</i><b></b></dt> 
<dd>Set verbosity level of informative messages to <i>i</i><b>.</b></dd> 
<dt><b>-E</b></dt> 
<dd>Direct the results of preprocessing to standard output and inhibit further processing.</dd> 
<dt><b>-N</b></dt> 
<dd>Don't embed <b>iconx</b> path in executable file.</dd> 
<dt><b>-V</b></dt> 
<dd>Announce version and configuration information on standard error.</dd>
</dl> <h2>TRANSLATION ENVIRONMENT</h2>
<p>Two environment variables control file search paths during translation and linking. These variables contain blank- or colon-separated lists of directories to be searched after the current directory and before the standard library.</p>
<dl> 
<dt><b>IPATH</b></dt> 
<dd>Directories to search for for ucode files specified in <b>link</b> directives and on the command line.</dd> 
<dt><b>LPATH</b></dt> 
<dd>Directories to search for source files specified in preprocessor <b>$include</b> directives.</dd>
</dl> <h2>EXECUTION ENVIRONMENT</h2>
<p>Several environment variables control the execution of an Icon program. Values in parentheses are the default values.</p>
<dl> 
<dt><b>BLKSIZE</b> (500000)</dt> 
<dd>The initial size, in bytes, of the allocated block region.</dd> 
<dt><b>COEXPSIZE</b> (2000)</dt> 
<dd>The size, in words, of each co-expression stack.</dd> 
<dt><b>ICONCORE</b></dt> 
<dd>If set, a core dump is produced for error termination.</dd> 
<dt><b>ICONPROFILE</b></dt> 
<dd>If set, specifies a file to which profiling data is written upon termination of a program linked with the <b>-p</b> option. The output reports timer ticks and visit counts for each line executed.</dd> 
<dt><b>ICONX</b></dt> 
<dd>The location of <b>iconx</b>, the icon interpreter, overriding the value built into the executable by <b>icont</b>. Not required if the configuration is unchanged since build time or if <b>iconx</b> is in the same directory as the executable.</dd> 
<dt><b>MSTKSIZE</b> (10000)</dt> 
<dd>The size, in words, of the main interpreter stack for <b>icont</b>.</dd> 
<dt><b>NOERRBUF</b></dt> 
<dd>By default, <b>&amp;errout</b> is buffered. If this variable is set, <b>&amp;errout</b> is not buffered.</dd> 
<dt><b>QLSIZE</b> (5000)</dt> 
<dd>The size, in bytes, of the region used for pointers to strings during garbage collection.</dd> 
<dt><b>STRSIZE</b> (500000)</dt> 
<dd>The initial size, in bytes, of the string space.</dd> 
<dt><b>TRACE</b></dt> 
<dd>The initial value of <b>&amp;trace</b>. If this variable has a value, it overrides the translation-time <b>-t</b> option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>icon</b>(1), a simpler command interface for embedding Icon programs in scripts.</p>
<p><i>The Icon Programming Language</i>. <br/> Griswold and Griswold, Peer-to-Peer, third edition, 1996. <br/> http://www.cs.arizona.edu/icon/lb3.htm.</p>
<p><i>Graphics Programming in Icon</i>. <br/> Griswold, Jeffery, and Townsend, Peer-to-Peer, 1998. <br/> http://www.cs.arizona.edu/icon/gb/index.htm.</p>
<p><i>The Icon Programming Language</i>. <br/> http://www.cs.arizona.edu/icon/.</p> <h2>CAVEATS</h2>
<p>Icon executables are not self-sufficient, but require the <b>iconx</b> interpreter. When distributing an Icon program in executable form, include a copy of <b>iconx</b> in the same directory.</p>
