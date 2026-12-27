---
title: "sg_write_attr(8)"
name: "sg_write_attr"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_write_attr/"
description: "sg_write_attr – send SCSI WRITE ATTRIBUTE command"
---

<p>sg_write_attr – send SCSI WRITE ATTRIBUTE command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_write_attr [--enumerate] [--element=EA] [--help] [--hex] [--in=FN] [--lvn=LVN] [--pn=PN] [--raw] [--wtc] [--verbose] [--version] DEVICE [attribute=value [attribute:value...]]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI WRITE ATTRIBUTE command to <i>DEVICE</i> among with attribute-value pairs specified in command line arguments or read from the input file. This command was introduced in SPC-3 revision 1 and thus is applicable to all SCSI devices. In practice it is used mainly for tape systems. This utility is based on the SPC-5 draft standard, revision 17 (spc5r17.pdf).</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-e</b>, <b>--enumerate</b></dt> 
<dd>enumerates all known attributes. Attributes include an identifier, length, format and a name as defined by T10, with supplementary acronym which may be used instead of identifier. Some attributes may also include predefined set of values. If <i>DEVICE</i> or <i>attribute=value</i> pairs are given then they are ignored.</dd> 
<dt><b>-E</b>, <b>--element</b>=<i>EA</i></dt> 
<dd>where <i>EA</i> is an element address which is placed in the WRITE ATTRIBUTE cdb. This field is only found in SMC-2 and SMC-3 drafts for medium changers usually associated with tape libraries. By default this field is set to zero.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>used together with the input file (<b>-i</b>, <b>--in</b>=<i>FN</i>) to indicate input contents is in hexadecimal format with no leading address (on each line), similar to one produced by <b>sg_read_attr -HHH</b> output.</dd> 
<dt><b>-i</b>, <b>--in</b>=<i>FN</i></dt> 
<dd><i>FN</i> is treated as a file name (or '-' for stdin) which contains attribute-value pairs one per line, ASCII hexadecimal or binary representing the payload of the WRITE ATTRIBUTE command. When this option is given then <i>attribute=value</i> pairs (if also given) are ignored. <br/> By default <i>FN</i> is assumed to contain a list of attribute-value pairs, one per line. Empty lines and lines starting from &quot;#&quot; are ignored. If the <i>--hex</i> is given, <i>FN</i> is assumed to contain ASCII hexadecimal arranged as bytes which a space, tab or comma delimited. All characters from (and including) &quot;#&quot; to the end of line are ignored. If the <i>--raw</i> option given then <i>FN</i> is assumed to contain binary data. When both <i>--hex</i> and <i>--raw</i> options are given, latter takes precedence.</dd> 
<dt><b>-l</b>, <b>--lvn</b>=<i>LVN</i></dt> 
<dd>where <i>LVN</i> is placed in the &quot;logical volume number&quot; field of the cdb. The default value is zero which is required to be the logical volume number if the device only has one volume.</dd> 
<dt><b>-p</b>, <b>--pn</b>=<i>PN</i></dt> 
<dd>where <i>PN</i> is placed in the &quot;partition number&quot; field of the cdb. If the <i>DEVICE</i> only has one partition then its partition number must be zero. The default value of <i>PN</i> is zero.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>used together with the input file (<b>-i</b>, <b>--in</b>=<i>FN</i>) to indicate input format is binary, similar to one produced by <b>sg_read_attr --raw</b> output.</dd> 
<dt><b>-c</b>, <b>--wtc</b></dt> 
<dd>sets the WRITE THROUGH CACHE bit in the WRITE ATTRIBUTE cdb. This instructs the device server to return successful status only when the attributes have been synchronized with the medium auxiliary memory. By default the WTC bit is not set.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h3>Attribute-value pair format</h3>
<p>An attribute-value pair comprised of the attribute identifier and attribute value, delimited by an equal sign <b>'='</b> or a colon <b>':'</b>. Attribute identifier can be specified as a number in decimal, octal (prefixed by '0') or hexadecimal (prefixed by '0x') representation, or with an acronym if the attribute provides one. Delimiter sign determines value representation: an equal sign denotes values in string or numerical format, or acronym, while a colon sign denotes a hex sequence comprised of bytes in hexadecimal form separated by a space or comma. <br/> String values can be used with attributes in ASCII or text format, while numbers and acronyms are suitable for binary attributes. Available acronyms can be listed by the <b>--enumerate</b> options. Acronyms are case-insensitive. <br/> For the fixed-length binary attributes, value length must match attribute length exactly. Maximum binary attribute value in numerical representation is restricted by the unsigned long long type size on a given platform (8 bytes typically), while hexadecimal sequence can be of arbitrary length. <br/> Values of ASCII format attributes are left aligned padded with spaces to attribute length. <br/> Empty value (a delimiter followed by nothing) is used to delete a given attribute in device server. <br/> Attribute-value pairs in command line arguments containing spaces should be quoted or escaped.</p> <h2>NOTES</h2>
<p>Only tape systems seem to implement the SCSI WRITE ATTRIBUTE command. The vast majority of its definition is in the SPC standard so other device types could use it. <br/> Total buffer length for the attribute list in the SCSI WRITE ATTRIBUTE command payload is 1 MiB (1024 KiB).</p> <h2>EXAMPLES</h2>
<p>Set a tape barcode ASCII attribute specified by acronym and a string value:</p>
<p><b># sg_write_attr /dev/sg1 BarCode=BARCODE01</b></p>
<p>Set a tape barcode ASCII attribute specified by hexadecimal identifier and a string value:</p>
<p><b># sg_write_attr /dev/sg1 0x806=BARCODE01</b></p>
<p>Set a user label text attribute with string value containing spaces in quoted command line argument:</p>
<p><b># sg_write_attr /dev/sg1 &quot;UserLabel=User label 1&quot;</b></p>
<p>Set a user label text attribute with hex sequence value:</p>
<p><b># sg_write_attr /dev/sg1 UserLabel:42,41,52,43,4F,44,45,30,32</b> <br/> or <br/> <b># sg_write_attr /dev/sg1 &quot;0x803:42 41 52 43 4F 44 45 30 32&quot;</b></p>
<p>Set a locale identifier attribute with values specified by acronyms or numbers:</p>
<p><b># sg_write_attr /dev/sg1 LocaleId=ascii</b> <br/> <b># sg_write_attr /dev/sg1 LocaleId=utf-8</b> <br/> <b># sg_write_attr /dev/sg1 LocaleId=0x80</b> <br/> <b># sg_write_attr /dev/sg1 LocaleId:81</b> <br/> <b># sg_write_attr /dev/sg1 0x805=iso-8859-9</b></p>
<p>Set multiple attributes specified in command line arguments:</p>
<p><b># sg_write_attr /dev/sg1 BarCode=BARCODE01 &quot;UserLabel=My User Label&quot; LocaleId=iso-8859-1</b></p>
<p>Set variable-length binary attribute with values in numerical or hex sequence formats:</p>
<p><b># sg_write_attr /dev/sg1 VCI=1</b> <br/> <b># sg_write_attr /dev/sg1 VCI=65535</b> <br/> <b># sg_write_attr /dev/sg1 VCI=0x012345</b> <br/> <b># sg_write_attr /dev/sg1 VCI=0x0123456789abcdef</b> <br/> <b># sg_write_attr /dev/sg1 VCI:01,23,45,67,89,ab,cd,ef,20,21,22,23,24,25,26,27,28,29,2a,2b,2c,2d,2e,2f</b></p>
<p>Set fixed-length binary attribute using value in hex sequence format:</p>
<p><b># sg_write_attr /dev/sg1 &quot;MediumGUID:63 38 66 36 62 39 32 32 2d 37 38 38 39 2d 31 31 65 64 2d 38 65 35 31 2d 66 37 36 65 62 32 63 39 38 38 64 31&quot;</b></p>
<p>Delete an attribute using empty value:</p>
<p><b># sg_write_attr /dev/sg1 BarCode=</b> <br/> or <br/> <b># sg_write_attr /dev/sg1 BarCode:</b></p>
<p>Delete multiple attributes:</p>
<p><b># sg_write_attr /dev/sg1 UserLabel= BarCode= 0x805=</b></p>
<p>Set attributes specified in the text input file:</p>
<p><b># sg_write_attr --in=attrs.txt /dev/sg1</b> <br/> Contents of the &quot;attrs.txt&quot; file: <br/> <i>AppVersion=1.02.15</i> <br/> UserLabel=User Label 1 <br/> LastWritten=251120221637 <br/> Barcode=BARCODE02 <br/> OwningHost=backup_server <br/> MediaPoolName=First Media Pool <br/> PartUserLabel=PART01 <br/> LUatPart=1 <br/> AppFmtVersion=MTF0125 <br/> VCI=0x0123456789abcdef <br/> MediumGUID:62 64 61 36 62 30 35 34 2d 37 38 38 39 2d 31 31 65 64 2d 39 65 64 30 2d 62 37 31 30 63 32 62 63 30 34 30 39</p>
<p>Set attribute list specified in the hexadecimal format input file:</p>
<p><b># sg_write_attr --in=attrs_hex.txt --hex /dev/sg1</b> <br/> Contents of the &quot;attrs_hex.txt&quot; file: <br/> <i>00 00 00 25 08 06 01 00 20 42 41 52 43 4f 44 45</i> <br/> 2d 30 32 20 20 20 20 20 20 20 20 20 20 20 20 20 <br/> 20 20 20 20 20 20 20 20 20</p>
<p>Set attribute list specified in the raw binary input file:</p>
<p><b># sg_write_attr --in=attrs_raw.bin --raw /dev/sg1</b> <br/> Contents of the &quot;attrs_raw.bin&quot; file: <br/> <i>$ od -A x -t x1z -v attrs_raw.bin</i> <br/> 000000 00 00 00 25 08 06 01 00 20 42 41 52 43 4f 44 45 &gt;...%.... BARCODE&lt; <br/> 000010 2d 30 32 20 20 20 20 20 20 20 20 20 20 20 20 20 &gt;-02 &lt; <br/> 000020 20 20 20 20 20 20 20 20 20 &gt; &lt; <br/> 000029</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_write_attr is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert and Boris Fox.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2020 Douglas Gilbert, 2022-2023 Boris Fox <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_read_attrs(sg3_utils)</b></p>
