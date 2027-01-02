---
title: "eu-elfclassify(1)"
name: "eu-elfclassify"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eu-elfclassify/"
description: "eu-elfclassify – Determine the type of an ELF file."
---

<p>eu-elfclassify – Determine the type of an ELF file.</p> <h2>SYNOPSIS</h2>
<pre><code>eu-elfclassify [--core]
[--debug-only]
[--elf]
[--elf-archive]
[--elf-file]
[--executable]
[--library]
[--linux-kernel-module]
[--loadable]
[--program]
[--shared]
[--unstripped]
[-f| --file]
[--no-stdin]
[--stdin]
[--stdin0]
[-z| --compressed]
[--matching]
[--no-print]
[--not-matching]
[--print]
[--print0]
[-q| --quiet]
[-v| --verbose]
[-?| --help]
[--usage]
[-V| --version] elffile...</code></pre><h2>DESCRIPTION</h2>
<p><b>eu-elfclassify</b> identifies the primary purpose of a particular kind of <br/> ELF file or files</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. All of the classification options must apply at the same time to a particular file. Classification options can be negated using a <b>--not-</b> prefix.</p> <h3>Classification Options</h3>
<dl> 
<dt><b>--core</b></dt> 
<dd>File is an ELF core dump file.</dd> 
<dt>--debug-only</dt> 
<dd>File is a debug only ELF file (separate .debug, .dwo or dwz multi-file).</dd> 
<dt><b>--elf</b></dt> 
<dd>File looks like an ELF object or archive/static library (default).</dd> 
<dt><b>--elf-archive</b></dt> 
<dd>File is an ELF archive or static library.</dd> 
<dt><b>--elf-file</b></dt> 
<dd>File is an regular ELF object (not an archive/static library).</dd> 
<dt><b>--executable</b></dt> 
<dd>File is (primarily) an ELF program executable (not primarily a DS.O)</dd> 
<dt><b>--library</b></dt> 
<dd>File is an ELF shared object (DSO) (might also be an executable).</dd> 
<dt><b>--linux-kernel-module</b></dt> 
<dd>File is a linux kernel module.</dd> 
<dt><b>--loadable</b></dt> 
<dd>File is a loadable ELF object (program or shared object).</dd> 
<dt><b>--program</b></dt> 
<dd>File is an ELF program executable (might also be a DSO).</dd> 
<dt><b>--shared</b></dt> 
<dd>File is (primarily) an ELF shared object (DSO) (not primarily an executable).</dd> 
<dt><b>--unstripped</b></dt> 
<dd>File is an ELF file with symbol table or .debug_* sections and can be stripped further.</dd>
</dl> <h3>Input flags</h3>
<dl> 
<dt><b>-f</b></dt> 
 
<dt><b>--file</b></dt> 
<dd>Only classify regular (not symlink nor special device) files.</dd> 
<dt><b>--no-stdin</b></dt> 
<dd>Do not read files from standard input (default).</dd> 
<dt><b>--stdin</b></dt> 
<dd>Also read file names to process from standard input, separated by newlines.</dd> 
<dt><b>--stdin0</b></dt> 
<dd>Also read file names to process from standard input, separated by ASCII NUL bytes.</dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--compressed</b></dt> 
<dd>Try to open compressed files or embedded (kernel) ELF images.</dd>
</dl> <h3>Output flags</h3>
<dl> 
<dt><b>--matching</b></dt> 
<dd>If printing file names, print matching files (default).</dd> 
<dt><b>--no-print</b></dt> 
<dd>Do not output file names.</dd> 
<dt><b>--not-matching</b></dt> 
<dd>If printing file names, print files that do not match.</dd> 
<dt><b>--print</b></dt> 
<dd>Output names of files, separated by newline.</dd> 
<dt><b>--print0</b></dt> 
<dd>Output names of files, separated by ASCII NUL.</dd>
</dl> <h3>Additional flags</h3>
<dl> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Suppress some error output (counterpart to --verbose).</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Output additional information (can be specified multiple times).</dd> 
<dt><b>-?</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Give this help list.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print program version.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Florian Wiemer.</p> <h2>REPORTING BUGS</h2>
<p>Please reports bugs at https://sourceware.org/bugzilla/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 Red Hat Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
