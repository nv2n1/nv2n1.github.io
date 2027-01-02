---
title: "GO::IO::Blast(3)"
name: "go-io-blast"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-io-blast/"
description: "GO::IO::Blast – parses a blast report (must be a a blast that was performed on a seqdb that can with headers that can be mapped to go terms via the go database)"
---

<pre>  GO::IO::Blast     - Gene Ontology Blast Reports DEPRECATED
</pre>  <h2>DESCRIPTION</h2>
<p>parses a blast report (must be a a blast that was performed on a seqdb that can with headers that can be mapped to go terms via the go database)</p>
<p>takes the blast hits, and finds the corresponding GO terms (currently it requires the fasta to have &quot;genename:&quot; in header but we should make it configurable)</p>
<p>using the GO terms, a GO::Model::Graph is built, with the blast hits attached according to product&lt;-&gt;term links.</p>
<p>Any blast hit H that corresponds to a term T implicitly corresponds to all the terms above T in the DAG; eg a hit to a G-protein coupled receptor is implicitly a hit to a transmembrane receptor.</p>
<p>At every node, all the scores (including implicit scores from hits further down) are combined. Currently we are playing with this as the scording scheme:</p>
<p>log2( 2 ** score1 + 2 ** score2 +.... 2** scoreN)</p>
<p>Hits are only counted once at each node.</p>

<pre>  TODO - use bioperl to parse full report if required 
           (currently parses summary)
  TODO - configurable ways to go from fasta header to GO terms
  TODO - different scoring schemes
  TODO - result object
</pre>  <h2>FEEDBACK</h2>
<p>Email cjm@fruitfly.berkeley.edu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself</p>
