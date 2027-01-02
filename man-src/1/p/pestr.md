---
title: "pestr(1)"
name: "pestr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pestr/"
description: "pestr – search strings in PE files"
---

<p>pestr – search strings in PE files</p>
 <h2>SYNOPSIS</h2>
<pre><code>pestr [OPTIONS]... pefile</code></pre><h2>DESCRIPTION</h2>
<p>pestr search for ASCII and Unicode strings in PE files. It's part of pev, the PE file analysis toolkit.</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--min-length</b></dt> 
<dd>Set minimum string length (default: 4).  </dd> 
<dt><b>-o</b>, <b>--offset</b></dt> 
<dd>Show string offset in file.  </dd> 
<dt><b>-s</b>, <b>--section</b></dt> 
<dd>Show string section, if exists.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Search all strings in <b>putty.exe</b>:</p>
<dl> 
 
<dd>$ pestr putty.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pedis</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>readpe</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
