---
title: "llvm-otool(1)"
name: "llvm-otool"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-otool/"
description: "llvm-otool – Mach-O dumping tool"
---

<p>llvm-otool – Mach-O dumping tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-otool [option…]
  [file…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-otool</b> is a tool for dumping Mach-O files.</p>
<p>It attempts to be command-line-compatible and output-compatible with macOS’s <b>otool</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-arch &lt;value&gt;</b></dt> 
<dd>Select slice of universal Mach-O file.</dd>
</dl><dl> 
<dt><b>-chained_fixups</b></dt> 
<dd>Print chained fixup information.</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>Print linker optimization hints.</dd>
</dl><dl> 
<dt><b>-dyld_info</b></dt> 
<dd>Print bind and rebase information.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Print shared library id.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Print data section.</dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>Print universal headers.</dd>
</dl><dl> 
<dt><b>-G</b></dt> 
<dd>Print data-in-code table.</dd>
</dl><dl> 
<dt><b>--help-hidden</b></dt> 
<dd>Print help for hidden flags.</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Print help.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>Print mach header.</dd>
</dl><dl> 
<dt><b>-I</b></dt> 
<dd>Print indirect symbol table.</dd>
</dl><dl> 
<dt><b>-j</b></dt> 
<dd>Print opcode bytes.</dd>
</dl><dl> 
<dt><b>-L</b></dt> 
<dd>Print used shared libraries.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>Print load commands.</dd>
</dl><dl> 
<dt><b>-mcpu=&lt;value&gt;</b></dt> 
<dd>Select cpu for disassembly.</dd>
</dl><dl> 
<dt><b>-o</b></dt> 
<dd>Print Objective-C segment.</dd>
</dl><dl> 
<dt><b>-P</b></dt> 
<dd>Print __TEXT,__info_plist section as strings.</dd>
</dl><dl> 
<dt><b>-p &lt;function name&gt;</b></dt> 
<dd>Start disassembly at &lt;function name&gt;.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Print relocation entries.</dd>
</dl><dl> 
<dt><b>-s &lt;segname&gt; &lt;sectname&gt;</b></dt> 
<dd>Print contents of section.</dd>
</dl><dl> 
<dt><b>-t</b></dt> 
<dd>Print text section.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print version.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>Symbolize disassembled operands (implies <b>-v</b>).</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Verbose output / disassemble when printing text sections.</dd>
</dl><dl> 
<dt><b>-X</b></dt> 
<dd>Omit leading addresses or headers.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>Print all text sections.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options and commands from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-otool</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/labels/tools:llvm-objdump/&gt;&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-nm/">llvm-nm</a>(1) &lt;llvm-nm.html&gt;</b>, <b>llvm-objdump(1) &lt;llvm-objdump.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
