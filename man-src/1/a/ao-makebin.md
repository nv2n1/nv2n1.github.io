---
title: "ao-makebin(1)"
name: "ao-makebin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-makebin/"
description: "ao-makebin – construct raw binary file or DFU image from collection of ELF files"
---

<p>ao-makebin – construct raw binary file or DFU image from collection of ELF files</p> <h2>SYNOPSIS</h2>
<pre><code>ao-makebin [--base=base-address] [--output=output.bin] [--dfu] [--verbose] input.elf ...</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-makebin</i> reads the specified .elf files and writes out a raw binary flash image</p> <h2>OPTIONS</h2>
<dl> 
<dt>--base=<i>base-address</i></dt> 
<dd>This specifies the target address for the first byte of the file (default is 0)</dd> 
<dt>--output=<i>output.bin</i></dt> 
<dd>This specifies the output file (default is stdout)</dd> 
<dt>--dfu</dt> 
<dd>Creates a DFU file (as documented by ST's UM0391 user manual) instead of a raw binary file.</dd> 
<dt>--verbose</dt> 
<dd>Dumps some debug information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Keith Packard</p>
