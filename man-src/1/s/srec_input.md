---
title: "srec_input(1)"
name: "srec_input"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srec_input/"
description: "srec_input – input file specifications"
---

<p>srec_input – input file specifications</p> <h2>SYNOPSIS</h2>
<pre><code>srec_* filename [ format ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the input file specifications for the <i>srec_cat</i>(1), <i>srec_cmp</i>(1) and <i>srec_info</i>(1) commands.</p>
<p>Input files may be qualified in a number of ways: you may specify their format and you may specify filters to apply to them. An input file specification looks like this:</p>
<p><i>filename</i> [ <i>format</i> ][ -ignore‐checksums ][ <i>filter</i> ... ]</p>
<p>The <i>filename</i> may be specified as a file name, or the special name “-” which is understood to mean the standard input.</p> <h3>Grouping with Parentheses</h3>
<p>There are some cases where operator precedence of the filters can be ambiguous. Input specifications may also be enclosed by <b>(</b> parentheses <b>)</b> to make grouping explicit. Remember that the parentheses must be separate words, <i>i.e.</i> surrounded by spaces, and they will need to be quoted to get them past the shell's interpretation of parentheses.</p> <h3>Those Option Names Sure Are Long</h3>
<p>All options may be abbreviated; the abbreviation is documented as the upper case letters, all lower case letters and underscores (_) are optional. You must use consecutive sequences of optional letters.</p>
<p>All options are case insensitive, you may type them in upper case or lower case or a combination of both, case is not important.</p>
<p>For example: the arguments “-help”, “-HEL” and “-h” are all interpreted to mean the <b>-Help</b> option. The argument “-hlp” will not be understood, because consecutive optional characters were not supplied.</p>
<p>Options and other command line arguments may be mixed arbitrarily on the command line. <br/>
</p>
<p>The GNU long option names are understood. Since all option names for <i>srec_input</i> are long, this means ignoring the extra leading “-”. The “<b>--</b><i>option</i><b>=</b><i>value</i>” convention is also understood.</p> <h3>File Formats</h3>
<p>The <i>format</i> is specified by the argument <i>after</i> the file name. The format defaults to Motorola S‐Record if not specified. The format specifiers are:</p>
<dl> 
<dt><b>-Absolute_Object_Module_Format</b></dt> 
<dd>This option says to use the Intel Absolute Object Module Format (AOMF) to read the file. (See <i>srec_aomf</i>(5) for a description of this file format.)</dd> 
<dt><b>-Ascii_Hex</b></dt> 
<dd>This option says to use the Ascii‐Hex format to read the file. See <i>srec_ascii_hex</i>(5) for a description of this file format.</dd> 
<dt><b>-Atmel_Generic</b></dt> 
<dd>This option says to use the Atmel Generic format to read the file. See <i>srec_atmel_genetic</i>(5) for a description of this file format.</dd> 
<dt><b>-Binary</b></dt> 
<dd>This option says the file is a raw binary file, and should be read literally. (This option may also be written -Raw.) See <i>srec_binary</i>(5) for more information.</dd> 
<dt><b>-B‐Record</b></dt> 
<dd>This option says to use the Freescale MC68EZ328 Dragonball bootstrap b‐record format to read the file. See <i>srec_brecord</i>(5) for a description of this file format.</dd> 
<dt><b>-COsmac</b></dt> 
<dd>This option says to use the RCA Cosmac Elf format to read the file. See <i>srec_cosmac</i>(5) for a description of this file format.</dd> 
<dt><b>-Dec_Binary</b></dt> 
<dd>This option says to use the DEC Binary (XXDP) format to read the file. See <i>srec_dec_binary</i>(5) for a description of this file format.</dd> 
<dt><b>-Elektor_Monitor52</b></dt> 
<dd>This option says to use the EMON52 format to read the file. See <i>srec_emon52</i>(5) for a description of this file format.</dd> 
<dt><b>-FAIrchild</b></dt> 
<dd>This option says to use the Fairchild Fairbug format to read the file. See <i>srec_fairchild</i>(5) for a description of this file format.</dd> 
<dt><b>-Fast_Load</b></dt> 
<dd>This option says to use the LSI Logic Fast Load format to read the file. See <i>srec_fastload</i>(5) for a description of this file format.</dd> 
<dt><b>-Formatted_Binary</b></dt> 
<dd>This option says to use the Formatted Binary format to read the file. See <i>srec_formatted_binary</i>(5) for a description of this file format.</dd> 
<dt><b>-Four_Packed_Code</b></dt> 
<dd>This option says to use the FPC format to read the file. See <i>srec_fpc</i>(5) for a description of this file format.</dd> 
<dt><b>-Guess</b></dt> 
<dd>This option may be used to ask the command to guess the input format. This is slower than specifying an explicit format, as it may open and scan and close the file a number of times.</dd> 
<dt><b>-HEX_Dump</b></dt> 
<dd>This option says to try to read a hexadecimal dump file, more or less in the style output by the same option. This is not an exact reverse mapping, because if there are ASCII equivalents on the right hand side, these may be confused for data bytes. Also, it doesn't understand white space representing holes in the data in the line.</dd> 
<dt><b>-IDT</b></dt> 
<dd>This option says to the the IDT/sim binary format to read the file. See <i>srec_idt</i>(5) for a description of this file format.</dd> 
<dt><b>-Intel</b></dt> 
<dd>This option says to use the Intel hex format to read the file. See <i>srec_intel</i>(5) for a description of this file format.</dd> 
<dt><b>-INtel_HeX_16</b></dt> 
<dd>This option says to use the Intel hex 16 (INHX16) format to read the file. See <i>srec_intel16</i>(5) for a description of this file format.</dd> 
<dt><b>-LOGIsim</b></dt> 
<dd>This format is read and written by the open source Logisim program. See <i>srec_logisim</i>(5) for more informatuion.</dd> 
<dt><b>-Memory_Initialization_File</b></dt> 
<dd>This option says to use the Memory Initialization File (MIF) format by Altera to read the file. See <i>srec_mif</i> (5) for a description of this file format.</dd> 
<dt><b>-Mips_Flash_Big_Endian</b></dt> 
 
<dt><b>-Mips_Flash_Little_Endian</b></dt> 
<dd>These options say to use the MIPS Flash file format to read the file. See <i>srec_mips_flash</i> (5) for a description of this file format.</dd> 
<dt><b>-MOS_Technologies</b></dt> 
<dd>This option says to use the Mos Technologies format to read the file. See <i>srec_mos_tech</i>(5) for a description of this file format.</dd> 
<dt><b>-Motorola</b> [ <i>width</i> ]</dt> 

</dl>
<p>This option says to use the Motorola S‐Record format to read the file. (May be written <b>-S‐Record</b> as well.) See <i>srec_motorola</i>(5) for a description of this file format.</p><p>The optional <i>width</i> argument describes the number of bytes which form each address multiple. For normal uses the default of one (1) byte is appropriate. Some systems with 16‐bit or 32‐bit targets mutilate the addresses in the file; this option will correct for that. Unlike most other parameters, this one cannot be guessed.</p> <dl> 
<dt><b>-MsBin</b></dt> 
<dd>This option says to use the Windows CE Binary Image Data Format to read the file. See <i>srec_msbin</i>(5) for a description of this file format.</dd> 
<dt><b>-Needham_Hexadecimal</b></dt> 
<dd>This option says to use the Needham Electronics ASCII file format to read the file. See <i>srec_needham</i>(5) for a description of this file format.</dd> 
<dt><b>-Ohio_Scientific</b></dt> 
<dd>This option says to use the Ohio Scientific format. See <i>srec_os65v</i>(5) for a description of this file format.</dd> 
<dt><b>-PPB</b></dt> 
<dd>This option says to use the Stag Prom Programmer binary format. See <i>srec_ppb</i>(5) for a description of this file format.</dd> 
<dt><b>-PPX</b></dt> 
<dd>This option says to use the Stag Prom Programmer hexadecimal format. See <i>srec_ppx</i>(5) for a description of this file format.</dd> 
<dt><b>-SIGnetics</b></dt> 
<dd>This option says to use the Signetics format. See <i>srec_spasm</i>(5) for a description of this file format.</dd> 
<dt><b>-SPAsm</b></dt> 
<dd>This is a synonym for the <b>-SPAsm_Big_Endian</b> option.</dd> 
<dt><b>-SPAsm_Big_Endian</b></dt> 
<dd>This option says to use the SPASM assembler output format (commonly used by PIC programmers). See <i>srec_spasm</i>(5) for a description of this file format.</dd> 
<dt><b>-SPAsm_Little_Endian</b></dt> 
<dd>This option says to use the SPASM assembler output format, but with the data the other way around.</dd> 
<dt><b>-STewie</b></dt> 
<dd>This option says to use the Stewie binary format to read the file. See <i>srec_stewie</i>(5) for a description of this file format.</dd> 
<dt><b>-Tektronix</b></dt> 
<dd>This option says to use the Tektronix hex format to read the file. See <i>srec_tektronix</i>(5) for a description of this file format.</dd> 
<dt><b>-Tektronix_Extended</b></dt> 
<dd>This option says to use the Tektronix extended hex format to read the file. See <i>srec_tektronix_extended</i>(5) for a description of this file format.</dd> 
<dt><b>-Texas_Instruments_Tagged</b></dt> 
<dd>This option says to use the Texas Instruments Tagged format to read the file. See <i>srec_ti_tagged</i>(5) for a description of this file format.</dd> 
<dt><b>-Texas_Instruments_Tagged_16</b></dt> 
<dd>This option says to use the Texas Instruments SDSMAC 320 format to read the file. See <i>srec_ti_tagged_16</i>(5) for a description of this file format.</dd> 
<dt><b>-Texas_Instruments_TeXT</b></dt> 
<dd>This option says to use the Texas Instruments TXT (MSP430) format to read the file. See <i>srec_ti_txt</i>(5) for a description of this file format.</dd> 
<dt><b>-TRS80</b></dt> 
<dd>This option says to use the Radio Shack TRS‐80 object file format to read the file. See <i>srec_trs80</i>(5) for a description of this file format.</dd> 
<dt><b>-VMem</b></dt> 
<dd>This option says to use the Verilog VMEM format to read the file. See <i>srec_vmem</i>(5) for a description of this file format.</dd> 
<dt><b>-WILson</b></dt> 
<dd>This option says to use the wilson format to read the file. See <i>srec_wilson</i>(5) for a description of this file format.</dd>
</dl> <h3>Ignore Checksums</h3>
<p>The <b>-IGnore‐Checksums</b> option may be used to disable checksum validation of input files, for those formats which have checksums at all. Note that the checksum values are still read in and parsed (so it is still an error if they are missing) but their values are not checked. Used after an input file name, the option affects that file alone; used anywhere else on the command line, it applies to all following files.</p>
<dl> 
<dt><b>-redundant‐bytes=</b><i>value</i></dt> 

</dl>
<p>Use this option to permit a file to contain redundant values for some memory locations. The default is for this condition to be a warning.</p><dl> 
<dt>ignore</dt> 
<dd>No warning or error is issued whena redundant settings are detected.</dd> 
<dt>warning</dt> 
<dd>A warning is issued when a redundant settings are observed, the warning includes the problematic address.</dd> 
<dt>error</dt> 
<dd>A fatal error is issued when a redundant settings are observed, the fatal error message includes the problematic address and byte value.</dd>
</dl> <dl> 
<dt><b>-contradictory‐bytes=</b><i>value</i></dt> 

</dl>
<p>Use this option to permit a file to contain contradictory values for some memory locations. The last value in the input(s) will be used. The default is for this condition to be a fatal error.</p><dl> 
<dt>ignore</dt> 
<dd>No warning or error is issued when contradictory setting is detected.</dd> 
<dt>warning</dt> 
<dd>A warning is issued when a vontradictory settings are observed, the warning includes the problematic address, and values.</dd> 
<dt>error</dt> 
<dd>A fatal error is issued when contradictory settings are observed, the fatal error message includes the problematic address and byte values.</dd>
</dl> <h3>Generators</h3>
<p>It is also possible to generate data, rather than read it from a file. You may use a generator anywhere you could use a file. An input generator specification looks like this:</p>
<p> <br/> <b>-GENerate</b> <i>address‐range</i> <b>-</b><i>data‐source</i> <br/>
</p>
<p>The <b>-</b><i>data‐source</i> may be one of the following:</p>
<dl> 
<dt><b>-CONSTant</b> <i>byte‐value</i></dt> 

</dl>
<p>This generator manufactures data with the given byte value of the the given address range. It is an error if the byte‐value is not in the range 0..255.</p><p>For example, to fill memory addresses 100..199 with newlines (0x0A), you could use a command like</p>

<pre>srec_cat -generate 100 200 -constant 10 -o newlines.srec
</pre>
<p>This can, of course, be combined with data from files.</p> <dl> 
<dt><b>-REPeat_Data</b> <i>byte‐value</i>...</dt> 

</dl>
<p>This generator manufactures data with the given byte values repeating over the the given address range. It is an error if any of the the byte‐values are not in the range 0..255.</p><p>For example, to create a data region with 0xDE in the even bytes and 0xAD in the odd bytes, use a generator like this:</p>

<pre>srec_cat -generate 0x1000 0x2000 -repeat‐data 0xDE 0xAD
</pre>
<p>The repeat boundaries are aligned with the base of the address range, modulo the number of bytes.</p> <dl> 
<dt><b>-REPeat_String</b> <i>text</i></dt> 

</dl>
<p>This generator is almost identical to -repeat‐data except that the data to be repeated is the text of the given string.</p><p>For example, to fill the holes in an EPROM image <i>eprom.srec</i> with the text “Copyright (C) 1812 Tchaikovsky”, combine a generator and an -exclude filter, such as the command</p>
<p>If you need to inject binary data into the string (e.g. a terminating NUL character), use the URL encoding that uses % followed by two hexadeimal characters. For example a backspace would be encoded as “%08”.</p>

<pre>srec_cat eprom.srec \
    -generate 0 0x100000 \
        -repeat‐string 'Copyright (C) 1812 Tchaikovsky. ' \
        -exclude -within eprom.srec \
    -o eprom.filled.srec
</pre>
<p>The thing to note is that we have two data sources: the <i>eprom.srec</i> file, and generated data over an address range which covers first megabyte of memory but excluding areas covered by the <i>eprom.srec</i> data.</p> <dl> 
<dt><b>-CONSTant_Little_Endian</b> <i>value</i> <i>width</i></dt> 

</dl>
<p>This generator manufactures data with the given numeric value, of a given byte width, in little‐endian byte order. It is an error if the given value does not fit into the given byte width. It will repeat over and over within the address range range.</p><p>For example, to insert a subversion commit number into 4 bytes at 0x0008..0x000B you would use a command like</p>

<pre>srec_cat -generate 8 12 -constant‐l‐e $VERSION 4 \
    -o version.srec
</pre>
<p>This generator is a convenience wrapper around the <b>-REPeat_Data</b> generator. It can, of course, be combined with data from files.</p> <dl> 
<dt><b>-CONSTant_Big_Endian</b> <i>value</i> <i>width</i></dt> 

</dl>
<p>As above, but using big‐endian byte ordering.</p>
<p>Anything else will result in an error.</p> <h3>Input Filters</h3>
<p>You may specify zero or more <i>filters</i> to be applied. Filters are applied in the order the user specifies.</p>
<dl> 
<dt><b>-Adler_16_Big_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert an “Adler” 16‐bit checksum of the data into the data. Two bytes, big‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Adler checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Adler checksum filters. You will receive a warning if the data presented for Adler checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Adler‐32</p> <dl> 
<dt><b>-Adler_16_Little_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert an Adler 16‐bit checksum of the data into the data. Two bytes, in little‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Adler checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Adler filters. You will receive a warning if the data presented for Adler checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Adler‐32</p> <dl> 
<dt><b>-Adler_32_Big_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert a Adler 32‐bit checksum of the data into the data. Four bytes, big‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Adler checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Adler checksum filters. You will receive a warning if the data presented for Adler checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Adler‐32</p> <dl> 
<dt><b>-Adler_32_Little_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert a Adler 32‐bit checksum of the data into the data. Four bytes, in little‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Adler checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Adler checksum filters. You will receive a warning if the data presented for Adler checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Adler‐32</p> <dl> 
<dt><b>-AND</b> <i>value</i></dt> 
<dd>This filter may be used to bit‐wise AND a <i>value</i> to every data byte. This is useful if you need to clear bits. Only existing data is altered, no holes are filled.</dd> 
<dt><b>-Bit_Reverse</b> [ <i>width</i> ]</dt> 
<dd>This filter may be used to reverse the order of the bits in each data byte. By specifying a width (in bytes) it is possible to reverse the order multi‐byte values; this is implemented using the byte‐swap filter.</dd> 
<dt><b>-Byte_Swap</b> [ <i>width</i> ]</dt> 
<dd>This filter may be used to swap pairs of odd and even bytes. By specifying a width (in bytes) it is possible to reverse the order of 4 and 8 bytes, the default is 2 bytes. (Widths in excess of 8 are assumed to be number of bits.) It is not possible to swap non‐power‐of‐two addresses. To change the alignment, use the offset filter before and after.</dd> 
<dt><b>-Checksum_BitNot_Big_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the one's complement checksum of the data into the data, most significant byte first. The data is literally summed; if there are duplicate bytes, this will produce an incorrect result, if there are holes, it will be as if they were filled with zeros. If the data already contains bytes at the checksum location, you need to use an exclude filter, or this will generate errors. You need to apply and crop or fill filters before this filter. The value will be written with the most significant byte first. The number of bytes of resulting checksum defaults to 4. The width (the width in bytes of the values being summed) defaults to 1.</dd> 
<dt><b>-Checksum_BitNot_Little_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the one's complement (bitnot) checksum of the data into the data, least significant byte first. Otherwise similar to the above.</dd> 
<dt><b>-Checksum_Negative_Big_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the two's complement (negative) checksum of the data into the data. Otherwise similar to the above.</dd> 
<dt><b>-Checksum_Negative_Little_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the two's complement (negative) checksum of the data into the data. Otherwise similar to the above.</dd> 
<dt><b>-Checksum_Positive_Big_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the simple checksum of the data into the data. Otherwise similar to the above.</dd> 
<dt><b>-Checksum_Positive_Little_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the simple checksum of the data into the data. Otherwise similar to the above.</dd> 
<dt><b>-CRC16_Big_Endian</b> <i>address</i> [ <i>modifier</i>... ]</dt> 

</dl>
<p>This filter may be used to insert an industry standard 16‐bit CRC checksum of the data into the data. Two bytes, big‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p>The following additional modifiers are understood:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Set the polynomial to be used to the given number.</dd> 
<dt><b>-POLYnomial</b> <i>name</i></dt> 

</dl>
<p>This option may be used to set the CRC polynomial to be used, by name. The known names include:</p>
<table> <tr> <td>ibm</td> <td style="text-align: right;">0x8005</td> </tr> <tr> <td>ansi</td> <td style="text-align: right;">0x8005</td> </tr> <tr> <td>ccitt</td> <td style="text-align: right;">0x1021</td> </tr> <tr> <td>t10‐dif</td> <td style="text-align: right;">0x8bb7</td> </tr> <tr> <td>dnp</td> <td style="text-align: right;">0x3d65</td> </tr> <tr> <td>dect</td> <td style="text-align: right;">0x0589</td> </tr>
</table> <p>See http://en.wikipedia.org/wiki/Cyclic_redundancy_check for a table of names and values.</p> <dl> 
<dt><b>-Most_To_Least</b></dt> 
<dd>The CRC calculation is performed with the most significant bit in each byte processed first, and then proceeding towards the least significant bit. This is the default.</dd> 
<dt><b>-Least_To_Most</b></dt> 
<dd>The CRC calculation is performed with the least significant bit in each byte processed first, and then proceeding towards the most significant bit.</dd> 
<dt><b>-CCITT</b></dt> 
<dd>The CCITT calculation is performed. The initial seed is 0xFFFF. This is the default.</dd> 
<dt><b>-XMODEM</b></dt> 
<dd>The alternate XMODEM calculation is performed. The initial seed is 0x0000.</dd> 
<dt><b>-BROKEN</b></dt> 
<dd>A common‐but‐broken calculation is performed (see note 2 below). The initial seed is 0x84CF.</dd> 
<dt><b>-AUGment</b></dt> 
<dd>The CRC is augmented by sixteen zero bits at the end of the calculation. This is the default.</dd> 
<dt><b>-No‐AUGment</b></dt> 
<dd>The CRC is not augmented at the end of the calculation. This is less standard conforming, but some implementations do this.</dd>
</dl>
<p><b>Note:</b> If you have holes in your data, you will get a different CRC than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the CRC filters. You will receive a warning if the data presented for CRC has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p><b>Note 2:</b> there are a great many CRC16 implementations out there, see http://www.joegeluso.com/software/articles/ccitt.htm (now gone, reproduced at http://srecord.sourceforge.net/crc16-ccitt.html) and “A painless guide to CRC error detection algorithms” http://www.repairfaq.org/filipg/LINK/F_crc_v3.html for more information. If all else fails, SRecord is open source software: read the SRecord source code. The CRC16 source code (found in the srecord/crc16.cc file of the distribution tarball) has a great many explanatory comments.</p>
<p>Please try all twelve combinations of the above options before reporting a bug in the CRC16 calculation.</p> <dl> 
<dt><b>-CRC16_Little_Endian</b> <i>address</i> [ <i>modifier</i>... ]</dt> 
<dd>The same as the <b>-CRC16_Big_Endian</b> filter, except in little‐endian byte order.</dd> 
<dt><b>-CRC32_Big_Endian</b> <i>address</i> [ <i>modifier</i>... ]</dt> 

</dl>
<p>This filter may be used to insert an industry standard 32‐bit CRC checksum of the data into the data. Four bytes, big‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input). See also the note about holes, above.</p><p>The following additional modifiers are understood:</p>
<dl> 
<dt><b>-CCITT</b></dt> 
<dd>The CCITT calculation is performed. The initial seed is all one bits. This is the default.</dd> 
<dt><b>-XMODEM</b></dt> 
<dd>An alternate XMODEM‐style calculation is performed. The initial seed is all zero bits.</dd>
</dl> <dl> 
<dt><b>-CRC32_Little_Endian</b> <i>address</i></dt> 
<dd>The same as the <b>-CRC32_Big_Endian</b> filter, except in little‐endian byte order.</dd> 
<dt><b>-Crop</b> <i>address‐range</i></dt> 
<dd>This filter may be used to isolate a section of data, and discard the rest.</dd> 
<dt><b>-Exclude</b> <i>address‐range</i></dt> 
<dd>This filter may be used to exclude a section of data, and keep the rest. The is the logical complement of the <b>-Crop</b> filter.</dd> 
<dt><b>-Exclusive_Length_Big_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>The same as the <b>-Length_Big_Endian</b> filter, except that the result does <b>not</b> include the length itself.</dd> 
<dt><b>-Exclusive_Length_Little_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>The same as the <b>-Length_Little_Endian</b> filter, except that the result does <b>not</b> include the length itself.</dd> 
<dt><b>-Exclusive_MAXimum_Big_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>The same as the <b>-MAXimum_Big_Endian</b> filter, except that the result does <b>not</b> include the maximum itself.</dd> 
<dt><b>-Exclusive_MAXimum_Little_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>The same as the <b>-MAXimum_Little_Endian</b> filter, except that the result does <b>not</b> include the maximum itself.</dd> 
<dt><b>-Exclusive_MINimum_Big_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>The same as the <b>-MINimum_Big_Endian</b> filter, except that the result does <b>not</b> include the minimum itself.</dd> 
<dt><b>-Exclusive_MINimum_Little_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>The same as the <b>-MINimum_Little_Endian</b> filter, except that the result does <b>not</b> include the minimum itself.</dd> 
<dt><b>-eXclusive‐OR</b> <i>value</i></dt> 
<dd>This filter may be used to bit‐wise XOR a <i>value</i> to every data byte. This is useful if you need to invert bits. Only existing data is altered, no holes are filled.</dd> 
<dt><b>-Fill</b> <i>value</i> <i>address‐range</i></dt> 
<dd>This filter may be used to fill any gaps in the data with bytes equal to <i>value</i>. The fill will only occur in the address range given.</dd> 
<dt><b>-Fletcher_16_Big_Endian</b> <i>address</i> [ <i>sum1</i> <i>sum2</i> [ <i>answer</i> ]]</dt> 

