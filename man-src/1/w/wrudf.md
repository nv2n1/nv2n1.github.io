---

title: "wrudf(1)"
name: "wrudf"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wrudf/"
description: "wrudf – Maintain a UDF filesystem."
---

<p><b>wrudf </b>- Maintain a UDF filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>wrudf device
wrudf --help | -help | -h </code></pre><h2>DESCRIPTION</h2>
<p><b>wrudf</b> provides an interactive shell with operations on existing UDF filesystem: cp, rm, mkdir, rmdir, ls, cd.</p> <h3>COMMANDS</h3>
<dl> 
<dt><b>cp</b></dt> 
<dd>copy</dd> 
<dt><b>rm</b></dt> 
<dd>remove</dd> 
<dt><b>mkdir</b></dt> 
<dd>make directory</dd> 
<dt><b>rmdir</b></dt> 
<dd>remove directory</dd> 
<dt><b>lsc</b></dt> 
<dd>list files (Compact disc version)</dd> 
<dt><b>lsh</b></dt> 
<dd>list files (Hard disc version)</dd> 
<dt><b>cdc</b></dt> 
<dd>change working directory (Compact disc)</dd> 
<dt><b>cdh</b></dt> 
<dd>change working directory (Hard disc)</dd> 
<dt><b>quit</b></dt> 
<dd>quit <b>wrudf</b></dd> 
<dt><b>exit</b></dt> 
<dd>quit <b>wrudf</b></dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>wrudf</b> is part of the udftools package and is available from https://github.com/pali/udftools/.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cdrwtool/">cdrwtool</a></b>(1), <b><a href="/docs/linux/man/8-mkudffs/">mkudffs</a></b>(8), <b><a href="/docs/linux/man/8-pktsetup/">pktsetup</a></b>(8)</p>
