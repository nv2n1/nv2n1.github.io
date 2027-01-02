---
title: "eu-srcfiles(1)"
name: "eu-srcfiles"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eu-srcfiles/"
description: "eu-srcfiles – Lists the source files of a DWARF/ELF file."
---

<p>eu-srcfiles – Lists the source files of a DWARF/ELF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>eu-srcfiles [-0|--null] [-c|--cu-only] [-v|--verbose] [-z|--zip] INPUT</code></pre><h2>DESCRIPTION</h2>
<p><b>eu-srcfiles</b> lists all the source files of a given DWARF/ELF file. This list is based on a search of the DWARF debuginfo, which may be automatically fetched by debuginfod if applicable. The target file may be an executable, a coredump, a process, or even the running kernel. The default input is the file 'a.out'. The source file names are made unique by prepending the full path name and then printed to standard output. The source files can be placed in a zip file that is sent to stdout.</p>
<p>Note that all occurrences of '/./' and '/../' in the path name are canonicalized.</p>
 <h2>INPUT OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent.</p>
<dl> 
<dt><b>--core=COREFILE</b></dt> 
<dd>Find addresses from signatures found in COREFILE.  </dd> 
<dt><b>--debuginfo-path=PATH</b></dt> 
<dd>Search path for separate debuginfo files.  </dd> 
<dt><b>-e FILE</b>, <b>--executable=FILE</b></dt> 
<dd>Find addresses in FILE.  </dd> 
<dt><b>-k</b>, <b>--kernel</b></dt> 
<dd>Find addresses in the running kernel.  </dd> 
<dt><b>-K</b>, <b>--offline-kernel[=RELEASE]</b></dt> 
<dd>Kernel with all modules.  </dd> 
<dt><b>-M FILE</b>, <b>--linux-process-map=FILE</b></dt> 
<dd>Find addresses in files mapped as read from FILE in Linux /proc/PID/maps format.  </dd> 
<dt><b>-p PID</b>, <b>--pid=PID</b></dt> 
<dd>Find addresses in files mapped into process PID.  </dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Give this help list.  </dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.  </dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<dl> 
<dt><b>-0, --null</b></dt> 
<dd>Separate items by a null instead of a newline.  </dd> 
<dt><b>-b, --no-backup</b></dt> 
<dd>Disables local source file search when debuginfod fails to fetch files. This option is only applicable when fetching and zipping files.  </dd> 
<dt><b>-c, --cu-only</b></dt> 
<dd>Only list the CU (compilation unit) names.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity of logging messages.  </dd> 
<dt><b>-z, --zip</b></dt> 
<dd>Zip all the source files and send to stdout. By default, files will be automatically fetched by debuginfod (if applicable) or locally as a backup. Any source files that were not found will not be archived.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>List all source files for a binary. <br/>
</p> <pre><b></b>
<b>eu-srcfiles -e /bin/ls</b>
<b></b></pre> <p>List all compilation units (CU) names for a given process (including shared libraries). <br/>
</p> <pre><b></b>
<b>eu-srcfiles -c -p $$</b>
<b></b></pre> <p>List source files of a binary based on its buildid, using debuginfod. <br/>
</p> <pre><b></b>
<b>binary=`debuginfod-find executable 9c22d8d9e42bd051ffdc1064fdfd456ba781c629`</b>
<b>eu-srcfiles -c -e $binary</b>
<b></b></pre> <p>Show the source code of the first CU of a shared library. <br/>
</p> <pre><b></b>
<b>binary=/usr/lib64/libc.so.6</b>
<b>srcfile=`eu-srcfiles -c -e $binary | head -1`</b>
<b>cat `debuginfod-find source $binary $srcfile`</b>
<b></b></pre> <p>List the source files of a kernel image. <br/>
</p> <pre><b></b>
<b>eu-srcfiles -e /boot/vmlinuz-`uname -r`</b>
<b></b></pre> <p>Zip all the source files for a binary. <br/>
</p> <pre><b></b>
<b>eu-srcfiles -z -e /bin/ls &gt; ls.zip</b>
<b></b></pre> 
 <h2>AUTHOR</h2>
<p>Written by Housam Alamour.</p>
 <h2>REPORTING BUGS</h2>
<p>Please reports bugs at https://sourceware.org/bugzilla/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2023 Red Hat Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
