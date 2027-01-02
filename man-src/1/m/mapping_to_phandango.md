---
title: "mapping_to_phandango(1)"
name: "mapping_to_phandango"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapping_to_phandango/"
description: "mapping_to_phandango – create a plot file for visualisation in phandango"
---

<p>mapping_to_phandango – create a plot file for visualisation in phandango</p> <h2>SYNOPSIS</h2>
<pre><code>mapping_to_phandango -s &lt;sam_file&gt; -k &lt;seer_kmers&gt; &gt; phandango.plot</code></pre><h2>DESCRIPTION</h2>
<p>Creates a plot file for visualisation in phandango</p> <h2>OPTIONS</h2> <h3>Required</h3>
<dl> 
<dt><b>-s</b>, <b>--sam</b></dt> 
<dd>Sam file of kmers mapped to reference (unsorted)</dd> 
<dt><b>-k</b>, <b>--kmers</b></dt> 
<dd>Kmers that were mapped</dd>
</dl> <h3>Optional</h3>
<dl> 
<dt><b>-m</b>, <b>--map</b></dt> 
<dd>Minimum mapping quality</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays this message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
