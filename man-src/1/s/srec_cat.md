---
title: "srec_cat(1)"
name: "srec_cat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srec_cat/"
description: "srec_cat – manipulate EPROM load files"
---

<p>srec_cat – manipulate EPROM load files</p> <h2>SYNOPSIS</h2>
<pre><code>srec_cat [ option... ] filename...
srec_cat -Help
srec_cat -VERSion</code></pre><h2>DESCRIPTION</h2>
<p>The <i>srec_cat</i> program is used to assemble the given input files into a single output file. The use of filters (see below) allows significant manipulations to be performed by this command.</p> <h3>Data Order</h3>
<p>The data from the input files is not immediately written to the output, but is stored in memory until the complete EPROM image has been assembled. Data is then written to the output file in ascending address order. The original ordering of the data (in those formats capable of random record ordering) is <i>not</i> preserved.</p> <h3>Data Comparison</h3>
<p>Because input record order is not preserved, textual comparison of input and output (such as the <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1) or <i>tkdiff</i>(1) commands) can be misleading. Not only can lines appear in different address orders, but line lengths and line termination can differ as well. Use the <i>srec_cmp</i>(1) program to compare two EPROM load files. If a text comparison is essential, run both files through the <i>srec_cat</i>(1) program to ensure both files to be compared have identical record ordering and line lengths.</p> <h3>Data Conflicts</h3>
<p>The storing of data in memory enables the detection of data conflicts, typically caused by linker sections unintentionally overlapping.</p>
<dl> 
<dt>•</dt> 
<dd>A warning will be issued for each address which is redundantly set to the same value.</dd> 
<dt>•</dt> 
<dd>A fatal error will be issued if any address is set with contradictory values. To avoid this error use an <b>-exclude -within</b> filter (see <i>srec_input</i>(1)) or, to make it a warning, use the <b>-contradictory‐bytes</b> option (see below).</dd> 
<dt>•</dt> 
<dd>A warning will be issued for input files where the data records are not in strictly ascending address order. To suppress this warning, use the <b>-disable‐sequence‐warning</b> option (see below).</dd>
</dl>
<p>These features are designed to detect problems which are difficult to debug, and detects them <i>before</i> the data is written to an EPROM and run in your embedded system.</p> <h2>INPUT FILE SPECIFICATIONS</h2>
<p>Input may be qualified in two ways: you may specify a data file or a data generator. format and you may specify filters to apply to them. An input file specification looks like this:</p>
<p><i>data‐file</i> [ <i>filter</i> ... ]
<br/>
<i>data‐generator</i> [ <i>filter</i> ... ]</p> <h3>Data Files</h3>
<p>Input from data files is specified by file name and format name. An input file specification looks like this:</p>
<p><i>filename</i> [ <i>format</i> ][ -ignore‐checksums ]</p><p>The default format is Motorola S‐Record format, but <i>many</i> others are also understood.</p><h3>Data Generators</h3>
<p>It is also possible to generate data, rather than read it from a file. You may use a generator anywhere you could use a file. An input generator specification looks like this:</p>
<p><b>-GENerate</b> <i>address‐range</i> <b>-</b><i>data‐source</i></p><p>Generators include random data and various forms of constant data.</p><h3>Common Manual Page</h3>
<p>See <i>srec_input</i>(1) for complete details of input specifiers. This description is in a separate manual page because it is common to more than one SRecord command.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<dl> 
<dt><b>@</b><i>filename</i></dt> 
<dd>The named text file is read for additional command line arguments. Arguments are separated by white space (space, tab, newline, <i>etc</i>). There is no wildcard mechanism. There is no quoting mechanism. Comments, which start with '<b>#</b>' and extend to the end of the line, are ignored. Blank lines are ignored.</dd> 
<dt><b>-Output</b> <i>filename</i> [ <i>format</i> ]</dt> 

