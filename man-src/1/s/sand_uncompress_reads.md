---
title: "sand_uncompress_reads(1)"
name: "sand_uncompress_reads"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sand_uncompress_reads/"
description: "sand_uncompress_reads – uncompress sequence data"
---

<p><b>sand_uncompress_reads</b> - uncompress sequence data</p>
 <h2>SYNOPSIS</h2>
<pre><code>sand_uncompress_reads [-qvh] [infile] [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>sand_uncompress_reads</b> reads sequence data in compressed FASTA format (cfa) used by <b>sand_filter_master(1)</b> and <b>sand_align_master(1)</b>. and produces output in the standard FASTA format.</p>
<p>If the output file is omitted, standard output is used. if the input file is omitted, standard input is used. After completing the compression, this program will output a summary line of sequences and bytes compressed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -q</b></dt> 
<dd>Quiet mode: suppress summary line.</dd> 
<dt><b> -h</b></dt> 
<dd>Display version information.</dd> 
<dt><b> -v</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To uncompress mydata.cfa into mydata.fasta:</p>

<dl> 
 
<dd> <pre>% sand_uncompress_reads mydata.cfa mydata.fa</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>SAND User Manual</b></li> <li><b>sand_filter_master(1)</b> <b>sand_filter_kernel(1)</b> <b>sand_align_master(1)</b> <b>sand_align_kernel(1)</b> <b>sand_compress_reads(1)</b> <b>sand_uncompress_reads(1)</b> <b>work_queue_worker(1)</b>    </li>
</ul>
