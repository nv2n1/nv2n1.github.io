---
title: "aiebu-dump(1)"
name: "aiebu-dump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aiebu-dump/"
description: "aiebu-dump – inspect and disassemble AIE binaries"
---

<p>aiebu-dump – inspect and disassemble AIE binaries</p> <h2>DESCRIPTION</h2>
<p>aiebu dumping utility (aiebu-dump) for aie binaries Usage:</p>
<dl> 
 
<dd>aiebu-dump [OPTION...] positional parameters</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--archive-headers</b></dt> 
<dd>Display archive header information</dd> 
<dt><b>-f</b>, <b>--file-headers</b></dt> 
<dd>Display the contents of the overall file header</dd> 
<dt><b>-p</b>, <b>--private-headers</b></dt> 
<dd>Display opcode frequency in the control code binary</dd> 
<dt><b>-x</b>, <b>--all-headers</b></dt> 
<dd>Display contents of all elf headers</dd> 
<dt><b>-d</b>, <b>--disassemble</b></dt> 
<dd>Display assembler contents of ctrltext sections if elf file is provided or display control packet</dd> 
<dt>in assembled format if control packet</dt> 
<dd>binary file is provided</dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-m</b>, <b>--architecture</b> arg</dt> 
<dd>Specify the target architecture as MACHINE (aie2ps/aie2asm/aie2txn/aie2dpu) (default: unspecified)</dd> 
<dt><b>-D</b>, <b>--disassemble-all</b></dt> 
<dd>Display assembler contents of all sections</dd> 
<dt><b>-t</b>, <b>--syms</b></dt> 
<dd>Display contents of the symbols table(s)</dd> 
<dt><b>-r</b>, <b>--reloc</b></dt> 
<dd>Display relocation entries in the file</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show version and exit</dd>
<dd>Build Version Branch:</dd> 
 
<dd>Build Version Hash:</dd> 
 
<dd>Build Version Hash Date:</dd> 
 
<dd>Build Version Date: Wed, 29 Oct 2025 15:29:43 <b>-0500</b></dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>aiebu-dump</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>aiebu-dump</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info aiebu-dump</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
