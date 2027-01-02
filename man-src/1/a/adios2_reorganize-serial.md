---
title: "adios2_reorganize.serial(1)"
name: "adios2_reorganize-serial"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adios2_reorganize-serial/"
description: "adios2_reorganize.serial – ADIOS2 utility"
---

<p>adios2_reorganize.serial – ADIOS2 utility</p> <h2>SYNOPSIS</h2>
<pre><code>adios_reorganize input output rmethod "params" wmethod "params" &lt;decomposition&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>input</dt> 
<dd>Input stream path</dd> 
<dt>output</dt> 
<dd>Output file path</dd>
<dd>rmethod ADIOS method to read with</dd> 
 
<dd>Supported read methods: BPFile, HDF5, SST, SSC, DataMan</dd></dl>
<dl> 
<dt>params</dt> 
<dd>Read method parameters (in quotes; comma-separated list)</dd>
<dd>wmethod ADIOS method to write with params Write method parameters (in quotes; comma-separated list) &lt;decomposition&gt; list of numbers e.g. 32 8 4</dd> 
 
<dd>Decomposition values in each dimension of an array The product of these number must be less then the number of processes. Processes whose rank is higher than the product, will not write anything.</dd> 
 
<dd>Arrays with less dimensions than the number of values,</dd> 
 
<dd>will be decomposed with using the appropriate number of values.</dd></dl>
<p>?[1;36m[Sat Sep 07 17:06:16 2024]?[1;34m [ADIOS2 EXCEPTION]?[0m &lt;Utils&gt; &lt;AdiosReorganize&gt; &lt;Reorganize&gt; : Not enough arguments. At least 6 are required?[0m</p>
