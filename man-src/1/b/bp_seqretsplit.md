---
title: "bp_seqretsplit(1)"
name: "bp_seqretsplit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_seqretsplit/"
description: "bp_seqretsplit – split a sequence (or stream) into a single file per sequence"
---

<p>bp_seqretsplit – split a sequence (or stream) into a single file per sequence</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_seqretsplit file1 file2 .. 
  # or
  bp_seqretsplit &lt; file1</code></pre><h2>DESCRIPTION</h2>
<p>The script will split all sequences from fasta file(s) (or stdin) to individual files. The filename is the sequence ID (everything before the 1st whitespace in a FASTA header). Currently it doesn't check to see that it isn't overwriting an existing file so IDs should be unique</p>
<p>This is inspired by EMBOSS seqretsplit tool.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
    http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>
<p>https://github.com/bioperl/bioperl-live/issues</p> <h2>AUTHOR</h2>
<p>Jason Stajich &lt;jason_AT_bioperl_DOT_org&gt;</p>
