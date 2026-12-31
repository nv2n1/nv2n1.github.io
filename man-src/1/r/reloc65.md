---

title: "reloc65(1)"
name: "reloc65"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reloc65/"
description: "reloc65 – relocator for o65 object files"
---

<p>reloc65 – relocator for o65 object files</p>
 <h2>SYNOPSIS</h2>
<pre><code>reloc65 [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>reloc65</b> is a relocator for files in the <b>o65</b> object format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o filename</b></dt> 
<dd>Set output filename. The default is <b>a.o65</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-b? addr</b></dt> 
<dd>Relocate segment <b>?</b> to <b>addr</b>. <b>?</b> should be t, d, b or z to represent the text, data, bss or zero segment respectively. See the <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1) man page for an explanation.</dd> 
<dt><b>-x?</b></dt> 
<dd>Extract segment <b>?</b> from the file instead of writing back the whole file. Valid arguments are t and d for the text or data segment respectively. Not valid for bss or zero.</dd> 
<dt><b>-X</b></dt> 
<dd>Extract text and data segment together from the file instead of writing back the whole file. Relocating data segment to the end of the text segment and bss segment to the end of the data segment (-xd and -xb options override the derived address) before extracting.</dd> 
<dt><b>-C cputype</b></dt> 
<dd>Define a new CPU type for the output file. Available values are:</dd>
<dd><b>6502</b> - documented 6502 opcodes only</dd> 
 
<dd><b>NMOS6502</b> - <b>6502</b> plus undocumented opcodes</dd> 
 
<dd><b>65SC02</b> - extends <b>6502</b> with CMOS opcodes, except for <b>BBR</b>/<b>BBS</b>/<b>SMB</b> and <b>RMB</b></dd> 
 
<dd><b>65C02</b> - extends <b>65SC02</b> with the <b>BBR</b>/<b>BBS</b>/<b>SMB</b> and <b>RMB</b> opcodes</dd> 
 
<dd><b>65CE02</b> - extends <b>65C02</b> with additional CE-specific opcodes</dd> 
 
<dd><b>65816</b> - 65816 in 6502 emulation mode; extends <b>65SC02</b></dd></dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-file65/">file65</a></b>(1), <b><a href="/docs/linux/man/1-ldo65/">ldo65</a></b>(1), <b><a href="/docs/linux/man/1-uncpk/">uncpk</a></b>(1), <b>dxa</b>(1), <b><a href="/docs/linux/man/1-xa/">xa</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by David Weinehall &lt;tao@acc.umu.se&gt; and Cameron Kaiser &lt;ckaiser@floodgap.com&gt;. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2024 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.</p>
 <h2>WEBSITE</h2>
<p>http://www.floodgap.com/retrotech/xa/</p>
