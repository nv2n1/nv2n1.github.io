---
title: "pehash(1)"
name: "pehash"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pehash/"
description: "pehash – calculate hashes of PE pieces"
---

<p>pehash – calculate hashes of PE pieces</p>
 <h2>SYNOPSIS</h2>
<pre><code>pehash [OPTIONS]... pefile</code></pre><h2>DESCRIPTION</h2>
<p>pehash uses libssl, libfuzzy and other black magic to calculate PE file hashes. It's part of pev, the PE file analysis toolkit.</p>
<p><i>pefile</i> is a PE32/PE32+ executable or dynamic linked library file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Hash file, sections and headers with md5, sha1, sha256, ssdeep and imphash.  </dd> 
<dt><b>-c</b>, <b>--content</b></dt> 
<dd>Hash only the file content (default).  </dd> 
<dt><b>-f</b>, <b>--format &lt;text|csv|xml|html&gt;</b></dt> 
<dd>Change output format (default is text).  </dd> 
<dt><b>-h</b>, <b>--header &lt;dos|coff|optional&gt;</b></dt> 
<dd>Hash only the header with the specified name.  </dd> 
<dt><b>-s</b>, <b>--section &lt;section_name&gt;</b></dt> 
<dd>Hash only the section with the specified name.  </dd> 
<dt><b>--section-index &lt;section_index&gt;</b></dt> 
<dd>Hash only the section at the specified index (1..n).  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show this help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Check all supported checksums of <b>putty.exe</b> file:</p>
<dl> 
 
<dd>$ pehash -a putty.exe  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please, check the latest development code and report at https://github.com/mentebinaria/readpe/issues</p>
 <h2>SEE ALSO</h2>
<p><b>ofs2rva</b>(1), <b>pedis</b>(1), <b>peldd</b>(1), <b>pepack</b>(1), <b>peres</b>(1), <b>pescan</b>(1), <b>pesec</b>(1), <b>pestr</b>(1), <b>readpe</b>(1), <b>rva2ofs</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 - 2020 pev authors. License GPLv2+: GNU GPL version 2 or later &lt;https://www.gnu.org/licenses/gpl-2.0.txt&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
