---
title: "ao-elftohex(1)"
name: "ao-elftohex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-elftohex/"
description: "ao-elftohex – convert programs to IHX format"
---

<p>ao-elftohex – convert programs to IHX format</p> <h2>SYNOPSIS</h2>
<pre><code>ao-elftohex [--output-output.ihx] [--verbose] input.elf ...</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-elftohex</i> reads the specified .elf files and writes out a .ihx version.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--output=<i>output.ihx</i></dt> 
<dd>This specifies the output file (default is stdout)</dd> 
<dt>--verbose</dt> 
<dd>Dumps some debug information.</dd> 
<dt>--nosym</dt> 
<dd>Excluded symbol table information from the resulting file. This information is a non-standard extension supported by the Altus Metrum tools.</dd>
</dl> <h2>AUTHOR</h2>
<p>Keith Packard</p>
