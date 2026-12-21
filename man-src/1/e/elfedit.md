---

title: "elfedit(1)"
name: "elfedit"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elfedit/"
description: "elfedit – update ELF header and program property of ELF files"
---

<p>elfedit – update ELF header and program property of ELF files</p> <h2>SYNOPSIS</h2>
<pre><code>elfedit [--input-mach=machine]
  
   [--input-type=type]
  
   [--input-osabi=osabi]
  
   [--input-abiversion=version]
  
   --output-mach=machine
  
   --output-type=type
  
   --output-osabi=osabi
  
   --output-abiversion=version
  
   --enable-x86-feature=feature
  
   --disable-x86-feature=feature
  
   [-v|--version]
  
   [-h|--help]
  
   elffile...</code></pre><h2>DESCRIPTION</h2>
<p><b>elfedit</b> updates the ELF header and program property of ELF files which have the matching ELF machine and file types. The options control how and which fields in the ELF header and program property should be updated.</p>
<p><i>elffile</i>... are the ELF files to be updated. 32-bit and 64-bit ELF files are supported, as are archives containing ELF files.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. At least one of the <b>--output-mach</b>, <b>--output-type</b>, <b>--output-osabi</b>, <b>--output-abiversion</b>, <b>--enable-x86-feature</b> and <b>--disable-x86-feature</b> options must be given.</p>
<dl> 
<dt><b>--input-mach=</b><i>machine</i></dt> 
<dd>Set the matching input ELF machine type to <i>machine</i>. If <b>--input-mach</b> isn't specified, it will match any ELF machine types. <p>The supported ELF machine types are, <i>i386</i>, <i>IAMCU</i>, <i>L1OM</i>, <i>K1OM</i> and <i>x86-64</i>.</p> </dd> 
<dt><b>--output-mach=</b><i>machine</i></dt> 
<dd>Change the ELF machine type in the ELF header to <i>machine</i>. The supported ELF machine types are the same as <b>--input-mach</b>.</dd> 
<dt><b>--input-type=</b><i>type</i></dt> 
<dd>Set the matching input ELF file type to <i>type</i>. If <b>--input-type</b> isn't specified, it will match any ELF file types. <p>The supported ELF file types are, <i>rel</i>, <i>exec</i> and <i>dyn</i>.</p> </dd> 
<dt><b>--output-type=</b><i>type</i></dt> 
<dd>Change the ELF file type in the ELF header to <i>type</i>. The supported ELF types are the same as <b>--input-type</b>.</dd> 
<dt><b>--input-osabi=</b><i>osabi</i></dt> 
<dd>Set the matching input ELF file OSABI to <i>osabi</i>. If <b>--input-osabi</b> isn't specified, it will match any ELF OSABIs. <p>The supported ELF OSABIs are, <i>none</i>, <i>HPUX</i>, <i>NetBSD</i>, <i>GNU</i>, <i>Linux</i> (alias for <i>GNU</i>), <i>Solaris</i>, <i>AIX</i>, <i>Irix</i>, <i>FreeBSD</i>, <i>TRU64</i>, <i>Modesto</i>, <i>OpenBSD</i>, <i>OpenVMS</i>, <i>NSK</i>, <i>AROS</i> and <i>FenixOS</i>.</p> </dd> 
<dt><b>--output-osabi=</b><i>osabi</i></dt> 
<dd>Change the ELF OSABI in the ELF header to <i>osabi</i>. The supported ELF OSABI are the same as <b>--input-osabi</b>.</dd> 
<dt><b>--input-abiversion=</b><i>version</i></dt> 
<dd>Set the matching input ELF file ABIVERSION to <i>version</i>. <i>version</i> must be between 0 and 255. If <b>--input-abiversion</b> isn't specified, it will match any ELF ABIVERSIONs.</dd> 
<dt><b>--output-abiversion=</b><i>version</i></dt> 
<dd>Change the ELF ABIVERSION in the ELF header to <i>version</i>. <i>version</i> must be between 0 and 255.</dd> 
<dt><b>--enable-x86-feature=</b><i>feature</i></dt> 
<dd>Set the <i>feature</i> bit in program property in <i>exec</i> or <i>dyn</i> ELF files with machine types of <i>i386</i> or <i>x86-64</i>. The supported features are, <i>ibt</i>, <i>shstk</i>, <i>lam_u48</i> and <i>lam_u57</i>.</dd> 
<dt><b>--disable-x86-feature=</b><i>feature</i></dt> 
<dd>Clear the <i>feature</i> bit in program property in <i>exec</i> or <i>dyn</i> ELF files with machine types of <i>i386</i> or <i>x86-64</i>. The supported features are the same as <b>--enable-x86-feature</b>. <p>Note: <b>--enable-x86-feature</b> and <b>--disable-x86-feature</b> are available only on hosts with <b>mmap</b> support.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number of <b>elfedit</b>.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display the command-line options understood by <b>elfedit</b>.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
