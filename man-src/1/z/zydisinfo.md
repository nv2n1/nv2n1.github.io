---
title: "ZydisInfo(1)"
name: "zydisinfo"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zydisinfo/"
description: "ZydisInfo – detailed instruction information"
---

<p><b>ZydisInfo</b> - detailed instruction information</p> <h2>SYNOPSIS</h2>
<pre><code>ZydisInfo machine_mode [stack_width] hexbytes</code></pre><h2>DESCRIPTION</h2>
<p><b>ZydisInfo</b> allows you to decode X86 &amp; X86-64 assembly displaying lots of information about it.</p> <h2>OPTIONS</h2>
<p><b>ZydisInfo</b> supports four different machine modes</p>
<dl> 
<dt><b>-real</b></dt> 
<dd>real machine mode</dd> 
<dt><b>-16</b></dt> 
<dd>16 bits machine mode</dd> 
<dt><b>-32</b></dt> 
<dd>32 bits machine mode</dd> 
<dt><b>-64</b></dt> 
<dd>64 bits machine mode</dd>
</dl>
<p>You can also specify the stack width one of the following options</p>
<dl> 
<dt><b>-16</b></dt> 
<dd>16 bits</dd> 
<dt><b>-32</b></dt> 
<dd>32 bits</dd> 
<dt><b>-64</b></dt> 
<dd>64 bits</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ ZydisInfo -64 66 3E 65 2E F0 F2 F3 48 01 A4 98 2C 01 00 00
== [    BASIC ] ==================================================
   MNEMONIC: add [ENC: DEFAULT, MAP: DEFAULT, OPC: 0x01]
     LENGTH: 15
        SSZ: 64
       EOSZ: 64
       EASZ: 64
   CATEGORY: BINARY
    ISA-SET: I86
    ISA-EXT: BASE
 EXCEPTIONS: NONE
 ATTRIBUTES: HAS_MODRM HAS_SIB HAS_REX CPUFLAG_ACCESS ACCEPTS_LOCK
[...more info...]</pre> <h2>SEE ALSO</h2>
<p>ZydisDisasm(1)</p>
