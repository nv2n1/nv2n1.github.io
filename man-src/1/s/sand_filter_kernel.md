---
title: "sand_filter_kernel(1)"
name: "sand_filter_kernel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sand_filter_kernel/"
description: "sand_filter_kernel – filter read sequences sequentially"
---

<p><b>sand_filter_kernel</b> - filter read sequences sequentially</p>
 <h2>SYNOPSIS</h2>
<pre><code>sand_filter_kernel [options] &lt;sequence file&gt; [second sequence file]</code></pre><h2>DESCRIPTION</h2>
<p><b>sand_filter_kernel</b> filters a list of genomic sequences, and produces a list of candidate pairs for more detailed alignment. It is not normally called by the user, but is invoked by <b>sand_filter_master(1)</b> for each sequential step of a distributed alignment workload.</p>
<p>If one sequence file is given, <b>sand_filter_kernel</b> will look for similarities between all sequences in that file. If given two files, it will look for similarities between sequences in the first file and the second file. The output is a list of candidate pairs, listing the name of the candidate sequences and a starting position for alignment.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -s <i>&lt;size&gt;</i></b></dt> 
<dd>Size of &quot;rectangle&quot; for filtering. You can determine the size dynamically by passing in d rather than a number.</dd> 
<dt><b> -r <i>&lt;file&gt;</i></b></dt> 
<dd>A meryl file of repeat mers to be ignored.</dd> 
<dt><b> -k <i>&lt;size&gt;</i></b></dt> 
<dd>The k-mer size to use in candidate selection (default is 22).</dd> 
<dt><b> -w <i>&lt;number&gt;</i></b></dt> 
<dd>The minimizer window size to use in candidate selection (default is 22).</dd> 
<dt><b> -o <i>&lt;filename&gt;</i></b></dt> 
<dd>The output file. Default is stdout.</dd> 
<dt><b> -d <i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debug messages for this subsystem. Try <b>-d all</b> to start.</dd> 
<dt><b> -v</b></dt> 
<dd>Show version string.</dd> 
<dt><b> -h</b></dt> 
<dd>Show help screen.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Users do not normally invoke <b>sand_filter_kernel</b> directly. Instead, options such as the k-mer size, minimizer window, and repeat file may be specified by the same arguments to <b>sand_filter_master(1)</b> instead. For example, to run a filter with a k-mer size of 20, window size of 24, and repeat file of mydata.repeats:</p>

<dl> 
 
<dd> <pre>% sand_filter_master -k 20 -w 24 -r mydata.repeats mydata.cfa mydata.cand</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>SAND User Manual</b></li> <li><b>sand_filter_master(1)</b> <b>sand_filter_kernel(1)</b> <b>sand_align_master(1)</b> <b>sand_align_kernel(1)</b> <b>sand_compress_reads(1)</b> <b>sand_uncompress_reads(1)</b> <b>work_queue_worker(1)</b>    </li>
</ul>