</dl>
<p>This option may be used to specify the output file to be used. The special file name “-[rq] is understood to mean the standard output. Output defaults to the standard output if this option is not used.</p><p>The <i>format</i> may be specified as:</p>
<dl> 
<dt><b>-Absolute_Object_Module_Format</b></dt> 
<dd>An Intel Absolute Object Module Format file will be written. (See <i>srec_aomf</i>(5) for a description of this file format.)</dd> 
<dt><b>-Ascii_Hex</b></dt> 
<dd>An Ascii‐Hex file will be written. (See <i>srec_ascii_hex</i>(5) for a description of this file format.)</dd> 
<dt><b>-ASM</b> [ <i>prefix</i> ][ -<i>option</i>... ]</dt> 

</dl>
<p>A series of assembler DB statements will be written.</p><p>The optional <i>prefix</i> may be specified to change the names of the symbols generated. The defaults to &quot;eprom&quot; if not set.</p>
<p>Several options are available to modify the style of output:</p>
<dl> 
<dt><b>-Dot_STyle</b></dt> 
<dd>Use &quot;dot&quot; style pseudo‐ops instead of words. For example .byte instead of the DB default.</dd> 
<dt><b>-HEXadecimal_STyle</b></dt> 
<dd>Use hexadecimal numbers in the output, rather than the default decimal numbers.</dd> 
<dt><b>-Section_STyle</b></dt> 
<dd>By default the generated assemble of placed at the correct address using ORG pseudo‐ops. Section style output emits tables of section addresses and lengths, so the data may be related at runtime.</dd> 
<dt><b>-A430</b></dt> 
<dd>Generate output which is compliant to the a430.exe compiler as it is used, <i>e.g.</i> in IAR Embedded Workbench. This is short‐hand for -section‐style -hex‐style</dd> 
<dt><b>-CL430</b></dt> 
<dd>Generate output which is Code Composer Essentials compliant, <i>i.e.</i> the compiler of it. This is short‐hand for -section‐style -hex‐style -dot‐style</dd> 
<dt><b>-Output_Word</b></dt> 
<dd>Generate output which is in two‐byte words rather than bytes. This assumes little‐endian words; you will need to use the -Byte‐Swap filter if your target is big‐endian. No attempt is made to align the words onto even address boundaries; use and input filter such as <pre><i>input‐file</i> -fill 0xFF -within <i>input‐file</i>
-range‐pad 2
    </pre> to pad the data to whole words first.</dd>
</dl> <dl> 
<dt><b>-Atmel_Generic</b></dt> 
<dd>An Atmel Generic file will be written. (See <i>srec_atmel_generic</i>(5) for a description of this file format.)</dd> 
<dt><b>-BASic</b></dt> 
<dd>A series of BASIC DATA statements will be written.</dd> 
<dt><b>-B‐Record</b></dt> 
<dd>A Freescale MC68EZ328 Dragonball bootstrap b‐record format file will be written. (See <i>srec_brecord</i>(5) for a description of this file format.)</dd> 
<dt><b>-Binary</b></dt> 
<dd>A raw binary file will be written. If you get unexpected results <b>please</b> see the <i>srec_binary</i>(5) manual for more information.</dd> 
<dt><b>-C‐Array</b> [ <i>identifier</i> ][ -<i>option</i>... ]</dt> 