</dl>
<p>This filter may be used to insert an Fletcher 16‐bit checksum of the data into the data. Two bytes, big‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Fletcher checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Fletcher checksum filters. You will receive a warning if the data presented for Fletcher checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Fletcher%27s_checksum</p>
<p>It is possible to select seed values for <i>sum1</i> and <i>sum2</i> in the algorithm, by adding seed values on the command line. They each default to 0xFF if not explicitly stated. The default values (0) means that an empty EPROM (all 0x00 or all 0xFF) will sum to zero; by changing the seeds, an empty EPROM will always fail.</p>
<p>The third optional argument is the desired sum, when the checksum itself is summed. A common value is 0x0000, placed in the last two bytes of an EPROM, so that the Fletcher 16 checksum of the EPROM is exactly 0x0000. No manipulation of the final value is performed if this value if not specified.</p> <dl> 
<dt><b>-Fletcher_16_Little_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert an Fletcher 16‐bit checksum of the data into the data. Two bytes, in little‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Fletcher checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Fletcher filters. You will receive a warning if the data presented for Fletcher checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Fletcher%27s_checksum</p> <dl> 
<dt><b>-Fletcher_32_Big_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert a Fletcher 32‐bit checksum of the data into the data. Four bytes, big‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Fletcher checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Fletcher checksum filters. You will receive a warning if the data presented for Fletcher checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Fletcher%27s_checksum</p> <dl> 
<dt><b>-Fletcher_32_Little_Endian</b> <i>address</i></dt> 

