---
title: "pepack(1)"
name: "pepack"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pepack/"
description: "pepack – check if a PE file is packed"
---

<p>pepack – check if a PE file is packed</p>
 <h2>SYNOPSIS</h2>
<pre><code>pepack [OPTIONS]... pefile</code></pre><h2>DESCRIPTION</h2>
<p>pepack uses a pre-defined database to check packer signatures patterns in PE file. If no database is set, pepack tries to identify if executable is packed. It's part of pev, the PE file analysis toolkit.</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--database &lt;database&gt;</b></dt> 
<dd>Use database file (default: ./userdb.txt).  </dd> 
<dt><b>-f</b>, <b>--format &lt;text|csv|xml|html&gt;</b></dt> 
<dd>Change output format (default: text)  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Check <b>sample.exe</b> for packers signatures:</p>
<dl> 
 
<dd>$ pepack sample.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pedis</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>readpe</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