</dl>
<p>A C array definition will be written.</p><p>The optional <i>identifier</i> is the name of the variable to be defined, or bugus if not specified.</p>
<dl> 
<dt><b>-INClude</b></dt> 
<dd>This option asks for an include file to be generated as well.</dd> 
<dt><b>-No‐CONST</b></dt> 
<dd>This options asks for the variables to not use the const keyword (they are declared constant by default, so that they are placed into the read‐only segment in embedded systems).</dd> 
<dt><b>-C_COMpressed</b></dt> 
<dd>These options ask for an compressed c‐array whose memory gaps will not be filled.</dd> 
<dt><b>-Output_Word</b></dt> 
<dd>This option asks for an output which is in words not in bytes. This is little endian, so you may need to</dd> 
<dt><b>-PREfix</b> <i>string</i></dt> 
<dd>This option allows a string to be prepended to the array definition. This is commonly used for non‐standard options common to cross compilers.</dd> 
<dt><b>-POSTfix</b> <i>string</i></dt> 
<dd>This option allows a string to be appended to the array definition. This is commonly used for non‐standard options common to cross compilers.</dd>
</dl> <dl> 
<dt><b>-COE</b></dt> 
<dd>This option says to use the Xilinx Coefficient File Format (.coe) for output. (See <i>srec_coe</i>(5) for a description of this file format.)</dd> 
<dt><b>-COsmac</b></dt> 
<dd>An RCA Cosmac Elf format file will be written. (See <i>srec_cosmac</i>(5) for a description of this file format.)</dd> 
<dt><b>-Dec_Binary</b></dt> 
<dd>A DEC Binary (XXDP) format file will be written. (See <i>srec_dec_binary</i>(5) for a description of this file format.)</dd> 
<dt><b>-Elektor_Monitor52</b></dt> 
<dd>This option says to use the EMON52 format file when writing the file. (See <i>srec_emon52</i>(5) for a description of this file format.)</dd> 
<dt><b>-FAIrchild</b></dt> 
<dd>This option says to use the Fairchild Fairbug format file when writing the file. (See <i>srec_fairchild</i>(5) for a description of this file format.)</dd> 
<dt><b>-Fast_Load</b></dt> 
<dd>This option says to use the LSI Logic Fast Load format file when writing the file. (See <i>srec_fastload</i>(5) for a description of this file format.)</dd> 
<dt><b>-Formatted_Binary</b></dt> 
<dd>A Formatted Binary format file will be written. (See <i>srec_formatted_binary</i>(5) for a description of this file format.)</dd> 
<dt><b>-FORTH</b> [ -<i>option</i> ]</dt> 

</dl>
<p>A FORTH input file will be written. Each line of output includes a byte value, an address, and a command.</p><dl> 
<dt><b>-RAM</b></dt> 
<dd>The store command is C! This is the default.</dd> 
<dt><b>-EEPROM</b></dt> 
<dd>The store command is EEC!</dd>
</dl> <dl> 
<dt><b>-Four_Packed_Code</b></dt> 
<dd>This option says to use the PFC format file when writing the file. (See <i>srec_fpd</i>(5) for a description of this file format.)</dd> 
<dt><b>-HEX_Dump</b></dt> 
<dd>A human readable hexadecimal dump (including ASCII) will be printed.</dd> 
<dt><b>-IDT</b></dt> 
<dd>An IDT System Integration Manager (IDT/sim) binary file will be written. (See <i>srec_idt</i>(5) for a description of this file format.)</dd> 
<dt><b>-Intel</b></dt> 
<dd>An Intel hex format file will be written. (See <i>srec_intel</i>(5) for a description of this file format.) The default is to emit “i32hex” 32‐bit linear addressing; if you want “i16hex” 20‐bit extended segment addressing use the <b>-address‐length=3</b> option, if you want “i8hex” 16‐bit addressing use the <b>-address‐length=2</b> option.</dd> 
<dt><b>-Intel_HeX_16</b></dt> 
<dd>An Intel‐16 hex format (INHX16) file will be written. (See <i>srec_intel16</i>(5) for a description of this file format.)</dd> 
<dt><b>-Lattice_Memory_Initialization_Format [ </b><i>width</i><b> ]</b></dt> 
<dd>The Memory Initialization Format (.mem) by Lattice Semiconductor is understood for writing only. (A.k.a. <b>-MEM</b>) (See <i>srec_mem</i>(5) for a description of this file format.)</dd> 
<dt><b>-LOGisim</b></dt> 
<dd>LOginsim logic simulator uses the format See <b>-srec_logisim</b>(5) form more information.</dd> 
<dt><b>-Memory_Initialization_File</b> [ <i>width</i> ]</dt> 
<dd>Memory Initialization File (MIF) by Altera format will be written. The <i>width</i> defaults to 8 bits. (See <i>srec_mif</i>(5) for a description of this file format.)</dd> 
<dt><b>-Mips_Flash_Big_Endian</b></dt> 
 
<dt><b>-Mips_Flash_Little_Endian</b></dt> 
<dd>MIPS Flash file format will be written. (See <i>srec_mips_flash</i>(5) for a description of this file format.)</dd> 
<dt><b>-MOS_Technologies</b></dt> 
<dd>An Mos Technologies format file will be written. (See <i>srec_mos_tech</i>(5) for a description of this file format.)</dd> 
<dt><b>-Motorola</b> [ <i>width</i> ]</dt> 

