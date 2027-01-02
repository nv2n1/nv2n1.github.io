---
title: "mdioblock2(1)"
name: "mdioblock2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdioblock2/"
description: "mdioblock2 – Qualcomm Atheros Clause 45 MDIO Instruction Block Assembler"
---

<p>mdioblock2 – Qualcomm Atheros Clause 45 MDIO Instruction Block Assembler</p>
 <h2>SYNOPSIS</h2>
<p>mdioblock2 [options] file [file] [...] [&gt;stdout]</p><p>mdioblock2 [options] [&lt;stdin] [&gt;stdout]</p><h2>DESCRIPTION</h2>
<p>Assemble an Atheros MDIO instruction block from hexadecimal register instructions. MDIO instruction blocks are written to Atheros powerline devices as modules using the <b>VS_MOD_OP</b> message type. Alternately, program <b>int6kmod</b> can be used.</p>

<p>Atheros MDIO modules consists of a 16-bit header followed by one or more MDIO communication frames with register masks and padded to the nearest multiple of 32-bits for download purposes. MDIO instructions are entered here using <b>802.3ae Clause 45</b> (or <i>addr</i>, <i>data</i> and <i>mask</i>) format. See program <b>mdioblock</b> for a similar program that accepts instructions in <b>802.3 Clause 22</b> (or <i>phy</i>, <i>reg</i>, <i>data</i> and <i>mask</i>) format.</p>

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
<dd>A text files contining one or more generic MDIO register intructions consisting of a <b>address</b>, <b>data</b> and <b>mask</b> fields. Fields are separated by whitespace. Instructions are terminated with semicolon. Multiple instructions may appear on one line and one instruction may span multiple lines. Script-style comments are permitted between instructions but not between instruction fields.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros <i>AR7x00 Firmware Technical Reference Manual</i> section on the <i>Module Operation</i> message type for more information on MDIO Block format.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following command reads register instructions from text file <b>mdio.txt</b> and writes binary file <b>mdio.bin</b>. In this example, the program acts as a filter, reading from <b>stdin</b> and writing to <b>stdout</b>. Progress and error messages, if any, are written to <b>stderr</b>.</p>

<p> <br/> # mdioblock2 &lt; mdio.txt &gt; mdio.bin</p>

<p>The following command reads register instructions from files <b>physetup.dat</b> then <b>flowctl.dat</b> then <b>misc.ins</b> and writes one binary MDIO block to file <b>mdio.bin</b>. The previous contents of file <b>mdio.bin</b> are overwritten.</p>

<p> <br/> # mdioblock2 physetup.dat flowctl.dat misc.ins &gt; mdio.bin</p>

<p>An example register instruction file might look like this. Instructions have <i>addr</i>, <i>data</i> and <i>mask</i> fields. Instruction fields are separated by whitespace and instructions are terminate by a semicolon. Multiple instructions can appear on one line or one instruction can span multiple lines. Script-style comments are permitted between instructions but not between instruction fields.</p>

<p> <br/> 2c 7e3f003f ffffffff; <br/> 8 500 ffffffff; <br/> 100 7d ffffffff; 30 19f005f2 ffffffff; <br/> 200 <br/> 7d <br/> ffffffff; <br/> 300 7d ffffffff; <br/> # Hello World <br/> 400 7d ffffffff; <br/> 500 7d ffffffff;</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kmod</b>(<b>1</b>), <b>int6kmdio</b>(<b>1</b>), <b>int6kmdio2</b>(<b>1</b>), <b>mdioblock</b>(<b>1</b>), <b>mdiodump</b>(<b>1</b>), <b>mdiogen</b>(<b>1</b>)</p>
 <h2>CREDITS</h2>
<p>Charles Maier</p>