</dl>
<p>This filter may be used to insert a Fletcher 32‐bit checksum of the data into the data. Four bytes, in little‐endian order, are inserted at the address given. Holes in the input data are ignored. Bytes are processed in ascending address order (<i>not</i> in the order they appear in the input).</p><p><b>Note:</b> If you have holes in your data, you will get a different Fletcher checksum than if there were no holes. This is important because the in‐memory EPROM image will not have holes. You almost always want to use the <b>-fill</b> filter before any of the Fletcher checksum filters. You will receive a warning if the data presented for Fletcher checksum has holes.</p>
<p>You should also be aware that the lower and upper bounds of your data may not be the same as the lower and upper bounds of your EPROM. This is another reason to use the <b>-fill</b> filter, because it will establish the data across the full EPROM address range.</p>
<p>http://en.wikipedia.org/wiki/Fletcher%27s_checksum</p> <dl> 
<dt><b>-Length_Big_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>This filter may be used to insert the length of the data (high water minus low water) into the data. This includes the length itself. If the data already contains bytes at the length location, you need to use an exclude filter, or this will generate errors. The value will be written with the most significant byte first. The number of bytes defaults to 4. The width defaults to 1, and is divided into the actual length, thus you can insert the width in units of words (2) or longs (4).</dd> 
<dt><b>-Length_Little_Endian</b> <i>address</i> [ <i>nbytes</i> [ <i>width</i> ]]</dt> 
<dd>The same as the <b>-Length_Big_Endian</b> filter, except the value will be written with the least significant byte first.</dd> 
<dt><b>-MAXimum_Big_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>This filter may be used to insert the maximum address of the data (high water <br/> + 1) into the data. This includes the maximum itself. If the data already contains bytes at the given address, you need to use an exclude filter, or this will generate errors. The value will be written with the most significant byte first. The number of bytes defaults to 4.</dd> 
<dt><b>-MAXimum_Little_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>The same as the <b>-MAXimum_Big_Endian</b> filter, except the value will be written with the least significant byte first.</dd> 
<dt><b>-Message_Digest_5 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 16 byte MD5 hash into the data, at the address given.</dd> 
<dt><b>-MINimum_Big_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>This filter may be used to insert the minimum address of the data (low water) into the data. This includes the minimum itself. If the data already contains bytes at the given address, you need to use an exclude filter, or this will generate errors. The value will be written with the most significant byte first. The number of bytes defaults to 4.</dd> 
<dt><b>-MINimum_Little_Endian</b> <i>address</i> [ <i>nbytes</i> ]</dt> 
<dd>The same as the <b>-MINimum_Big_Endian</b> filter, except the value will be written with the least significant byte first.</dd> 
<dt><b>-NOT</b></dt> 
<dd>This filter may be used to bit‐wise NOT the value of every data byte. This is useful if you need to invert the data. Only existing data is altered, no holes are filled.</dd> 
<dt><b>-OFfset</b> <i>nbytes</i></dt> 

