---
title: "pedis(1)"
name: "pedis"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pedis/"
description: "pedis – disassemble PE sections and functions"
---

<p>pedis – disassemble PE sections and functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>pedis [OPTIONS]... pefile</code></pre><h2>DESCRIPTION</h2>
<p>pedis is a PE disassembler relyng on udis86 library. It can disassembly entire sections, functions or any file position you want. It's part of pev, the PE file analysis toolkit.</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--att</b></dt> 
<dd>Set AT&amp;T assembly syntax (default: Intel).  </dd> 
<dt><b>-e</b>, <b>--entrypoint</b></dt> 
<dd>Disassemble the entire entrypoint function.  </dd> 
<dt><b>-f</b>, <b>--format &lt;text|csv|xml|html&gt;</b></dt> 
<dd>Change output format (default: text).  </dd> 
<dt><b>-m</b>, <b>--mode &lt;16|32|64&gt;</b></dt> 
<dd>Disassembly mode (default: auto).  </dd> 
<dt><b>-i &lt;number&gt;</b></dt> 
<dd>Number of instructions to disassemble.  </dd> 
<dt><b>-n &lt;number&gt;</b></dt> 
<dd>Number of bytes to disassemble.  </dd> 
<dt><b>-o</b>, <b>--offset &lt;offset&gt;</b></dt> 
<dd>Disassemble at specified offset, either in decimal or hexadecimal format (prefixed with 0x).  </dd> 
<dt><b>-r</b>, <b>--rva &lt;rva&gt;</b></dt> 
<dd>Disassemble at specified RVA, either in decimal or hexadecimal format (prefixed with 0x).  </dd> 
<dt><b>-s</b>, <b>--section &lt;name&gt;</b></dt> 
<dd>Disassemble en entire section given.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show this help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Disassemble RVA 0x4c4df from <b>putty.exe</b>:</p>
<dl> 
 
<dd>$ pedis -r 0x4c4df putty.exe  </dd>
</dl>
<p>Disassembly the entrypoint of a 64-bit PE32+ <b>wordpad.exe</b>:</p>
<dl> 
 
<dd>$ pedis -m 64 --entrypoint putty.exe  </dd>
</dl>
<p>Disassembly in 16-bits mode, starting from offset 0x40, 32 bytes of code from <b>game.exe</b>:</p>
<dl> 
 
<dd>$ pedis -m 16 -o 0x40 -n 32 game.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>readpe</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