</dl>
<p>A Motorola S‐Record file will be written. (See <i>srec_motorola</i>(5) for a description of this file format.) This is the default output format. By default, the smallest possible address length is emitted, this will be S19 for data in the first 64KB; if you wish to force S28 use the <b>-address‐length=3</b> option; if you wish to force S37 use the <b>-address‐length=4</b> option</p><p>The optional <i>width</i> argument describes the number of bytes which form each address multiple. For normal uses the default of one (1) byte is appropriate. Some systems with 16‐bit or 32‐bit targets mutilate the addresses in the file; this option will imitate that behavior. Unlike most other parameters, this one cannot be guessed.</p> <dl> 
<dt><b>-MsBin</b></dt> 
<dd>This option says to use the Windows CE Binary Image Data Format to write the file. See <i>srec_msbin</i>(5) for a description of this file format.</dd> 
<dt><b>-Needham_Hexadecimal</b></dt> 
<dd>This option says to use the Needham Electronics ASCII file format to write the file. See <i>srec_needham</i>(5) for a description of this file format.</dd> 
<dt><b>-Ohio_Scientific</b></dt> 
<dd>This option says to use the Ohio Scientific hexadecimal format. See <i>srec_os65v</i>(5) for a description of this format.</dd> 
<dt><b>-PPB</b></dt> 
<dd>This option says to use the Stag Prom Programmer binary format. See <i>srec_ppb</i>(5) for a description of this format.</dd> 
<dt><b>-PPX</b></dt> 
<dd>This option says to use the Stag Prom Programmer hexadecimal format. See <i>srec_ppx</i>(5) for a description of this format.</dd> 
<dt><b>-SIGnetics</b></dt> 
<dd>This option says to use the Signetics hex format. See <i>srec_signetics</i>(5) for a description of this format.</dd> 
<dt><b>-SPAsm</b></dt> 
<dd>This option says to use the SPASM assembler output format (commonly used by PIC programmers). See <i>srec_spasm</i>(5) for a description of this format.</dd> 
<dt><b>-SPAsm_Little_Endian</b></dt> 
<dd>This option says to use the SPASM assembler output format (commonly used by PIC programmers). But with the data the other way around.</dd> 
<dt><b>-STewie</b></dt> 
<dd>A Stewie binary format file will be written. (See <i>srec_stewie</i>(5) for a description of this file format.)</dd> 
<dt><b>-Tektronix</b></dt> 
<dd>A Tektronix hex format file will be written. (See <i>srec_tektronix</i>(5) for a description of this file format.)</dd> 
<dt><b>-Tektronix_Extended</b></dt> 
<dd>A Tektronix extended hex format file will be written. (See <i>srec_tektronix_extended</i>(5) for a description of this file format.)</dd> 
<dt><b>-Texas_Instruments_Tagged</b></dt> 
<dd>A TI‐Tagged format file will be written. (See <i>srec_ti_tagged</i>(5) for a description of this file format.)</dd> 
<dt><b>-Texas_Instruments_Tagged_16</b></dt> 
<dd>A Texas Instruments SDSMAC 320 format file will be written. (See <i>srec_ti_tagged_16</i>(5) for a description of this file format.)</dd> 
<dt><b>-Texas_Instruments_TeXT</b></dt> 
<dd>This option says to use the Texas Instruments TXT (MSP430) format to write the file. See <i>srec_ti_txt</i>(5) for a description of this file format.</dd> 
<dt><b>-TRS80</b></dt> 
<dd>This option says to use the Radio Shack TRS‐80 object file format to write the file. See <i>srec_trs80</i>(5) for a description of this file format.</dd> 
<dt><b>-VHdl</b> [ <i>bytes‐per‐word</i> [ <i>name</i> ]]</dt> 
<dd>A VHDL format file will be written. The <i>bytes‐per‐word</i> defaults to one, the <i>name</i> defaults to eprom. The <i>etc/x_defs_pack.vhd</i> file in the source distribution contains an example ROM definitions pack for the type‐independent output. You may need to use the -byte‐swap filter to get the byte order you want.</dd> 
<dt><b>-VMem</b> [ <i>memory‐width</i> ]</dt> 
<dd>A Verilog VMEM format file will be written. The <i>memory‐width</i> may be 8, 16, 32, 64 or 128 bits; defaults to 32 if unspecified. (See <i>srec_vmem</i>(5) for a description of this file format.) You may need to use the -byte‐swap filter to get the byte order you want.</dd> 
<dt><b>-WILson</b></dt> 
<dd>A wilson format file will be written. (See <i>srec_wilson</i>(5) for a description of this file format.)</dd>
</dl> <dl> 
<dt><b>-Address_Length</b> <i>number</i></dt> 
<dd>This option many be used to specify the minimum number of bytes to be used in the output to represent an address (padding with leading zeros if necessary). This helps when talking to imbecilic EPROM programmer devices which do not fully implement the format specification.</dd> 
<dt><b>-CRLF</b></dt> 
<dd>This option is short‐hand for the <b>-line‐termination=crlf</b> option. For use with hare‐brained EPROM programmer devices which assume all the world uses Evil Bill's operating system's line termination.</dd> 
<dt><b>-Data_Only</b></dt> 
<dd>This option implies the <b>-disable=header</b>, <b>-disable=data‐count</b>, <b>-disable=exec‐start‐address</b> and <b>-disable=footer</b> options.</dd> 
<dt><b>-DISable<b> </b><i>feature‐name</i><b></b></b></dt> 
<dd>This option is used to disable the output of a named feature. See the <b>-enable</b> option for a description of the available features.</dd> 
<dt><b>-ENable<b> </b><i>feature‐name</i><b></b></b></dt> 