</dl>
<p>This filter may be used to offset the addresses by the given number of bytes. No data is lost, the addresses will wrap around in 32 bits, if necessary. You may use negative numbers for the offset, if you wish to move data lower in memory.</p><p>Please note: the execution start address is a different concept than the first address in memory of your data. If you want to change where your monitor will start executing, use the <b>-execution‐start‐address</b> option (<i>srec_cat</i>(1) only).</p> <dl> 
<dt><b>-OR</b> <i>value</i></dt> 
<dd>This filter may be used to bit‐wise OR a <i>value</i> to every data byte. This is useful if you need to set bits. Only existing data is altered, no holes are filled.</dd> 
<dt><b>-Random_Fill</b> <i>address‐range</i></dt> 
<dd>This filter may be used to fill any gaps in the data with random bytes. The fill will only occur in the address range given.</dd> 
<dt><b>-Ripe_Message_Digest_160 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert an RMD160 hash into the data.</dd> 
<dt><b>-Secure_Hash_Algorithm_1 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 20 byte SHA1 hash into the data, at the address given.</dd> 
<dt><b>-Secure_Hash_Algorithm_224 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 28 byte SHA224 hash into the data, at the address given. See Change Notice 1 for FIPS 180‐2 for the specification.</dd> 
<dt><b>-Secure_Hash_Algorithm_256 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 32 byte SHA256 hash into the data, at the address given. See FIPS 180‐2 for the specification.</dd> 
<dt><b>-Secure_Hash_Algorithm_384 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 48 byte SHA384 hash into the data, at the address given. See FIPS 180‐2 for the specification.</dd> 
<dt><b>-Secure_Hash_Algorithm_512 </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 64 byte SHA512 hash into the data, at the address given. See FIPS 180‐2 for the specification.</dd> 
<dt><b>-SPlit</b> <i>multiple</i> [ <i>offset</i> [ <i>width</i> ] ]</dt> 
<dd>This filter may be used to split the input into a subset of the data, and compress the address range so as to leave no gaps. This useful for wide data buses and memory striping. The <i>multiple</i> is the bytes multiple to split over, the <i>offset</i> is the byte offset into this range (defaults to 0), the <i>width</i> is the number of bytes to extract (defaults to 1) within the multiple. In order to leave no gaps, the output addresses are (<i>width</i> / <i>multiple</i>) times the input addresses.</dd> 
<dt><b>-STM32</b> <i>address</i></dt> 
<dd>This is a synonym for the <b>-STM32_Little_Endian</b> filter.</dd> 
<dt><b>-STM32_Little_Endian</b> <i>address</i></dt> 
 
