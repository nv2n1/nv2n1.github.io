---
title: "bear-intercept(1)"
name: "bear-intercept"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bear-intercept/"
description: "bear-intercept – intercept command executions in user space."
---

<p>bear-intercept – intercept command executions in user space.</p> <h2>SYNOPSIS</h2>
<pre><code>bear intercept [options] -- [build command]</code></pre><h2>DESCRIPTION</h2>
<p>The command executes the given build command and generates an output file which contains all process execution related events has happened during the build.</p>
<p>The process execution events are: start, signal, termination. The output will contain only the child processes. Depending on the interception mode the output might only contain a subset of the executed commands. Interception modes are:</p>
<dl> 
<dt>•</dt> 
<dd><i>preload</i> uses the LD_PRELOAD or DYLD_INSERT_LIBRARIES mechanisms provided by the dynamic linker. The pre-loaded library hijacks the process execution calls, and executes a supervisor process, which reports the execution. The method fails when the executable statically linked, or security protection disables the dynamic linker.</dd> 
<dt>•</dt> 
<dd><i>wrapper</i> mode interpose a wrapper program to the build. The wrapper sends execution report and calls the original program. The method fails when the build system is not flexible enough for interposing build tools.</dd>
</dl>
<p>The reports are collected by the intercept over a gRPC interface, and written into an output file.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Print version number.</dd> 
<dt>--help</dt> 
<dd>Print help message.</dd> 
<dt>--verbose</dt> 
<dd>Enable verbose logging.</dd> 
<dt>--output <i>file</i></dt> 
<dd>Specify output file. (Default file name provided.) The output is a command execution list, with some extra information. The syntax is detailed in a separate section.</dd> 
<dt>--force-preload</dt> 
<dd>Force to use the preload method to intercept the children processes.</dd> 
<dt>--force-wrapper</dt> 
<dd>Force to use the wrapper method to intercept the children processes.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of the program is the exit status of the build command. Except when the program itself crashes, then it sets to non-zero.</p> <h2>OUTPUT FILE</h2>
<p>The output file has JSON lines (https://jsonlines.org/) format, where each line terminated with \n line separator and each line is a JSON object.</p>
<p>The JSON objects are process execution events: process start, process got signal, process terminated. (For the schema of these events, please consult with the source code of this project.)</p> <h2>TROUBLESHOOTING</h2>
<p>The potential problems you can face with are: the build with and without the interception behaves differently (eg.: the build crash with the intercept tool, but succeed otherwise). The output is empty, and it failed to intercept the children process execution by the build command.</p>
<p>The most common cause for empty outputs is that the build command did not execute any commands. The reason for that could be, because incremental builds not running the compilers if everything is up-to-date. Remember, this program does not understand the build file (eg.: makefile), but intercepts the executed commands.</p>
<p>There could be many reasons for any of these failures. It’s better to consult with the project wiki page for known problems, before open a bug report.</p> <h2>SEE ALSO</h2>
<p>bear(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2024 by László Nagy &lt;https://github.com/rizsotto/Bear&gt;</p> <h2>AUTHORS</h2>
<p>László Nagy.</p>
