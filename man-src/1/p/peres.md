---
title: "peres(1)"
name: "peres"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peres/"
description: "peres – analyze and extract PE file resources"
---

<p>peres – analyze and extract PE file resources</p>
 <h2>SYNOPSIS</h2>
<pre><code>peres [OPTIONS]... pefile</code></pre><h2>DESCRIPTION</h2>
<p>peres opens the resource section of a PE file and to read and extract resources. It's part of pev, the PE file analysis toolkit.</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Show all information, statistics and extract the resources.  </dd> 
<dt><b>-f</b>, <b>--format &lt;text|csv|xml|html&gt;</b></dt> 
<dd>Change output format (default is text).  </dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Show resources information.  </dd> 
<dt><b>-x</b>, <b>--extract</b></dt> 
<dd>Extract resources.  </dd> 
<dt><b>-s</b>, <b>--statistics</b></dt> 
<dd>Show resource section statistics.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the File Version from resources section.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show program version and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show this help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Show resources statistics of <b>putty.exe</b>:</p>
<dl> 
 
<dd>$ peres -s putty.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pedis</b>(1), <b>pehash</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>readpe</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