<dt><b>-STM32_Big_Endian</b> <i>address</i></dt> 

</dl>
<p>These filters many be use to generate the CRC used by the hardware CRC unit on the STM32 series of ARM MPUs. The algorithm used by the STM32 hardware unit is just a CRC32 with a different polynomial and word‐fed instead of byte‐fed.</p><p>The <i>address</i> is where to place the 4‐byte STM32 CRC.</p>
<p>The CRC used is documented in “RM0041, STM32F100xx reference manual”, page 46, chapter “CRC Calculation Unit”, which can be found at <br/> http://www.st.com/internet/mcu/product/216844.jsp</p> <dl> 
<dt><b>-TIGer</b> <i>address</i></dt> 
<dd>This filter may be used to insert a 24 byte TIGER/192 hash into the data at the address given.</dd> 
<dt><b>-UnFill</b> <i>value</i> [ <i>min‐run‐length</i> ]</dt> 
<dd>This filter may be used to create gaps in the data with bytes equal to <i>value</i>. You can think of it as reversing the effects of the <b>-Fill</b> filter. The gaps will only be created if the are at least <i>min‐run‐length</i> bytes in a row (defaults to 1).</dd> 
<dt><b>-Un_SPlit</b> <i>multiple</i> [ <i>offset</i> [ <i>width</i> ] ]</dt> 
<dd>This filter may be used to reverse the effects of the split filter. The arguments are identical. Note that the address range is expanded (<i>multiple</i> / <i>width</i>) times, leaving holes between the stripes.</dd> 
<dt><b>-WHIrlpool </b><i>address</i><b></b></dt> 
<dd>This filter may be used to insert a 64 byte WHIRLPOOL hash into the data, at the address given.</dd>
</dl> <h3>Address Ranges</h3>
<p>There are eight ways to specify an address range:</p>
<dl> 
<dt><i>minimum</i> <i>maximum</i></dt> 
<dd>If you specify two number on the command line (decimal, octal and hexadecimal are understood, using the C conventions) this is an explicit address range. The minimum is inclusive, the maximum is exclusive (one more than the last address). If the maximum is given as zero then the range extends to the end of the address space.</dd> 
<dt><b>-Within</b> <i>input‐specification</i></dt> 

