---
title: "umps3-objdump(1)"
name: "umps3-objdump"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umps3-objdump/"
description: "umps3-objdump – The umps3-objdump object file analysis utility"
---

<p>umps3-objdump – The umps3-objdump object file analysis utility</p> <h2>SYNOPSIS</h2>
<pre><code>umps3-objdump [OPTIONS] FILE</code></pre><h2>DESCRIPTION</h2>
<p>The command-line umps3-objdump utility is used to analyze object files created by the umps3-elf2umps utility.</p>
<p>This utility performs the same functions as mipsel-linux-gnu-objdump (or mips-linux-gnu-objdump) which is included in the cross-platform development tool set.</p>
<p>umps3-objdump is used to analyze .core, .rom, and .aout object files while mipsel-linux-gnu-objdump is used to analyze ELF-formatted object files.</p>
<p>The output from umps3-objdump is directed to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Optional flag to show the .aout program header, if present.</dd> 
<dt>-d</dt> 
<dd>Optional flag to “disassemble” and display the .text area in <i>FILE</i>.</dd>
</dl>

<dl> 
 
<dd>This is an “assembly” dump of the code, thus it will contain load and branch delay slots; differing from the machine language version of the same code.</dd> 
<dt>-x</dt> 
<dd>Optional flag to produce a complete little-endian format hexadecimal word dump of <i>FILE</i>.</dd>
<dd>Zero-filled blocks will be skipped and marked with *asterisks*.</dd></dl>

<dl> 
 
<dd>The output will appear identical regardless of whether <i>FILE</i> is little-endian or big-endian.</dd> 
<dt>-b</dt> 
<dd>Optional flag to produce a complete byte dump of <i>FILE</i>.</dd>
<dd>Zero-filled blocks will be skipped and marked with *asterisks*.</dd></dl>

<dl> 
 
<dd>Unlike with the <i>-x</i> flag, the endian-format of the output will depend on the endianness of <i>FILE</i>; i.e. if <i>FILE</i> is big-endian than the output will be big-endian.</dd> 
<dt>-a</dt> 
<dd>Flag to perform all of the above optional operations.</dd>
</dl> <h2>FILES</h2>
<p><i>FILE</i> is the .core, .rom, or .aout object file to be analyzed.</p> <h2>AUTHOR</h2>
<p>Mauro Morsiani</p>
<p>Contributors can be listed on GitHub.</p> <h2>BUGS</h2>
<p>Report issues on GitHub: <i>https://github.com/virtualsquare/umps3</i></p> <h2>SEE ALSO</h2>
<p><b>umps3</b>(1), <b>umps3-elf2umps</b>(1), <b>umps3-mkdev</b>(1)</p>
<p>Full documentation at: <i>https://github.com/virtualsquare/umps3</i></p>
<p>Project wiki: <i>https://wiki.virtualsquare.org/#!umps/umps.md</i></p> <h2>COPYRIGHT</h2>
<p>2004, Mauro Morsiani</p>
