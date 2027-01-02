---
title: "mdioblock(1)"
name: "mdioblock"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdioblock/"
description: "mdioblock – Qualcomm Atheros Clause 22 MDIO Instruction Block Assembler"
---

<p>mdioblock – Qualcomm Atheros Clause 22 MDIO Instruction Block Assembler</p>
 <h2>SYNOPSIS</h2>
<p>mdioblock [options] file [file] [...] [&gt;stdout]</p><p>mdioblock [options] [&lt;stdin] [&gt;stdout]</p><h2>DESCRIPTION</h2>
<p>Assemble an Atheros MDIO instruction block from hexadecimal register instructions. MDIO instruction blocks are written to Atheros powerline devices as modules using the <b>VS_MOD_OP</b> message type. Alternately, program <b>int6kmod</b> can be used.</p>

<p>Atheros MDIO modules consists of a 16-bit header followed by one or more MDIO communication frames with register masks and padded to the nearest multiple of 32-bits for download purposes. MDIO instructions are specified here using <b>802.3 Clause 22</b> (or <i>phy</i>, <i>reg</i>, <i>data</i> and <i>mask</i>) format. See program <b>mdioblock2</b> for a similar program that accepts instructions in <b>802.3ae Clause 45</b> (or <i>address</i>, <i>data</i> and <i>mask</i>) format.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. Suppresses error messages caused by instruction syntax errors.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. Prints instructions on stderr as they are processed.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Displays program help information on stderr. This option takes precedence over all other options on the command line except version information.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Displays program version information on stderr. This option takes precedence over all other options on the command line except help information. Use this option when sending screen dumps to Atheros technical staff.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>A text files contining one or more generic MDIO register intructions consisting of a <b>phy</b>, <b>reg</b>, <b>data</b> and <b>mask</b> fields. Fields are seperated by whitespace and instructions are terminated with semicolon. Multiple instructions may appear on a single line or a single instruction can span multiple lines. Script-style comments are permitted between instructions but not between fields.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros <i>AR7x00 Firmware Technical Reference Manual</i> section on the <i>Module Operation</i> message type for more information on MDIO Block format.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following command reads register instructions from file <b>mdio.txt</b> and writes them as an MDIO program block to file <b>mdio.bin</b>. In this example, the program acts as a filter.</p>

<p> <br/> # mdioblock &lt; mdio.txt &gt; mdio.bin</p>

<p>The following command reads register instructions from files <b>physetup.dat</b>, <b>flowctl.dat</b> and <b>misc.ins</b> and write them all as one MDIO block to file <b>mdio.bin</b>. The previous contents of file <b>mdio.bin</b> is overwritten.</p>

<p> <br/> # mdioblock physetup.dat flowctl.dat misc.ins &gt; mdio.bin</p>

<p>An example register instruction file might look like this. The first two lines consist of one instruction each. An instruction has <i>phy</i>, <i>reg</i>, <i>data</i> and <i>mask</i> fields. Instruction fields are separated by whitespace. Instructions are separated by a semicolon. Multiple instruction may appear on one line and one instruction can span multiple lines. Script-style comments are permitted between instructions but not between instruction fields.</p>

<p> <br/> 18 00 0000 FFFF; <br/> 10 16 003F FFFF;</p>
<p> <br/> # multiple instructions on one line;</p>
<p> <br/> 10 17 7E3F FFFF; 18 00 0000 FFFF;</p>
<p> <br/> # one instruction on multiple lines;</p>
<p> <br/> 10</p>
<p> <br/> 02</p>
<p> <br/> 0700</p>
<p> <br/> FFFF;</p>
<p> <br/> 10 03 0000 FFFF; <br/> 18 00 0000 FFFF; <br/> 14 00 007D FFFF; <br/> 14 01 0000 FFFF;</p>

<p>A 16-bit hexdump of the MDIO block will look like this on little-endian hosts. The block consists of a 16-bit header followed by a variable number of 16-bit triplets. The header indicates the number of triplets that follow. Each triplet specifies a 16-bit operation, a 16-bit data value and a 16-bit data mask. The application of these fields is beyond the scope of this man page. Consult the IEEE standards for more information.</p>

<p> <br/> # hexdump mdio.bin <br/> 0000000 0241 8185 0000 ffff ad05 003f ffff af05 <br/> 0000010 7e3f ffff 8185 0000 ffff 8505 0700 ffff <br/> 0000020 8705 0000 ffff 8185 0000 ffff 8145 007d <br/> 0000030 ffff 8345 0000 ffff</p>

<p>An 8-bit dump of the MDIO block will look like this on all hosts since the MDIO block is always distributed in little-endian format.</p>

<p> <br/> # hexdmp mdio.bin <br/> 00000000 41 02 85 81 00 00 FF FF 05 AD 3F 00 FF FF 05 AF A.........?..... <br/> 00000010 3F 7E FF FF 85 81 00 00 FF FF 05 85 00 07 FF FF ?~.............. <br/> 00000020 05 87 00 00 FF FF 85 81 00 00 FF FF 45 81 7D 00 ............E.}. <br/> 00000030 FF FF 45 83 00 00 FF FF ..E.....</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kmod</b>(<b>1</b>), <b>int6kmdio</b>(<b>1</b>), <b>int6kmdio2</b>(<b>1</b>), <b>mdioblock2</b>(<b>1</b>), <b>mdiodump</b>(<b>1</b>), <b>mdiogen</b>(<b>1</b>)</p>
 <h2>CREDITS</h2>
<p>Charles Maier</p>
