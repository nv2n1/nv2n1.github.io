---
title: "split_fasta(1)"
name: "split_fasta"
section: "1"
letter: "s"
url: "/docs/linux/man/1-split_fasta/"
description: "split_fasta – Split a fasta file according to sequence and character counts"
---

<p><b>split_fasta</b> - Split a fasta file according to sequence and character counts</p>
 <h2>SYNOPSIS</h2>
<pre><code>split_fasta query_granularity character_granularity fasta_file</code></pre><h2>DESCRIPTION</h2>
<p><b>split_fasta</b> is a simple script to split a fasta file according to user provided parameters. The script iterates over the given file, generating a new sub_file called input.i each time the contents of the previous file (input.(i-1)) exceed the number of queries given by query_granularity or the number of characters given by character_granularity.</p>
 
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
  <h2>EXAMPLES</h2>
<p>To split a fasta file smallpks.fa into pieces no larger than 500 queries and with no piece receiving additional sequences if it exceeds 10000 characters we would do:</p>
<dl> 
 
<dd> <pre>python split_fasta 500 10000 smallpks.fa</pre> </dd>
</dl>
<p>This would generate files input.0, input.1, ..., input.N where N is the number of appropriately constrained files necessary to contain all sequences in smallpks.fa.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
