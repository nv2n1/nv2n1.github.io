---
title: "sdastlcs90(1)"
name: "sdastlcs90"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdastlcs90/"
description: "ASxxxx – Series of microprocessor cross assemblers for SDCC."
---

<p>ASxxxx – Series of microprocessor cross assemblers for SDCC.</p> <h2>SYNOPSIS</h2>
<pre><code>sdas8051 [options] file1 [file2 file3 ... file6]
sdasgb [options] file1 [file2 file3 ... file6]
sdasz80 [options] file1 [file2 file3 ... file6]
sdas6808 [options] file1 [file2 file3 ... file6]
sdas390 [options] file1 [file2 file3 ... file6]
sdasrab [options] file1 [file2 file3 ... file6]
sdasstm8 [options] file1 [file2 file3 ... file6]
sdastlcs90 [options] file1 [file2 file3 ... file6]</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of <b>SDCC</b>, and is limited to the meaning of the options.</p>
<p>For complete and current documentation, refer to the <b>ASxxxx Cross Assembler Documentation, available in /usr/share/doc/sdcc-doc/aslink.</b></p> <h2>DESCRIPTION</h2>
<p>The <b>ASxxxx</b> assemblers are a series of microprocessor assemblers. Each assembler has a device specific section.</p>
<p><b>MCS51</b> family is supported by <b>sdas8051</b>. <br/> <b>Z80</b>family is supported by <b>sdasz80</b>. <br/> <b>GBZ80</b> (GameBoy Z80-like CPU) is supported by <b>sdasgb</b>. <br/> <b>Motorola 6808</b> family is supported by <b>sdas6808</b>.</p> <h2>OPTIONS</h2>
<p>The ASxxxx assemblers are command line oriented. The PC assemblers are started with the appropriate option(s) and file(s) to assemble following the assembler name.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>decimal listing.</dd> 
<dt><b>-q</b></dt> 
<dd>octal listing.</dd> 
<dt><b>-x</b></dt> 
<dd>hex listing (default)</dd>
</dl>
<p>The listing radix affects the .lst, .rel, and .sym files.</p>
<dl> 
<dt><b>-j</b></dt> 
<dd>add line number and debug information to file.</dd> 
<dt><b>-g</b></dt> 
<dd>undefined symbols made global.</dd> 
<dt><b>-a</b></dt> 
<dd>all user symbols made global.</dd> 
<dt><b>-l</b></dt> 
<dd>create list output file1.lst.</dd> 
<dt><b>-o</b></dt> 
<dd>create object output file1.rel.</dd> 
<dt><b>-s</b></dt> 
<dd>create symbol output file1.sym.</dd> 
<dt><b>-c</b></dt> 
<dd>generate sdcdb debug information</dd> 
<dt><b>-p</b></dt> 
<dd>disable listing pagination.</dd> 
<dt><b>-w</b></dt> 
<dd>wide listing format for symbol table.</dd> 
<dt><b>-z</b></dt> 
<dd>enable case sensitivity for symbols.</dd> 
<dt><b>-f</b></dt> 
<dd>flag relocatable references by ` in the listing file.</dd> 
<dt><b>-ff</b></dt> 
<dd>flag relocatable reference by mode in the listing file.</dd> 
<dt><b>-I</b></dt> 
<dd>add the named directory to the include file search path. This option may be used more than once. Directories are searched in the order given.</dd>
</dl>
<p>The file name for the .lst, .rel, and .sym files is the first file name specified in the command line. All output files are ascii text files which may be edited, copied, etc. The output files are the concatenation of all the input files, if files are to be assembled independently invoke the assembler for each file.</p>
<p>The .rel file contains a radix directive so that the linker will use the proper conversion for this file. Linked files may have different radices.</p>
<p>If the list <b>(l)</b> option is specified without the symbol table <b>(s)</b> option, the symbol table is placed at the end of the listing file.</p> <h2>SEE ALSO</h2>
<p>sdcc(1), aslink(1), asx8051, as-z80(1), as-gbz80(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
