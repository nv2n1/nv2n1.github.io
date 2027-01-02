---
title: "ZydisDisasm(1)"
name: "zydisdisasm"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zydisdisasm/"
description: "ZydisDisasm – disassemble files"
---

<p><b>ZydisDisasm</b> - disassemble files</p> <h2>SYNOPSIS</h2>
<pre><code>ZydisDisasm machine_mode [input_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>ZydisDisasm</b> allows you to decode X86 &amp; X86-64 assembly files, dumping the disassembled instructions to stdout. With no <i>input_file</i> argument, <b>ZydisDisasm</b> will read input from stdin.</p> <h2>OPTIONS</h2>
<p><b>ZydisDisasm</b> supports four different machine modes</p>
<dl> 
<dt><b>-real</b></dt> 
<dd>real machine mode</dd> 
<dt><b>-16</b></dt> 
<dd>16 bits machine mode</dd> 
<dt><b>-32</b></dt> 
<dd>32 bits machine mode</dd> 
<dt><b>-64</b></dt> 
<dd>64 bits machine mode</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ ZydisDisasm -64 input.hex
and byte ptr ds:[rbx], dh
and byte ptr ds:[r14], r14b
xor eax, 0x20453220
xor byte ptr ds:[rax], r12b
xor r12b, byte ptr ds:[rax]
xor r12d, dword ptr ds:[rax]
xor al, 0x38
and byte ptr ds:[rax], dh
xor dword ptr ds:[rax], esp
xor al, 0x20
cmp dword ptr ds:[rax], edi
and byte ptr ds:[rdx], dh
and byte ptr ds:[r8], sil
xor dword ptr ds:[rax], esp
xor byte ptr ds:[rax], dh
and byte ptr ds:[rax], dh
xor byte ptr ds:[rdx], cl</pre> <h2>SEE ALSO</h2>
<p>ZydisInfo(1)</p>
