---
title: "sand_compress_reads(1)"
name: "sand_compress_reads"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sand_compress_reads/"
description: "sand_compress_reads – compress sequence data"
---

<p><b>sand_compress_reads</b> - compress sequence data</p>
 <h2>SYNOPSIS</h2>
<pre><code>sand_compress_reads [-qcivh] [infile] [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>sand_compress_reads</b> reads sequence data in standard FASTA format, and produces output in the compressed FASTA (cfa) format used by the <b>sand_filter_master(1)</b> and <b>sand_align_master(1)</b>.</p>
<p>If the output file is omitted, standard output is used. if the input file is omitted, standard input is used. After completing the compression, this program will output a summary line of sequences and bytes compressed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -q</b></dt> 
<dd>Quiet mode: suppress summary line.</dd> 
<dt><b> -c</b></dt> 
<dd>Remove Celera read ids if data came from the Celera gatekeeper.</dd> 
<dt><b> -i</b></dt> 
<dd>Remove Celera read ids but leave internal ids if the data came from the Celera gatekeeper.</dd> 
<dt><b> -h</b></dt> 
<dd>Display version information.</dd> 
<dt><b> -v</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To compress mydata.fasta into mydata.cfa:</p>

<dl> 
 
<dd> <pre>% sand_compress_reads mydata.fasta mydata.cfa</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>SAND User Manual</b></li> <li><b>sand_filter_master(1)</b> <b>sand_filter_kernel(1)</b> <b>sand_align_master(1)</b> <b>sand_align_kernel(1)</b> <b>sand_compress_reads(1)</b> <b>sand_uncompress_reads(1)</b> <b>work_queue_worker(1)</b>    </li>
</ul>
