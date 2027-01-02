---
title: "rva2ofs(1)"
name: "rva2ofs"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rva2ofs/"
description: "rva2ofs – converts a PE relative virtual address to raw file offset"
---

<p>rva2ofs – converts a PE relative virtual address to raw file offset</p>
 <h2>SYNOPSIS</h2>
<pre><code>rva2ofs rvs pefile</code></pre><h2>DESCRIPTION</h2>
<p>rva2ofs converts a RVA (Relative Virtual Address) to raw file offset, if possible. It's part of pev, the PE file analysis toolkit.</p>
<p><i>rva</i> is a valid PE RVA in decimal or hexadecimal (prefixed with 0x).</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show this help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Get offset from RVA 0x12db of <b>cards.dll</b>:</p>
<dl> 
 
<dd>$ rva2ofs 0x12db cards.dll  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pedis</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>readpe</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p>ofs2rva(1)</p>