</dl>
<p>This says to use the specified input file as a mask. The range includes all the places the specified input has data, and holes where it has holes. The input specification need not be just a file name, it may be anything any other input specification can be.</p><p>See also the <b>-over</b> option for a discussion on operator precedence.</p> <dl> 
<dt><b>-OVER</b> <i>input‐specification</i></dt> 

</dl>
<p>This says to use the specified input file as a mask. The range extends from the minimum to the maximum address used by the input, without any holes, even if the input has holes. The input specification need not be just a file name, it may be anything any other input specification can be.</p><p>You may need to enclose <i>input‐specification</i> in parentheses to make sure it can't misinterpret which arguments go with which input specification. This is particularly important when a filter is to follow. For example</p>
<p><i>filename</i> -fill 0 -over <i>filename2</i> -swap‐bytes</p><p>groups as</p><p><i>filename</i> -fill 0 -over '(' <i>filename2</i> -swap‐bytes ')'</p><p>when what you actually wanted was</p><p>'(' <i>filename</i> -fill 0 -over <i>filename2</i> ')' -swap‐bytes</p><p>The command line expression parsing tends to be “greedy” (or right associative) rather than conservative (or left associative).</p>
<dl> 
<dt><i>address‐range</i> <b>-RAnge‐PADding</b> <i>number</i></dt> 