</dl>
<p>This option is used to enable the output of a named feature.</p><dl> 
<dt>Header</dt> 
<dd>This feature controls the presence of header records, records which appear before the data itself. Headers often, but not always, include descriptive text.</dd> 
<dt>Execution_Start_Address</dt> 
<dd>This feature controls the presence of execution start address records, which is where the monitor will jump to and start executing code once the hex file has finished loading.</dd> 
<dt>Data_Count</dt> 
<dd>This feature controls the presence of data record count records, which appear after the data, and state how many data records preceded them. Usually a data integrity mechanism.</dd> 
<dt>Footer</dt> 
<dd>This feature controls the presence of a file termination record, one that <i>does not</i> double as an execution start address record.</dd> 
<dt>Optional_Address</dt> 
<dd>In formats that have the address and the data separated or partially separated (as opposed to having a complete address in every record) it is possible to disable emitting the first address where that address would be zero, as these format often default the address to zero if no address is seen before the first data record. This is disabled by default, the zero address is always emitted.</dd>
</dl>
<p>Not all formats have all of the above features. Not all formats are able to optionally omit any or all the above features. Feature names may be abbreviated like command line option names.</p> <dl> 
<dt><b>-Execution_Start_Address</b> <i>number</i></dt> 

</dl>
<p>This option may be used to set the execution start address, in those formats which support it. The execution start address is where the monitor will jump to and start executing code once the hex file has finished loading, think of it as a “goto” address. Usually ignored by EPROM programmer devices. This option implies the <b>-enable=exec‐start‐addr</b> option.</p><p>Please note: the execution start address is a different concept than the first address in memory of your data. If you want to change where your data starts in memory, use the <b>-offset</b> filter.</p> <dl> 
<dt><b>-HEAder</b> <i>string</i></dt> 

</dl>
<p>This option may be used to set the header comment, in those formats which support it. This option implies the <b>-enable=header</b> option.</p><p>If you need to inject binary data into the header, use the URL encoding that uses % followed by two hexadecimal characters. For example a backspace would be encoded as “%08”.</p> <dl> 
<dt><b>-IGnore_Checksums</b></dt> 
<dd>The <b>-IGnore‐Checksums</b> option may be used to disable checksum validation of input files, for those formats which have checksums at all. Note that the checksum values are still read in and parsed (so it is still an error if they are missing) but their values are not checked. Used after an input file name, the option affects that file alone; used anywhere else on the command line, it applies to all following files.</dd> 
<dt><b>-Line_Termination </b><i>style‐name</i><b></b></dt> 

