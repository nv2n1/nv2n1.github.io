---
title: "hugeedit(7)"
name: "hugeedit"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hugeedit/"
description: "hugeedit – Set default policy for backing text and data with hugepages"
---

<p>hugeedit – Set default policy for backing text and data with hugepages</p> <h2>SYNOPSIS</h2>
<pre><code>hugeedit binary
hugeedit [options] binary</code></pre><h2>DESCRIPTION</h2>
<p><b>hugectl</b> runs processes with a specific policy for backing memory regions with hugepages. Ordinarily when processes are relinked with <b>libhugetlbfs</b> using the recommended linking method, either <b>hugectl</b> is required on each execution or environment variables must be set for each execution. <b>hugeedit</b> can be used to set bits in the ELF header that determine if the text or data segments are backed by default without further intervention.</p>
<p>If no arguments are specified, <b>hugeedit</b> will display what the current defaults for each segment in a binary are. The available options are</p>

<dl> 
<dt><b>--text</b></dt> 
<dd>Back the text segments of the binary by default.  </dd> 
<dt><b>--data</b></dt> 
<dd>Back the data segments of the binary by default  </dd> 
<dt><b>--disable</b></dt> 
<dd>Back all segments using small pages by default  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-oprofile/">oprofile</a>(1),</i> <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7),</i> <i><a href="/docs/linux/man/8-hugectl/">hugectl</a>(8)</i></p> <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