</dl>
<p>It is also possible to pad ranges to be whole aligned multiples of the given number. For example</p><p><i>input‐file</i> -fill 0xFF -within <i>input‐file</i> -range‐pad 512</p><p>will fill the <i>input‐file</i> so that it consists of whole 512‐byte blocks, aligned on 512 byte boundaries. Any large holes in the data will also be multiples of 512 bytes, though they may have been shrunk as blocks before and after are padded.</p><p>This operator has the same precedence as the explicit union operator.</p> <dl> 
<dt><i>address‐range</i> <b>-INTERsect</b> <i>address‐range</i></dt> 
<dd>You can intersect two address ranges to produce a smaller address range. The intersection operator has higher precedence than the implicit union operator (evaluated left to right).</dd> 
<dt><i>address‐range</i> <b>-UNIon</b> <i>address‐range</i></dt> 
<dd>You can union two address ranges to produce a larger address range. The union operator has lower precedence than the intersection operator (evaluated left to right).</dd> 
<dt><i>address‐range</i> <b>-DIFference</b> <i>address‐range</i></dt> 
<dd>You can difference two address ranges to produce a smaller address range. The result is the left hand range with all of the right hand range removed. The difference operator has the same precedence as the implicit union operator (evaluated left to right).</dd> 
<dt><i>address‐range</i> <i>address‐range</i></dt> 
<dd>In addition, all of these methods may be used, and used more than once, and the results will be combined (implicit union operator, same precedence as explicit union operator).</dd>
</dl> <h3>Calculated Values</h3>
<p>Most of the places above where a number is expected, you may supply one of the following:</p>
<dl> 
<dt><b>-</b> <i>value</i></dt> 

