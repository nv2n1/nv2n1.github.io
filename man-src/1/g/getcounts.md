---
title: "getCounts(1)"
name: "getcounts"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcounts/"
description: "getCounts.py – generate read counts for each input file"
---

<p>getCounts.py – generate read counts for each input file</p> <h2>SYNOPSIS</h2>
<pre><code>getCounts.py [options] [&lt;inputFile.thetaMeans&gt;]+</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>This program reads supplied .thetaMeans files and using either information from .prob files or Nmap option generates read counts for each input file provided.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b> OUT, <b>--outFile</b>=<i>OUT</i></dt> 
<dd>Output file</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>-p</b> PROBDIR, <b>--probDir</b>=<i>PROBDIR</i></dt> 
<dd>Directory with .prob files. The program will look in here for files with same name except fot extension .prob in order to find out total-aligned-read counts for each experiment.</dd> 
<dt><b>-n</b> NMAP, <b>--Nmap</b>=<i>NMAP</i></dt> 
<dd>Comma separated list of total aligned-read-counts for each experiment.</dd>
</dl>
