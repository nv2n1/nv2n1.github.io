---
title: "bear(1)"
name: "bear"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bear/"
description: "Bear – a tool to generate compilation database for Clang tooling."
---

<p>Bear – a tool to generate compilation database for Clang tooling.</p> <h2>SYNOPSIS</h2>
<pre><code>bear [options] -- [build command]</code></pre><h2>DESCRIPTION</h2>
<p>The JSON compilation database &lt;http://clang.llvm.org/docs/JSONCompilationDatabase.html&gt; is used in Clang project to provide information how a single compilation unit was processed. When that is available then it is easy to re-run the compilation with different programs.</p>
<p>Bear executes the original build command and intercept the command executions issued by the build tool. From the log of command executions it tries to identify the compiler calls and creates the final compilation database.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Print version number.</dd> 
<dt>--help</dt> 
<dd>Print help message.</dd> 
<dt>--verbose</dt> 
<dd>Enable verbose logging.</dd> 
<dt>--output <i>file</i></dt> 
<dd>Specify output file. (Default file name provided.) The output is a JSON compilation database.</dd> 
<dt>--append</dt> 
<dd>Use previously generated output file and append the new entries to it. This way you can run Bear continuously during work, and it keeps the compilation database up to date. File deletion and addition are both considered. But build process change (compiler flags change) might cause duplicate entries.</dd> 
<dt>--config <i>file</i></dt> 
<dd>Specify a configuration file. The configuration file captures how the output should be formatted and which entries it shall contain.</dd> 
<dt>--force-preload</dt> 
<dd>Force to use the dynamic linker method of intercept command.</dd> 
<dt>--force-wrapper</dt> 
<dd>Force to use the compiler wrapper method of intercept command.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b></b><b>bear-intercept(1)</b><b></b></dt> 
<dd>Intercepts events that happened during the execution of the build command.</dd> 
<dt><b></b><b>bear-citnames(1)</b><b></b></dt> 
<dd>Deduce the semantics of the commands captured by bear-intercept(1).</dd>
</dl> <h2>OUTPUT</h2>
<p>The JSON compilation database definition changed over time. The current version of Bear generates entries where:</p>
<dl> 
<dt><b></b><b>directory</b><b></b></dt> 
<dd>has absolute path.</dd> 
<dt><b></b><b>file</b><b></b></dt> 
<dd>has absolute path.</dd> 
<dt><b></b><b>output</b><b></b></dt> 
<dd>has absolute path.</dd> 
<dt><b></b><b>arguments</b><b></b></dt> 
<dd>used instead of command to avoid shell escaping problems. (Configuration can force to emit the command field.) The compiler as the first argument has absolute path. Some non compilation related flags are filtered out from the final output.</dd>
</dl> <h2>CONFIG FILE</h2>
<p>Read bear-citnames(1) man page for the content of this file. bear is not reading the content of this file, but passing the file name to bear citnames command.</p> <h2>EXIT STATUS</h2>
<p>The exit status of the program is the exit status of the build command. Except when the program itself crashes, then it sets to non-zero.</p> <h2>TROUBLESHOOTING</h2>
<p>The potential problems you can face with are: the build with and without Bear behaves differently or the output is empty.</p>
<p>The most common cause for empty outputs is that the build command did not execute any commands. The reason for that could be, because incremental builds not running the compilers if everything is up-to-date. Remember, Bear does not understand the build file (eg.: makefile), but intercepts the executed commands.</p>
<p>The other common cause for empty output is that the build has a “configure” step, which captures the compiler to build the project. In case of Bear is using the <i>wrapper</i> mode (read bear-intercept(1) man page), it needs to run the configure step with Bear too (and discard that output), before run the build with Bear.</p>
<p>There could be many reasons for any of these failures. It’s better to consult with the project wiki page for known problems, before open a bug report.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2024 by László Nagy &lt;https://github.com/rizsotto/Bear&gt;</p> <h2>AUTHORS</h2>
<p>László Nagy.</p>