</dl>
<p>The value of this expression is the negative of the expression argument. Note the <b>space</b> between the minus sign and its argument: this space is mandatory.</p><p>srec_cat in.srec -offset − -minimum‐addr in.srec -o out.srec</p><p>This example shows how to move data to the base of memory.</p>
<dl> 
<dt>( <i>value</i> )</dt> 
<dd>You may use parentheses for grouping. When using parentheses, they must each be a separate command line argument, they can't be within the text of the preceding or following option, and you will need to quote them to get them past the shell, such as '(' and ')'.</dd> 
<dt><b>-MINimum‐Address</b> <i>input‐specification</i></dt> 

</dl>
<p>This inserts the minimum address of the specified input file. The input specification need not be just a file name, it may be anything any other input specification can be.</p><p>See also the <b>-over</b> option for a discussion on operator precedence.</p> <dl> 
<dt><b>-MAXimum‐Address</b> <i>input‐specification</i></dt> 

</dl>
<p>This inserts the maximum address of the specified input file, plus one. The input specification need not be just a file name, it may be anything any other input specification can be.</p><p>See also the <b>-over</b> option for a discussion on operator precedence.</p> <dl> 
<dt><b>-Length</b> <i>input‐specification</i></dt> 

</dl>
<p>This inserts the length of the address range in the specified input file, ignoring any holes. The input specification need not be just a file name, it may be anything any other input specification can be.</p><p>See also the <b>-over</b> option for a discussion on operator precedence.</p> <p>For example, the <b>-OVER</b> <i>input‐specification</i> option can be thought of as short‐hand for <b>'(' -min</b> <i>file</i> <b>-max</b> <i>file</i> <b>')'</b>, except that it is much easier to type, and also more efficient.</p>
<p>In addition, calculated values may optionally be rounded in one of three ways:</p>
<dl> 
<dt><i>value</i> <b>-Round_Down</b> <i>number</i></dt> 
<dd>The <i>value</i> is rounded down to the the largest integer smaller than or equal to a whole multiple of the <i>number</i>.</dd> 
<dt><i>value</i> <b>-Round_Nearest</b> <i>number</i></dt> 
<dd>The <i>value</i> is rounded to the the nearest whole multiple of the <i>number</i>.</dd> 
<dt><i>value</i> <b>-Round_Up</b> <i>number</i></dt> 
<dd>The <i>value</i> is rounded up to the the smallest integer larger than or equal to a whole multiple of the <i>number</i>.</dd>
</dl>
<p>When using parentheses, they must each be a separate command line argument, they can't be within the text of the preceding or following option, and you will need to quote them to get them past the shell, as '(' and ')'. <br/>
</p> <h2>COPYRIGHT</h2>
<p><i>srec_input</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_input</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_input -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_input -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
