---
title: "readpe(1)"
name: "readpe"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readpe/"
description: "readpe – displays information about PE files"
---

<p>readpe – displays information about PE files</p>
 <h2>SYNOPSIS</h2>
<pre><code>readpe [OPTIONS]... pefile</code></pre><h2>DESCRIPTION</h2>
<p>readpe can read and display all PE file headers, fields and values. It's part of pev, the PE file analysis toolkit.</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Full output (default).  </dd> 
<dt><b>-H</b>, <b>--all-headers</b></dt> 
<dd>Show all PE headers.  </dd> 
<dt><b>-S</b>, <b>--all-sections</b></dt> 
<dd>Show PE section headers.  </dd> 
<dt><b>-f</b>, <b>--format &lt;text|csv|xml|html&gt;</b></dt> 
<dd>Change output format (default: text).  </dd> 
<dt><b>-d</b>, <b>--dirs</b></dt> 
<dd>Show data directories.  </dd> 
<dt><b>-h</b>, <b>--header &lt;dos|coff|optional&gt;</b></dt> 
<dd>Show specific header. It can be used multiple times.  </dd> 
<dt><b>-i</b>, <b>--imports</b></dt> 
<dd>Show imported functions.  </dd> 
<dt><b>-e</b>, <b>--exports</b></dt> 
<dd>Show exported functions.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show this help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Display the Optional file header of <b>putty.exe</b>:</p>
<dl> 
 
<dd>$ readpe -h optional putty.exe  </dd>
</dl>
<p>Display data directories and exported functions of <b>cards.dll</b>:</p>
<dl> 
 
<dd>$ readpe -de cards.dll  </dd>
</dl>
<p>Display all possible information about <b>svchost.exe</b> file:</p>
<dl> 
 
<dd>$ readpe svchost.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pedis</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