</dl>
<p>This option may be used to specify line termination style for text output. The default is to use the host operating system's default line termination style (but Cygwin behaves as if it's Unix). Use this option with caution, because it will also introduce extra (i.e. wrong) CR bytes into binary formats.</p><dl> 
<dt>Carriage_Return_Line_Feed</dt> 
<dd>Use the CRLF line termination style, typical of DOS and M$ Windows.</dd> 
<dt>NewLine</dt> 
<dd>Use the NL line termination style, typical of Unix and Linux.</dd> 
<dt>Carriage_Return</dt> 
<dd>Use the CR line termination style, typical of Apple Macintosh.</dd>
</dl>
<p>All other line termination style names will produce a fatal error. Style names may be abbreviated like command line option names.</p> <dl> 
<dt><b>-Line_Length</b> <i>number</i></dt> 
<dd>This option may be used to limit the length of the output lines to at most <i>number</i> characters. (Not meaningful for binary file format.) Defaults to something less than 80 characters, depending on the format. If you need to control the maximum number of bytes in each output record, use the <b>--Ouput_Block_Size</b> option.</dd> 
<dt><b>-Output_Block_Size</b> <i>number</i></dt> 
<dd>This option may be used to specify the exact number of data bytes to appear in each output record. There are format‐specific limitations on this value, you will get an error if the value isn't valid. If you need to control the maximum number of characters on a line of text output, use the <b>--Line_Length</b> option.</dd> 
<dt><b>-Output_Block_Packing</b></dt> 
<dd>From time to time, with large files, you may notice that your data records are spit unexpectedly on output. This usually happens where record lengths are not a power of 2. If this bothers you (or your comparison tools) this option may be used to repack the output so that SRecord's internal block boundaries are not visible in the output.</dd> 
<dt><b>-Output_Block_Alignment</b></dt> 
<dd>This option is similar to the <b>-Output_Block_Packing</b> option, except that short records are used after holes to cause subsequent records to be placed on a block size boundary.</dd> 
<dt><b>-Enable_Sequence_Warnings</b></dt> 

</dl>
<p>This option may be used to enable warnings about input files where the data records are not in strictly ascending address order. Only one warning is issued per input file. This is the default.</p><p><b>Note:</b> the output of <i>srec_cat</i>(1) is always in this order.</p>
<p><b>Note:</b> This option must be used <i>before</i> the input file. This is because if there are several files on the command line, each may need different settings. The setting remains in force until the next <b>-Disable_Sequence_Warnings</b> option.</p> <dl> 
<dt><b>-Disable_Sequence_Warnings</b></dt> 

</dl>
<p>This option may be used to disable warnings about input files where the data records are not in strictly ascending address order.</p><p><b>Note:</b> This option must be used <i>before</i> the offending input file. This is because if there are several files on the command line, each may need different settings. The setting remains in force until the next <b>-Ensable_Sequence_Warnings</b> option.</p> <p>All other options will produce a diagnostic error.</p>
<p>All options may be abbreviated; the abbreviation is documented as the upper case letters, all lower case letters and underscores (_) are optional. You must use consecutive sequences of optional letters.</p>
<p>All options are case insensitive, you may type them in upper case or lower case or a combination of both, case is not important.</p>
<p>For example: the arguments “-help”, “-HEL” and “-h” are all interpreted to mean the <b>-Help</b> option. The argument “-hlp” will not be understood, because consecutive optional characters were not supplied.</p>
<p>Options and other command line arguments may be mixed arbitrarily on the command line. <br/>
</p>
<p>The GNU long option names are understood. Since all option names for <i>srec_cat</i> are long, this means ignoring the extra leading “-”. The “<b>--</b><i>option</i><b>=</b><i>value</i>” convention is also understood. <br/>
</p> <h2>EXIT STATUS</h2>
<p>The <i>srec_cat</i> command will exit with a status of 1 on any error. The <i>srec_cat</i> command will only exit with a status of 0 if there are no errors.</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
