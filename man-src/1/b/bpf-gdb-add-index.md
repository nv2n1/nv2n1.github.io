---
title: "bpf-gdb-add-index(1)"
name: "bpf-gdb-add-index"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpf-gdb-add-index/"
description: "gdb-add-index – Add index files to speed up GDB"
---

<p>gdb-add-index – Add index files to speed up GDB</p> <h2>SYNOPSIS</h2>
<pre><code>gdb-add-index [-h | --help] [-v | --version] [--dwarf-5] filename</code></pre><h2>DESCRIPTION</h2>
<p>When GDB finds a symbol file, it scans the symbols in the file in order to construct an internal symbol table. This lets most GDB operations work quickly--at the cost of a delay early on. For large programs, this delay can be quite lengthy, so GDB provides a way to build an index, which speeds up startup.</p>
<p>To determine whether a file contains such an index, use the command &quot;readelf -S filename&quot;: the index is stored in a section named &quot;.gdb_index&quot; (pre-DWARF 5) or &quot;.debug_names&quot; and &quot;.debug_str&quot; (DWARF 5). Indexes can only be produced on systems which use ELF binaries and DWARF debug information (i.e., sections named &quot;.debug_*&quot;).</p>
<p>By default <b>gdb-add-index</b> will add a pre-DWARF 5 &quot;.gdb_index&quot; section to <i>filename</i>. With <b>--dwarf-5</b> the DWARF 5 section &quot;.debug_names&quot; is added instead.</p>
<p><i>filename</i> must be writable.</p>
<p><b>gdb-add-index</b> uses GDB, <b>objcopy</b>, and <b>readelf</b> found in the <b>PATH</b> environment variable. If you want to use different versions of these programs, you can specify them through the appropriate environment variables (see below).</p>
<p><b>gdb-add-index</b> exits with status 0 if it succeeds in creating the index for <i>filename</i> or greater than 0 if an error occurs.</p>
<p>See more in the GDB manual in node &quot;Index Files&quot; -- shell command &quot;info -f gdb -n &quot;Index Files&quot;&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dwarf-5</b></dt> 
<dd>Add DWARF 5 sections instead of previous &quot;.gdb_index&quot; section.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
<dd>List all options, with brief explanations.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Print version information and then exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GDB</b></dt> 
<dd>Full file name of the &quot;gdb&quot; program to use for index generation. If not set, the <b>PATH</b> will be searched for a &quot;gdb&quot; program.</dd> 
<dt><b>OBJCOPY</b></dt> 
<dd>Full file name of the &quot;objcopy&quot; program to use to copy section information into the given file. If not set, the <b>PATH</b> will be searched for a &quot;objcopy&quot; program.</dd> 
<dt><b>READELF</b></dt> 
<dd>Full file name of the &quot;readelf&quot; program to use to inspect properties of the given file. If not set, the <b>PATH</b> will be searched for a &quot;readelf&quot; program.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for GDB is maintained as a Texinfo manual. If the &quot;info&quot; and &quot;gdb&quot; programs and GDB's Texinfo documentation are properly installed at your site, the command</p>

<pre>        info gdb
</pre>
<p>should give you access to the complete manual.</p>
<p><i>Using GDB: A Guide to the GNU Source-Level Debugger</i>, Richard M. Stallman and Roland H. Pesch, July 1991.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1988-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;Free Software&quot; and &quot;Free Software Needs Free Documentation&quot;, with the Front-Cover Texts being &quot;A GNU Manual,&quot; and with the Back-Cover Texts as in (a) below.</p>
<p>(a) The FSF's Back-Cover Text is: &quot;You are free to copy and modify this GNU Manual. Buying copies from GNU Press supports the FSF in developing GNU and promoting software freedom.&quot;</p>
