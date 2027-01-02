---
title: "makeflow_blast(1)"
name: "makeflow_blast"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_blast/"
description: "makeflow_blast – Generate a Makeflow to parallelize and distribute blastall jobs"
---

<p><b>makeflow_blast</b> - Generate a Makeflow to parallelize and distribute blastall jobs</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_blast query_granularity character_granularity [blast_options]</code></pre><h2>DESCRIPTION</h2>
<p><b>makeflow_blast</b> is a script to generate <b>makeflow()</b> workflows to execute blastall jobs. Essentially, the script uses query_granularity (the maximum number of sequences per fasta file split) and character_granularity (the maximum number of characters per fasta file split) to determine how to break up the input fasta file. It then creates a makeflow that will execute a blastall with the desired parameters on each part and concatenate the results into the desired output file. For simplicity, all of the arguments following query_granularity and character_granularity are passed through as the options to blastall</p>
<p><b>makeflow_blast</b> executes a small test BLAST job with the user provided parameters in order to be sure that the given parameters are sane. It then calculates the number of parts the provided fasta input file will require, prints a makeflow rule to generate those parts using <b>split_fasta()</b>, and enumerates makeflow rules to execute blastall with the given parameters on each part. Subsequent rules to condense and clean the intermediate input and output are then produced.</p>
<p><b>makeflow_blast</b> expects a blastall in the path, and should be used from the directory containing the input files and databases. For distribution convenience, it is required that the files constituting a given BLAST database must be stored in a folder with the same name as that database.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -i <i>&lt;input&gt;</i></b></dt> 
<dd>Specifiy the input fasta file for querying the BLAST database</dd> 
<dt><b> -o <i>&lt;output&gt;</i></b></dt> 
<dd>Specify the output file for final results</dd> 
<dt><b> -d <i>&lt;databse&gt;</i></b></dt> 
<dd>Specify the BLAST database to be queried   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
  <h2>EXAMPLES</h2>
<p>To generate a makeflow to run blastall -p blastn on smallpks.fa and testdb, splitting smallpks.fa every 500 sequences or 10000 characters and placing the blast output into test.txt do:</p>
<dl> 
 
<dd> <pre>python makeflow_blast 500 10000 -i smallpks.fa -o test -d testdb/testdb -p blastn &gt; Makeflow</pre> </dd>
</dl>
<p>You can then execute this workflow in a variety of distributed and parallel environments using the makeflow command.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
