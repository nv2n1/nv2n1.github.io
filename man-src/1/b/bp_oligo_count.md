---
title: "bp_oligo_count(1)"
name: "bp_oligo_count"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_oligo_count/"
description: "bp_oligo_count – oligo count and frequency"
---

<p>bp_oligo_count – oligo count and frequency</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage:  bp_oligo_count [-h/--help] [-l/--length OLIGOLENGTH]
          [-f/--format SEQFORMAT] [-i/--in/-s/--sequence SEQFILE]
          [-o/--out OUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>This scripts counts occurrence and frequency for all oligonucleotides of given length.</p>
<p>It can be used to determine what primers are useful for frequent priming of nucleic acid for random labeling.</p>
<p>Note that this script could be run by utilizing the compseq program which is part of EMBOSS.</p> <h2>OPTIONS</h2>
<p>The default sequence format is fasta. If no outfile is given, the results will be printed to standard out. All other options can entered interactively.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Charles C. Kim</h2>
<p>Email cckim@stanford.edu</p> <h2>HISTORY</h2>
<p>Written July 2, 2001</p>
<p>Submitted to bioperl scripts project 2001/08/06</p>
<p>&gt;&gt; 100 x speed optimization by Heikki Lehvaslaiho</p>
