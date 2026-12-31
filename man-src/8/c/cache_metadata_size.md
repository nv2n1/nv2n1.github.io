---
title: "cache_metadata_size(8)"
name: "cache_metadata_size"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache_metadata_size/"
description: "cache_metadata_size – Estimate the size of the metadata device needed for a given configuration."
---

<p><b>cache_metadata_size </b>- Estimate the size of the metadata device needed for a given configuration. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cache_metadata_size [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>cache_metadata_size</b> estimates the size of the metadata. Either <b>--nr-blocks</b>, or <b>--block-size</b> and <b>--device-size</b> must be specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--nr-blocks</b> {natural}</b></dt> 
<dd>Specify the number of cache blocks.</dd> 
<dt><b><b>--block-size</b> {sectors}</b></dt> 
<dd>Specify the size of each cache block in 512 byte sectors.</dd> 
<dt><b><b>--device-size</b> {sectors}</b></dt> 
<dd>Specify total size of the fast device used in the cache. In 512 byte sectors.</dd> 
<dt><b><b>--max-hint-width</b> {nr bytes}</b></dt> 
<dd>Specify hint width.</dd>
</dl>

<pre>    Cache policies use a per block 'hint' to record extra info (for instance
    hit counts).  At the moment all policies use a 4 byte hint
    width.  If you want to use a different hint width specify it with this
    switch.
</pre> <h2>EXAMPLE</h2>
<p>$ <b>cache_metadata_size</b> <b>--nr-blocks</b> 10240</p>
<p>$ <b>cache_metadata_size</b> <b>--block-size</b> 128 <b>--device-size</b> 1024000</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8), <b><a href="/docs/linux/man/8-cache_repair/">cache_repair</a></b>(8), <b><a href="/docs/linux/man/8-cache_restore/">cache_restore</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;heinzm@redhat.com&gt;</p>
