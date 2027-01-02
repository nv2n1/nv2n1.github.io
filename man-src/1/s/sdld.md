---
title: "sdld(1)"
name: "sdld"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdld/"
description: "SDLD – companion linker for the ASxxxx assemblers."
---

<p>SDLD – companion linker for the ASxxxx assemblers.</p> <h2>SYNOPSIS</h2>
<pre><code>sdld [-Options] [-Option with arg] file
sdld [-Options] [-Option with arg] outfile file1 [file2 ...]
sdldgb [-Options] [-Option with arg] file
sdldgb [-Options] [-Option with arg] outfile file1 [file2 ...]
sdldz80 [-Options] [-Option with arg] file
sdldz80 [-Options] [-Option with arg] outfile file1 [file2 ...]
sdld6808 [-Options] [-Option with arg] file
sdld6808 [-Options] [-Option with arg] outfile file1 [file2 ...]</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of <b>SDCC</b>, and is limited to the meaning of the options.</p>
<p>For complete and current documentation, refer to the <b>ASxxxx Cross Assembler Documentation, available in /usr/share/doc/sdcc-doc/aslink.</b></p> <h2>DESCRIPTION</h2>
<p>The <b>ASLINK</b> is general relocating companion linker for the <b>ASxxx</b> assemblers.</p>
<p><b>MCS51</b> family is supported by <b>sdld</b>. <br/> <b>Z80</b>family is supported by <b>sdldz80</b>. <br/> <b>GBZ80</b> (GameBoy Z80-like CPU) is supported by <b>sdldgb</b>. <br/> <b>Motorola 6808</b> family is supported by <b>sdld6808</b>.</p> <h2>OPTIONS</h2>
<p>The linker may run in the command line mode or command file modes. The allowed startup linker commands are:</p>
<dl> 
<dt><b>-c/-f</b></dt> 
<dd>command line / command file modes</dd> 
<dt><b>-p/-n</b></dt> 
<dd>enable/disable echo file.lnk input to stdout</dd>
</dl>
<p>If command line mode is selected, all linker commands come from stdin, if the command file mode is selected the commands are input from the specified file (extension must be .lnk).</p>
<p>After invoking the linker the valid options are: <b>Libraries</b></p>
<dl> 
<dt><b>-k </b><i>library directory path</i><b> (one definition per line)</b></dt> 
<dd>This specifies one possible path to an object library. More than one path is allowed.</dd> 
<dt><b>-l </b><i>library file specification</i><b> (one definition per line)</b></dt> 
<dd>This specifies a possible library file. More than one file is allowed.</dd>
</dl>
<p><b>Relocation</b></p>
<dl> 
<dt><b>-b </b><i>area base address = expression</i><b> (one definition per line)</b></dt> 
<dd>This specifies an area base address where the expression may contain constants and/or defined symbols from the linked files.</dd> 
<dt><b>-g </b><i>global symbol = expression</i><b> (one definition per line)</b></dt> 
<dd>This specifies the value for the symbol where the expression may contain constants and/or defined symbols from the linked files.</dd>
</dl>
<p><b>Map format:</b></p>
<dl> 
<dt><b>-m</b></dt> 
<dd>Generate a map file (file.map). This file contains a list of the symbols (by area) with absolute addresses, sizes of linked areas, and other linking information.</dd> 
<dt><b>-w</b></dt> 
<dd>Specifies that a wide listing format be used for the map file.</dd> 
<dt><b>-x</b></dt> 
<dd>Hexadecimal (default).</dd> 
<dt><b>-d</b></dt> 
<dd>Decimal.</dd> 
<dt><b>-q</b></dt> 
<dd>Octal.</dd>
</dl>
<p><b>Output:</b></p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Intel Hex (file.ihx) image output file.</dd> 
<dt><b>-s</b></dt> 
<dd>Motorola S19 (file.s19) image output file.</dd> 
<dt><b>-j</b></dt> 
<dd>Produce NoICE debug as file (file.noi)</dd> 
<dt><b>-z</b></dt> 
<dd>Produce SDCdb debug as file (file.cdb).</dd>
</dl>
<p><b>Lists:</b></p>
<dl> 
<dt><b>-u</b></dt> 
<dd>Generate an updated listing file (file.rst) derived from the relocated addresses and data from the linker.</dd>
</dl>
<p><b>Miscellaneous:</b></p>
<dl> 
<dt><b>-a</b></dt> 
<dd>[iram-size] Check for internal RAM overflow.</dd> 
<dt><b>-v</b></dt> 
<dd>[xram-size] Check for external RAM overflow.</dd> 
<dt><b>-w</b></dt> 
<dd>[code-size] Check for code overflow.</dd> 
<dt><b>-y</b></dt> 
<dd>Generate memory usage summary file (file.mem).</dd> 
<dt><b>-Y</b></dt> 
<dd>Pack internal ram.</dd> 
<dt><b>-A</b></dt> 
<dd>[stack-size] Allocate space for stack.</dd>
</dl>
<p><b>End:</b></p>
<dl> 
<dt><b>-e </b></dt> 
<dd>or null line, terminates input to the linker.</dd> 
<dt><b>fileN</b></dt> 
<dd>Files to be linked. Files may be on the same line as the above options or on a separate line(s) one file per line or multiple files separated by spaces or tabs.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>sdcc(1), asxxxx(1), sdldz80(1), sdldgb(1), sdld6808(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
