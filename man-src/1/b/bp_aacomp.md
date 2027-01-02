---
title: "bp_aacomp(1)"
name: "bp_aacomp"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_aacomp/"
description: "bp_aacomp – amino acid composition of protein sequences"
---

<p>bp_aacomp – amino acid composition of protein sequences</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_aacomp [-f/--format FORMAT] [-h/--help] filename
  or
  bp_aacomp [-f/--format FORMAT] &lt; filename
  or
  bp_aacomp [-f/--format FORMAT] -i filename</code></pre><h2>DESCRIPTION</h2>
<p>This scripts prints out the count of amino acids over all protein sequences from the input file.</p> <h2>OPTIONS</h2>
<p>The default sequence format is fasta.</p>
<p>The sequence input can be provided using any of the three methods:</p>
<dl> 
<dt>unnamed argument</dt> 
<dd> <pre>  bp_aacomp filename
    </pre> </dd> 
<dt>named argument</dt> 
<dd> <pre>  bp_aacomp -i filename
    </pre> </dd> 
<dt>standard input</dt> 
<dd> <pre>  bp_aacomp &lt; filename
    </pre> </dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>HISTORY</h2>
<p>Based on aacomp.c from an old version of EMBOSS</p>
