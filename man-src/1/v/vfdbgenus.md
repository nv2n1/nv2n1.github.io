---
title: "VFDBgenus(1)"
name: "vfdbgenus"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfdbgenus/"
description: "VFDBgenus – Extract virulence genes by genus from the VFDB database"
---

<p>VFDBgenus – Extract virulence genes by genus from the VFDB database</p> <h2>SYNOPSIS</h2>
<pre><code>VFDBgenus [-h] --infile INFILE [--genus GENUS]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the SRST2 suite.</p>
<p>Extract virulence genes by genus from the VFDB database available at http://www.mgc.ac.cn/VFs/Down/CP_VFs.ffn.gz</p> <h2>OPTIONS</h2> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--infile</b> INFILE</dt> 
<dd>Raw VFDB sequences file (fasta, e.g. download from http://www.mgc.ac.cn/VFs/Down/CP_VFs.ffn.gz)</dd> 
<dt><b>--genus</b> GENUS</dt> 
<dd>Genus to extract (if not specified, all genera will be extracted to individual files)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
