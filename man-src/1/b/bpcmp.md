---
title: "bpcmp(1)"
name: "bpcmp"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpcmp/"
description: "bpcmp.py – compare ADIOS2 data files"
---

<p>bpcmp.py – compare ADIOS2 data files</p> <h2>DESCRIPTION</h2>
<p>usage: bpcmp [-h] [-t TOLERANCE] [-p TOLPERC] [-s] [-v] file.bp [file.bp ...]</p>
<p>Utility code to compare the data within BP files</p> <h3>positional arguments:</h3>
<dl> 
<dt>file.bp</dt> 
<dd>list of BP files to be compared</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b>, <b>--tolerance</b> TOLERANCE</dt> 
<dd>tolerance for comparing values (default: 0)</dd> 
<dt><b>-p</b>, <b>--perc-tolerance</b> TOLPERC</dt> 
<dd>tolerance as percentage of values (default: 0)</dd> 
<dt><b>-s</b>, <b>--stats</b></dt> 
<dd>compare stats (min/max) and not values</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>all different values are printed, not just a summary</dd>
</dl>
<p>If more than two files are provided, all files are compared to the first</p>
