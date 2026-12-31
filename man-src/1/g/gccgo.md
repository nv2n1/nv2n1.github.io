---

title: "gccgo(1)"
name: "gccgo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gccgo/"
description: "gccgo – A GCC-based compiler for the Go language"
---

<p>gccgo – A GCC-based compiler for the Go language</p> <h2>SYNOPSIS</h2>
<p>gccgo [-c|-S] [-g] [-pg] [-Olevel] [-Idir...] [-Ldir...] [-o outfile] infile...</p><p>Only the most useful options are listed here; see below for the remainder.</p><h2>DESCRIPTION</h2>
<p>The <b>gccgo</b> command is a frontend to <b>gcc</b> and supports many of the same options. This manual only documents the options specific to <b>gccgo</b>.</p>
<p>The <b>gccgo</b> command may be used to compile Go source code into an object file, link a collection of object files together, or do both in sequence.</p>
<p>Go source code is compiled as packages. A package consists of one or more Go source files. All the files in a single package must be compiled together, by passing all the files as arguments to <b>gccgo</b>. A single invocation of <b>gccgo</b> may only compile a single package.</p>
<p>One Go package may &quot;import&quot; a different Go package. The imported package must have already been compiled; <b>gccgo</b> will read the import data directly from the compiled package. When this package is later linked, the compiled form of the package must be included in the link command.</p>
<p>Go programs must generally be compiled with debugging information, and <b>-g1</b> is the default as described below. Stripping a Go program will generally cause it to misbehave or fail.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b><i>dir</i></dt> 
<dd>Specify a directory to use when searching for an import package at compile time.</dd> 
<dt><b>-L</b><i>dir</i></dt> 
<dd>When linking, specify a library search directory, as with <b>gcc</b>.</dd> 
<dt><b>-fgo-pkgpath=</b><i>string</i></dt> 
<dd>Set the package path to use. This sets the value returned by the PkgPath method of reflect.Type objects. It is also used for the names of globally visible symbols. The argument to this option should normally be the string that will be used to import this package after it has been installed; in other words, a pathname within the directories specified by the <b>-I</b> option.</dd> 
<dt><b>-fgo-prefix=</b><i>string</i></dt> 
<dd>An alternative to <b>-fgo-pkgpath</b>. The argument will be combined with the package name from the source file to produce the package path. If <b>-fgo-pkgpath</b> is used, <b>-fgo-prefix</b> will be ignored. <p>Go permits a single program to include more than one package with the same name in the &quot;package&quot; clause in the source file, though obviously the two packages must be imported using different pathnames. In order for this to work with <b>gccgo</b>, either <b>-fgo-pkgpath</b> or <b>-fgo-prefix</b> must be specified when compiling a package.</p> <p>Using either <b>-fgo-pkgpath</b> or <b>-fgo-prefix</b> disables the special treatment of the &quot;main&quot; package and permits that package to be imported like any other.</p> </dd> 
<dt><b>-fgo-relative-import-path=</b><i>dir</i></dt> 
<dd>A relative import is an import that starts with <i>./</i> or <i>../</i>. If this option is used, <b>gccgo</b> will use <i>dir</i> as a prefix for the relative import when searching for it.</dd> 
<dt><b>-frequire-return-statement</b></dt> 
 
<dt><b>-fno-require-return-statement</b></dt> 
<dd>By default <b>gccgo</b> will warn about functions which have one or more return parameters but lack an explicit &quot;return&quot; statement. This warning may be disabled using <b>-fno-require-return-statement</b>.</dd> 
<dt><b>-fgo-check-divide-zero</b></dt> 
<dd>Add explicit checks for division by zero. In Go a division (or modulos) by zero causes a panic. On Unix systems this is detected in the runtime by catching the &quot;SIGFPE&quot; signal. Some processors, such as PowerPC, do not generate a SIGFPE on division by zero. Some runtimes do not generate a signal that can be caught. On those systems, this option may be used. Or the checks may be removed via <b>-fno-go-check-divide-zero</b>. This option is currently on by default, but in the future may be off by default on systems that do not require it.</dd> 
<dt><b>-fgo-check-divide-overflow</b></dt> 
<dd>Add explicit checks for division overflow. For example, division overflow occurs when computing &quot;INT_MIN / -1&quot;. In Go this should be wrapped, to produce &quot;INT_MIN&quot;. Some processors, such as x86, generate a trap on division overflow. On those systems, this option may be used. Or the checks may be removed via <b>-fno-go-check-divide-overflow</b>. This option is currently on by default, but in the future may be off by default on systems that do not require it.</dd> 
<dt><b>-fno-go-optimize-allocs</b></dt> 
<dd>Disable escape analysis, which tries to allocate objects on the stack rather than the heap.</dd> 
<dt><b>-fgo-debug-escape</b><i>n</i></dt> 
<dd>Output escape analysis debugging information. Larger values of <i>n</i> generate more information.</dd> 
<dt><b>-fgo-debug-escape-hash=</b><i>n</i></dt> 
<dd>A hash value to debug escape analysis. <i>n</i> is a binary string. This runs escape analysis only on functions whose names hash to values that match the given suffix <i>n</i>. This can be used to binary search across functions to uncover escape analysis bugs.</dd> 
<dt><b>-fgo-debug-optimization</b></dt> 
<dd>Output optimization diagnostics.</dd> 
<dt><b>-fgo-c-header=</b><i>file</i></dt> 
<dd>Write top-level named Go struct definitions to <i>file</i> as C code. This is used when compiling the runtime package.</dd> 
<dt><b>-fgo-compiling-runtime</b></dt> 
<dd>Apply special rules for compiling the runtime package. Implicit memory allocation is forbidden. Some additional compiler directives are supported.</dd> 
<dt><b>-fgo-embedcfg=</b><i>file</i></dt> 
<dd>Identify a JSON file used to map patterns used with special &quot;//go:embed&quot; comments to the files named by the patterns. The JSON file should have two components: &quot;Patterns&quot; maps each pattern to a list of file names, and &quot;Files&quot; maps each file name to a full path to the file. This option is intended for use by the <b>go</b> command to implement &quot;//go:embed&quot;.</dd> 
<dt><b>-fgo-importcfg=</b><i>file</i></dt> 
<dd>Identify a file that provides mappings for import package paths found in the Go source files. The file can contain two commands: &quot;importpath&quot; to rename import paths for vendoring and &quot;packagefile&quot; to map from package path to files containing export data. This option is intended for use by the <b>go</b> command.</dd> 
<dt><b>-g</b></dt> 
<dd>This is the standard <b>gcc</b> option. It is mentioned here because by default <b>gccgo</b> turns on debugging information generation with the equivalent of the standard option <b>-g1</b>. This is because Go programs require debugging information to be available in order to get backtrace information. An explicit <b>-g0</b> may be used to disable the generation of debugging information, in which case certain standard library functions, such as &quot;runtime.Callers&quot;, will not operate correctly.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gpl/">gpl</a></b>(7), <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7), <b><a href="/docs/linux/man/7-fsf-funding/">fsf-funding</a></b>(7), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) and the Info entries for <i>gccgo</i> and <i>gcc</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, the Front-Cover Texts being (a) (see below), and with the Back-Cover Texts being (b) (see below). A copy of the license is included in the man page <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7).</p>
<p>(a) The FSF's Front-Cover Text is:</p>

<pre>     A GNU Manual
</pre>
<p>(b) The FSF's Back-Cover Text is:</p>

<pre>     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
</pre>
