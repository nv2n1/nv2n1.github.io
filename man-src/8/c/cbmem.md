---
title: "cbmem(8)"
name: "cbmem"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cbmem/"
description: "cbmem – parser to read timestamps and console log"
---

<p>cbmem – parser to read timestamps and console log</p> <h2>SYNOPSIS</h2>
<pre><code>cbmem [-cCltTLxVvh?]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>parser to read timestamps and console log</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> | <b>--console</b>:</dt> 
<dd>print cbmem console</dd> 
<dt><b>-1</b> | <b>--oneboot</b>:</dt> 
<dd>print cbmem console for last boot only</dd> 
<dt><b>-2</b> | <b>--2ndtolast</b>:</dt> 
<dd>print cbmem console for the boot that came before the last one only</dd> 
<dt><b>-B</b> | <b>--loglevel</b>:</dt> 
<dd>maximum loglevel to print; prefix `+` (e.g. <b>-B</b> +INFO) to also print lines that have no level</dd> 
<dt><b>-C</b> | <b>--coverage</b>:</dt> 
<dd>dump coverage information</dd> 
<dt><b>-l</b> | <b>--list</b>:</dt> 
<dd>print cbmem table of contents</dd> 
<dt><b>-x</b> | <b>--hexdump</b>:</dt> 
<dd>print hexdump of cbmem area</dd> 
<dt><b>-r</b> | <b>--rawdump</b> ID:</dt> 
<dd>print rawdump of specific ID (in hex) of cbtable</dd> 
<dt><b>-t</b> | <b>--timestamps</b>:</dt> 
<dd>print timestamp information</dd> 
<dt><b>-T</b> | <b>--parseable-timestamps</b>:</dt> 
<dd>print parseable timestamps</dd> 
<dt><b>-S</b> | <b>--stacked-timestamps</b>:</dt> 
<dd>print stacked timestamps (e.g. for flame graph tools)</dd> 
<dt><b>-a</b> | <b>--add-timestamp</b> ID:</dt> 
<dd>append timestamp with ID</dd> 
<dt><b>-L</b> | <b>--tcpa-log</b></dt> 
<dd>print TPM log</dd> 
<dt><b>-V</b> | <b>--verbose</b>:</dt> 
<dd>verbose (debugging) output</dd> 
<dt><b>-v</b> | <b>--version</b>:</dt> 
<dd>print the version</dd> 
<dt><b>-h</b> | <b>--help</b>:</dt> 
<dd>print this help</dd>
</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
