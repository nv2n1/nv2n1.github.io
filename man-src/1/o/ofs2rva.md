---
title: "ofs2rva(1)"
name: "ofs2rva"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ofs2rva/"
description: "ofs2rva – converts a PE raw file offset to relative virtual address"
---

<p>ofs2rva – converts a PE raw file offset to relative virtual address</p>
 <h2>SYNOPSIS</h2>
<pre><code>ofs2rva offset pefile</code></pre><h2>DESCRIPTION</h2>
<p>ofs2rva converts a raw file offset to RVA (Relative Virtual Address), if it's valid. It's part of pev, the PE file analysis toolkit.</p>
<p><i>offset</i> is a valid PE file offset in decimal or hexadecimal (prefixed with 0x).</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show this help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Get RVA of 0x1b9b8 offset of <b>calc.exe</b>:</p>
<dl> 
 
<dd>$ ofs2rva 0x1b9b8 calc.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>pedis</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>readpe</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p>rva2ofs(1)</p>
