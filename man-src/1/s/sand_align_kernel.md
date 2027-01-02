---
title: "sand_align_kernel(1)"
name: "sand_align_kernel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sand_align_kernel/"
description: "sand_align_kernel – align candidate sequences sequentially"
---

<p><b>sand_align_kernel</b> - align candidate sequences sequentially</p>
 <h2>SYNOPSIS</h2>
<pre><code>sand_align_kernel [options] [input file]</code></pre><h2>DESCRIPTION</h2>
<p><b>sand_align_kernel</b> aligns candidate sequences sequentially. It is not normally called by the user, but is invoked by <b>sand_align_master(1)</b> for each sequential step of a distributed alignment workload. The options to <b>sand_align_kernel</b> control the type of alignment (Smith-Waterman, Prefix-Suffix, Banded, etc) and the quality threshhold for reporting alignments. These options are typically passed in by giving the <b>-e</b> option to <b>sand_align_master</b>.</p>
<p><b>sand_align_kernel</b> reads a list of sequences from the given input file, or from standard input if none is given. The sequences are in the compressed fasta format produced by <b>sand_compress_reads(1)</b>. The first sequence in the input is compared against all following sequences until a separator line. Following the separator, the next sequence is compared against all following sequences until the following separator, and so on.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -a <i>&lt;sw|ps|banded&gt;</i></b></dt> 
<dd>Specify the type of alignment: sw (Smith-Waterman), ps (Prefix-Suffix), or banded. If not specified, default is banded.</dd> 
<dt><b> -o <i>&lt;ovl|ovl_new|align|matrix&gt;</i></b></dt> 
<dd>Specify how each alignment should be output: ovl (Celera V5, V6 OVL format), ovl_new (Celera V7 overlap format), align (display the sequences and alignment graphically) or matrix (display the dynamic programming matrix). <b>sand_align_master(1)</b> expects the ovl output format, which is the default. The other formats are useful for debugging.</dd> 
<dt><b> -m <i>&lt;length&gt;</i></b></dt> 
<dd>Minimum aligment length (default: 0).</dd> 
<dt><b> -q <i>&lt;quality&gt;</i></b></dt> 
<dd>Minimum match quality (default: 1.00)</dd> 
<dt><b> -x</b></dt> 
<dd>Delete input file after completion.</dd> 
<dt><b> -d <i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem. (Try <b>-d all</b> to start.</dd> 
<dt><b> -v</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h</b></dt> 
<dd>Display this message.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Users do not normally invoke sand_align_kernel directly. Instead, pass arguments by using the <b>-e</b> option to <b>sand_align_master(1)</b>. For example, to specify a minimum alignment length of 5 and a minimum quality of 0.25:</p>

<dl> 
 
<dd> <pre>% sand_align_master sand_align_kernel -e &quot;-m 5 -q 0.25&quot; mydata.cand mydata.cfa mydata.ovl</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>SAND User Manual</b></li> <li><b>sand_filter_master(1)</b> <b>sand_filter_kernel(1)</b> <b>sand_align_master(1)</b> <b>sand_align_kernel(1)</b> <b>sand_compress_reads(1)</b> <b>sand_uncompress_reads(1)</b> <b>work_queue_worker(1)</b>    </li>
</ul>
