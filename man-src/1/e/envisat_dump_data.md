---
title: "envisat_dump_data(1)"
name: "envisat_dump_data"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envisat_dump_data/"
description: "argc: – envisat_dump_data"
---

<p>argc: – envisat_dump_data</p> <h2>SYNOPSIS</h2>
<pre><code>envisat_dump_data envisat-product outputfile [l0 lN p0 pN]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>argc: 2</p>
<dl> 
 
<dd>where envisat-product is the input filename</dd>
</dl>
<dl> 
<dt>outputfile</dt> 
<dd>is the output filename</dd> 
<dt>l0</dt> 
<dd>is the first azimuth line (starting at 1)</dd> 
<dt>lN</dt> 
<dd>is the last azimuth line</dd> 
<dt>p0</dt> 
<dd>is the first range pixel (starting at 1)</dd> 
<dt>pN</dt> 
<dd>is the last range pixel</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>envisat_dump_data ASA_IMS_1PNDPA20021025_175208_000000162010_00356_03416_0005.N1 crop.out 0 10 0 100</dd>
</dl>
<p>Usage: envisat_dump_data envisat-product outputfile [l0 lN p0 pN]</p>
<dl> 
 
<dd>where envisat-product is the input filename</dd>
</dl>
<dl> 
<dt>outputfile</dt> 
<dd>is the output filename</dd> 
<dt>l0</dt> 
<dd>is the first azimuth line (starting at 1)</dd> 
<dt>lN</dt> 
<dd>is the last azimuth line</dd> 
<dt>p0</dt> 
<dd>is the first range pixel (starting at 1)</dd> 
<dt>pN</dt> 
<dd>is the last range pixel</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>envisat_dump_data ASA_IMS_1PNDPA20021025_175208_000000162010_00356_03416_0005.N1 crop.out 0 10 0 100</dd>
</dl>
