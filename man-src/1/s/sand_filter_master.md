---
title: "sand_filter_master(1)"
name: "sand_filter_master"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sand_filter_master/"
description: "sand_filter_master – filter sequences for alignment in parallel"
---

<p><b>sand_filter_master</b> - filter sequences for alignment in parallel</p>
 <h2>SYNOPSIS</h2>
<pre><code>sand_filter_master [options] sequences.cfa candidates.cand</code></pre><h2>DESCRIPTION</h2>
<p><b>sand_filter_master</b> is the first step in the SAND assembler. It reads in a body of sequences, and uses a linear-time algorithm to produce a list of candidate sequences to be aligned in detail by <b>sand_align_master(1)</b>.</p>
<p>This program uses the Work Queue system to distributed tasks among processors. After starting <b>sand_filter_master</b>, you must start a number of <b>work_queue_worker(1)</b> processes on remote machines. The workers will then connect back to the master process and begin executing tasks. The actual filtering is performed by <b>sand_filter_kernel(1)</b> on each machine.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -p <i>&lt;port&gt;</i></b></dt> 
<dd>Port number for queue master to listen on. (default: 9123)</dd> 
<dt><b> -s <i>&lt;size&gt;</i></b></dt> 
<dd>Number of sequences in each filtering task. (default: 1000)</dd> 
<dt><b> -r <i>&lt;file&gt;</i></b></dt> 
<dd>A meryl file of repeat mers to be filtered out.</dd> 
<dt><b> -R <i>&lt;n&gt;</i></b></dt> 
<dd>Automatically retry failed jobs up to n times. (default: 100)</dd> 
<dt><b> -k <i>&lt;size&gt;</i></b></dt> 
<dd>The k-mer size to use in candidate selection (default is 22).</dd> 
<dt><b> -w <i>&lt;size&gt;</i></b></dt> 
<dd>The minimizer window size. (default is 22).</dd> 
<dt><b> -u</b></dt> 
<dd>If set, do not unlink temporary binary output files.</dd> 
<dt><b> -c <i>&lt;file&gt;</i></b></dt> 
<dd>Checkpoint filename; will be created if necessary.</dd> 
<dt><b> -d <i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem. (Try <b>-d all</b> to start.)</dd> 
<dt><b> -F <i>&lt;number&gt;</i></b></dt> 
<dd>Work Queue fast abort multiplier. (default is 10.)</dd> 
<dt><b> -Z <i>&lt;file&gt;</i></b></dt> 
<dd>Select port at random and write it out to this file.</dd> 
<dt><b> -o <i>&lt;file&gt;</i></b></dt> 
<dd>Send debugging to this file.</dd> 
<dt><b> -v</b></dt> 
<dd>Show version string</dd> 
<dt><b> -h</b></dt> 
<dd>Show this help screen   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>If you begin with a FASTA formatted file of reads, used <b>sand_compress_reads(1)</b> to produce a compressed FASTA (cfa) file. To run filtering sequentially, start a single <b>work_queue_worker(1)</b> process in the background. Then, invoke <b>sand_filter_master</b>.</p>

<dl> 
 
<dd> <pre>% sand_compress_reads mydata.fasta mydata.cfa
% work_queue_worker localhost 9123 &amp;
% sand_filter_master mydata.cfa mydata.cand</pre> </dd>
</dl>
<p>To speed up the process, run more <b>work_queue_worker(1)</b> processes on other machines, or use <b>condor_submit_workers(1)</b> or <b>uge_submit_workers(1)</b> to start hundreds of workers in your local batch system.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>SAND User Manual</b></li> <li><b>sand_filter_master(1)</b> <b>sand_filter_kernel(1)</b> <b>sand_align_master(1)</b> <b>sand_align_kernel(1)</b> <b>sand_compress_reads(1)</b> <b>sand_uncompress_reads(1)</b> <b>work_queue_worker(1)</b>    </li>
</ul>
