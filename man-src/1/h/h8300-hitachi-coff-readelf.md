---
title: "h8300-hitachi-coff-readelf(1)"
name: "h8300-hitachi-coff-readelf"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-readelf/"
description: "readelf – Displays information about ELF files."
---

<p>readelf – Displays information about ELF files.</p> <h2>SYNOPSIS</h2>
<pre><code>readelf [-a⎪--all]
[-h⎪--file-header]
[-l⎪--program-headers⎪--segments]
[-S⎪--section-headers⎪--sections]
[-g⎪--section-groups]
[-e⎪--headers]
[-s⎪--syms⎪--symbols]
[-n⎪--notes]
[-r⎪--relocs]
[-u⎪--unwind]
[-d⎪--dynamic]
[-V⎪--version-info]
[-A⎪--arch-specific]
[-D⎪--use-dynamic]
[-x &lt;number&gt;⎪--hex-dump=&lt;number&gt;]
[-w[liaprmfFsoR]⎪
--debug-dump[=line,=info,=abbrev,=pubnames,=aranges,=macro,=frames,=frames-interp,=str,=loc,=Ranges]]
[-I⎪-histogram]
[-v⎪--version]
[-W⎪--wide]
[-H⎪--help]
elffile...</code></pre><h2>DESCRIPTION</h2>
<p><b>readelf</b> displays information about one or more ELF format object files. The options control what particular information to display.</p>
<p><i>elffile</i>... are the object files to be examined. 32-bit and 64-bit ELF files are supported, as are archives containing ELF files.</p>
<p>This program performs a similar function to <b>objdump</b> but it goes into more detail and it exists independently of the BFD library, so if there is a bug in BFD then readelf will not be affected.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. At least one option besides <b>-v</b> or <b>-H</b> must be given.</p>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--all</b></dt> 
<dd>Equivalent to specifiying <b>--file-header</b>, <b>--program-headers</b>, <b>--sections</b>, <b>--symbols</b>, <b>--relocs</b>, <b>--dynamic</b>, <b>--notes</b> and <b>--version-info</b>.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--file-header</b></dt> 
<dd>Displays the information contained in the ELF header at the start of the file.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--program-headers</b></dt> 
 
<dt><b>--segments</b></dt> 
<dd>Displays the information contained in the file's segment headers, if it has any.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--sections</b></dt> 
 
<dt><b>--section-headers</b></dt> 
<dd>Displays the information contained in the file's section headers, if it has any.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--section-groups</b></dt> 
<dd>Displays the information contained in the file's section groups, if it has any.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--symbols</b></dt> 
 
<dt><b>--syms</b></dt> 
<dd>Displays the entries in symbol table section of the file, if it has one.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--headers</b></dt> 
<dd>Display all the headers in the file. Equivalent to <b>-h -l -S</b>.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--notes</b></dt> 
<dd>Displays the contents of the NOTE segments and/or sections, if any.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--relocs</b></dt> 
<dd>Displays the contents of the file's relocation section, if it has one.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unwind</b></dt> 
<dd>Displays the contents of the file's unwind section, if it has one. Only the unwind sections for IA64 ELF files are currently supported.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--dynamic</b></dt> 
<dd>Displays the contents of the file's dynamic section, if it has one.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version-info</b></dt> 
<dd>Displays the contents of the version sections in the file, it they exist.</dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--arch-specific</b></dt> 
<dd>Displays architecture-specific information in the file, if there is any.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--use-dynamic</b></dt> 
<dd>When displaying symbols, this option makes <b>readelf</b> use the symbol table in the file's dynamic section, rather than the one in the symbols section.</dd> 
<dt><b>-x &lt;number&gt;</b></dt> 
 
<dt><b>--hex-dump=&lt;number&gt;</b></dt> 
<dd>Displays the contents of the indicated section as a hexadecimal dump.</dd> 
<dt><b>-w[liaprmfFsoR]</b></dt> 
 
<dt><b>--debug-dump[=line,=info,=abbrev,=pubnames,=aranges,=macro,=frames,=frames-interp,=str,=loc,=Ranges]</b></dt> 
<dd>Displays the contents of the debug sections in the file, if any are present. If one of the optional letters or words follows the switch then only data found in those specific sections will be dumped.</dd> 
<dt><b>-I</b></dt> 
 
<dt><b>--histogram</b></dt> 
<dd>Display a histogram of bucket list lengths when displaying the contents of the symbol tables.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number of readelf.</dd> 
<dt><b>-W</b></dt> 
 
<dt><b>--wide</b></dt> 
<dd>Don't break output lines to fit into 80 columns. By default <b>readelf</b> breaks section header and segment listing lines for 64-bit ELF files, so that they fit into 80 columns. This option causes <b>readelf</b> to print each section header resp. each segment one a single line, which is far more readable on terminals wider than 80 columns.</dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display the command line options understood by <b>readelf</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
