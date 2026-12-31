---

title: "gpasm(1)"
name: "gpasm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpasm/"
description: "gpasm – GNU PIC assembler"
---

<p>gpasm – GNU PIC assembler</p> <h2>SYNOPSIS</h2>
<pre><code>gpasm [options] file</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of gputils and is limited to the meaning of the options. For complete and current documentation, refer to &quot;gputils.ps&quot; located in the gputils docs directory.</p> <h2>DESCRIPTION</h2>
<p><b>gpasm</b> is an assembler for Microchip (TM) PIC (TM) micro-controllers. It's intended to be compatible with the manufacturer's MPASM assembler. <b>gpasm</b> is part of gputils. Check the <b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1) manpage for details on other GNU PIC utilities.</p> <h2>OPTIONS</h2>
<p>Below is a summary of the <b>gpasm</b> options. <b>gpasm</b> options always supersede any settings in the source code.</p>
<dl> 
<dt><b>-a FMT</b>,<b> --hex-format FMT</b></dt> 
<dd>GPASM supports inhx8m, inhx8s, inhx16, and inhx32 hex file formats. This option controls which hex file format is used. The default is inhx32.</dd> 
<dt><b>-c</b>, <b>--object</b></dt> 
<dd>Output a relocatable object (new COFF format).</dd> 
<dt><b>-C</b>, <b>--old-coff</b></dt> 
<dd>Output a relocatable object (old COFF format).</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Output debug messages.</dd> 
<dt><b>-D SYM=VAL</b>,<b> --define SYM=VAL</b></dt> 
<dd>Define SYM with value VAL. This is equivalent to placing &quot;#define SYM VAL&quot; in the source.</dd> 
<dt><b>-e [ON|OFF]</b>,<b> --expand [ON|OFF]</b></dt> 
<dd>Macro expansion in the listing file is controlled using the EXPAND and NOEXPAND directives. This option can force either directive to be ignored. When &quot;ON&quot; is selected the macros are always expanded regardless of the presence of NOEXPAND. Likewise, &quot;OFF&quot; will force macros not to be expanded.</dd> 
<dt><b>-f</b>, <b>--full-address</b></dt> 
<dd>Show full address in .lst file at the memory map region.</dd> 
<dt><b>-g</b>, <b>--debug-info</b></dt> 
<dd>Use debug directives for COFF.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>All user defined symbols and macros are case sensitive. This option makes them case insensitive.</dd> 
<dt><b>-I DIR</b>,<b> --include DIR</b></dt> 
<dd>The top level assembly file is passed to gpasm as an argument. This file can contain INCLUDE directives. These directives open the specified file and then its contents are assembled. GPASM searches for these files in the local directory. If the file is not located, the default header path is checked. Finally, all paths specified using this argument are searched.</dd> 
<dt><b>-j</b>, <b>--sdcc-dev16-list</b></dt> 
<dd>Help to the extension of the pic16devices.txt file in the sdcc project. Using by itself, displays the all '16e' devices. Along with the '-p' option, shows only the specified device.</dd> 
<dt><b>-k</b>, <b>--error</b></dt> 
<dd>Enables creation of the error file.</dd> 
<dt><b>-l[12[ce]|14[cef]|16[ce]]</b>, <b>--list-chips[=([12[ce]|14[cef]|16[ce]])]</b></dt> 
<dd>List supported processors based on various aspects. (f =&gt; x)</dd> 
<dt><b>-L</b>, <b>--force-list</b></dt> 
<dd>Ignore NOLIST directives. This forces gpasm to print every line assembled in the list file output.</dd> 
<dt><b>-m</b>, <b>--dump</b></dt> 
<dd>Upon completion of the final pass of assembly, display the contents of instruction memory.</dd> 
<dt><b>--mpasm-compatible</b></dt> 
<dd>This option sets the MPASM compatibility mode.</dd> 
<dt><b>-M</b>, <b>--deps</b></dt> 
<dd>Output a dependency file.</dd> 
<dt><b>-n</b>, <b>--dos</b></dt> 
<dd>By default, gpasm generates hex files using ISO format. However, some device programmers required a DOS formatted file. This option will cause gpasm to generate a DOS formatted hex file.</dd> 
<dt><b>-o FILE</b>,<b> --output FILE</b></dt> 
<dd>Alternate name of output files. Option effect of: -- If the &quot;-c&quot; option included in the command line: FILE.o, FILE.lst, FILE.err (The &quot;FILE.o&quot; should specified.) -- If the &quot;-c&quot; option not included in the command line: FILE.hex, FILE.cod, FILE.lst, FILE.err (The &quot;FILE.hex&quot; should specified.)</dd> 
<dt><b>-p PROC</b>,<b> --processor PROC</b></dt> 
<dd>Select the processor.</dd> 
<dt><b>-P FILE</b>,<b> --preprocess FILE</b></dt> 
<dd>Write preprocessed asm file to FILE.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress anything sent to standard output.</dd> 
<dt><b>-r RADIX</b>,<b> --radix RADIX</b></dt> 
<dd>The supported radices are BIN, DEC, OCT, and HEX. The default is HEX.</dd> 
<dt><b>-s[12[ce]|14[cef]|16[ce]]</b>,</dt> 
<dd><b>--list-processor-properties[=([12[ce]|14[cef]|16[ce]])]</b> <p>Lists properties of the processors. Using by itself, displays the all devices or group of the devices. Along with the '-p' option, shows only the specified device. (f =&gt; x)</p> </dd> 
<dt><b>-S [0|1|2]</b>,<b> --strict [0|1|2]</b></dt> 
<dd>Set the strict level of the recommended instruction-parameters (W or F and A or B). The &quot;strict messages&quot; have higher priority than the warnings. (See: -w [0|1|2]) [0] 0: Is the default. No strict messages. 1: Show warning messages if one of is missing. 2: Show error messages if one of is missing.</dd> 
<dt><b>-t</b>, <b>--sdcc-dev14-list</b></dt> 
<dd>Help to the extension of the pic14devices.txt file in the sdcc project. Using by itself, displays the all '14' and '14e' devices. Along with the '-p' option, shows only the specified device.</dd> 
<dt><b>--strict-options</b></dt> 
<dd>If this is set, then an option may not be parameter of an another option. For example: -I -c</dd> 
<dt><b>-u</b>, <b>--absolute</b></dt> 
<dd>Use absolute paths.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the version information and exit.</dd> 
<dt><b>-w [0|1|2]</b>,<b> --warning [0|1|2]</b></dt> 
<dd>This option sets the message level. 0: Is the default. It will allow all messages, warnings and errors to be reported. 1: Will suppress the messages. 2: Will suppress the messages and warnings.</dd> 
<dt><b>-X</b>, <b>--macro-dereference</b></dt> 
<dd>Use the source from where the macro was invoked for errors.</dd> 
<dt><b>-y</b>, <b>--extended</b></dt> 
<dd>Enable 18xx extended mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Craig Franklin &lt;craigfranklin@users.sourceforge.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2004, 2005 James Bowman, Craig Franklin</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
