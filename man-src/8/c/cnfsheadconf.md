---
title: "cnfsheadconf(8)"
name: "cnfsheadconf"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cnfsheadconf/"
description: "cnfsheadconf – Read and write CNFS headers"
---

<p>cnfsheadconf – Read and write CNFS headers</p> <h2>SYNOPSIS</h2>
<pre><code>cnfsheadconf [-hw] [-c class]</code></pre><h2>DESCRIPTION</h2>
<p><i>cnfsheadconf</i> reads <i>pathetc</i>/cycbuff.conf and <i>pathetc</i>/storage.conf to determine which CNFS buffers are available. It then reads all of them or the specified cyclic buffer via the <b>-c</b> flag, and modifies the header as directed by the interactive user if <b>-w</b> is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>class</i></dt> 
<dd>Print the status of the specified class. It also modifies it in case <b>-w</b> is used.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Prompt for modifications to make to cycbuff header.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Katsuhiro Kondou &lt;kondou@nec.co.jp&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-cycbuff-conf/">cycbuff.conf</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5).</p>
