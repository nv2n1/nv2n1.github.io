---
title: "bp_split_seq(1)"
name: "bp_split_seq"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_split_seq/"
description: "bp_split_seq – splits a sequence into equal sized chunks with an optional overlapping range"
---

<p>bp_split_seq – splits a sequence into equal sized chunks with an optional <br/> overlapping range</p> <h2>SYNOPSIS</h2>
<pre><code>bp_split_seq -c 10000 [-o 1000] [-i] -f seq.in</code></pre><h2>DESCRIPTION</h2>
<p>The script will split sequences into chunks</p>
<p>Mandatory Options:</p>

<pre>  -c  Desired length of the resulting sequences.
  -f  Input file (must be FASTA format).
</pre>
<p>Special Options:</p>

<pre>  -o  Overlapping range between the resulting sequences.
  -i  Create an index file with the resulting sequence files. This is
      useful if you want to pass this list as input arguments into
      another programs (i.e. CLUSTAL, HMMER, etc.).
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS</h2>
<pre>  Ewan Birney E&lt;lt&gt;birney-at-ebi.ac.ukE&lt;gt&gt;
  Mauricio Herrera Cuadra E&lt;lt&gt;mauricio at intelligenomes.comE&lt;gt&gt;
  (some enhancements)
</pre>
