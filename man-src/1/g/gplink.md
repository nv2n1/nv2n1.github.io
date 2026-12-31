---

title: "gplink(1)"
name: "gplink"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gplink/"
description: "gplink – GNU PIC linker"
---

<p>gplink – GNU PIC linker</p> <h2>SYNOPSIS</h2>
<pre><code>gplink [options] [objects] [libraries]</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of gputils and is limited to the meaning of the options. For complete and current documentation, refer to &quot;gputils.ps&quot; located in the gputils docs directory.</p> <h2>DESCRIPTION</h2>
<p><b>gplink</b> combines a number of object and archive files, relocates their data, and ties up their symbol references. It outputs an executable for Microchip (TM) PIC (TM) micro-controllers. <b>gplink</b> is part of gputils. Check the <b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1) manpage for details on other GNU PIC utilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a FMT</b>,<b> --hex-format FMT</b></dt> 
<dd>gplink supports inhx8m, inhx8s, inhx16, and inhx32 hex file formats. This option controls which hex file format is used. The default is inhx32.</dd> 
<dt><b>-b OPT</b>,<b> --optimize-banksel OPT</b></dt> 
<dd>Remove unnecessary Banksel directives. [0]</dd> 
<dt><b>-B</b>,<b> --experimental-banksel</b></dt> 
<dd>Use experimental Banksel removal.</dd> 
<dt><b>-c</b>,<b> --object</b></dt> 
<dd>Output an executable object.</dd> 
<dt><b>-C</b>,<b> --no-cinit-warnings</b></dt> 
<dd>Disable this warnings of _cinit section with -O2 option: &quot;Relocation symbol _cinit has no section.&quot;</dd> 
<dt><b>-d</b>,<b> --debug</b></dt> 
<dd>Display debug messages.</dd> 
<dt><b>-f VALUE</b>,<b> --fill VALUE</b></dt> 
<dd>Fill unused unprotected program memory with value. The value supercedes the linker script fill value. The value must not be greater than 0xffff. The value is hex. The value may be preceeded by &quot;0x&quot;.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>-I DIR</b>,<b> --include DIR</b></dt> 
<dd>Specify include directory.</dd> 
<dt><b>-j</b>,<b> --no-save-local</b></dt> 
<dd>Disable the save of local registers to COD file.</dd> 
<dt><b>-l</b>,<b> --no-list</b></dt> 
<dd>Disable list file output.</dd> 
<dt><b>-m</b>,<b> --map</b></dt> 
<dd>Output a map file.</dd> 
<dt><b>--mplink-compatible</b></dt> 
<dd>This option sets the MPLINK compatibility mode.</dd> 
<dt><b>-o FILE</b>,<b> --output FILE</b></dt> 
<dd>Alternate name of the output file.</dd> 
<dt><b>-O OPT</b>,<b> --optimize OPT</b></dt> 
<dd>Optimization level. Default value is 1.</dd> 
<dt><b>-p OPT</b>,<b> --optimize-pagesel OPT</b></dt> 
<dd>Remove unnecessary Pagesel directives. [0]</dd> 
<dt><b>-P</b>,<b> --experimental-pagesel</b></dt> 
<dd>Use experimental Pagesel removal.</dd> 
<dt><b>-q</b>,<b> --quiet</b></dt> 
<dd>Suppress anything sent to standard output.</dd> 
<dt><b>-r</b>,<b> --use-shared</b></dt> 
<dd>Attempt to relocate unshared data sections to shared memory if relocation fails.</dd> 
<dt><b>-s FILE</b>,<b> --script FILE</b></dt> 
<dd>Linker script.</dd> 
<dt><b>-t SIZE</b>,<b> --stack SIZE</b></dt> 
<dd>Create a stack section.</dd> 
<dt><b>-S [0|1|2]</b>,<b> --strict [0|1|2]</b></dt> 
<dd>Set the strict level of the missing symbol. 0: This is the default. No message. 1: Show warning message if there is missing symbol. 2: Show error message if there is missing symbol.</dd> 
<dt><b>--strict-options</b></dt> 
<dd>If this is set, then an option may not be parameter of an another option. For example: -s --quiet</dd> 
<dt><b>-u</b>,<b> --macro symbol=[value]</b></dt> 
<dd>Add macro value for script.</dd> 
<dt><b>-v</b>,<b> --version</b></dt> 
<dd>Show the version information and exit.</dd> 
<dt><b>-w</b>,<b> --processor-mismatch</b></dt> 
<dd>Disable &quot;processor mismatch&quot; warning.</dd> 
<dt><b>-W</b>,<b> --experimental-pcallw</b></dt> 
<dd>Remove unnecessary PCALLW stubs created by SDCC.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Craig Franklin &lt;craigfranklin@users.sourceforge.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2004, 2005 Craig Franklin</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
