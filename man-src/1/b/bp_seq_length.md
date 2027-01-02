---
title: "bp_seq_length(1)"
name: "bp_seq_length"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_seq_length/"
description: "bp_seq_length.pl – lists the number of bases and number of sequences in specified sequence database files"
---

<p>bp_seq_length.pl – lists the number of bases and number of sequences in specified sequence database files</p> <h2>SYNOPSIS</h2>
<pre><code>bp_seq_length.pl *.fa</code></pre><h2>DESCRIPTION</h2>
<p>bp_seq_length.pl will report the total number of residues and total number of individual sequences contained within a specified sequence database file.</p> <h2>OPTIONS</h2>
<pre> -f/--format          - Specify the database format ('fasta' is default).
                        This script uses SeqIO and as such formats are 
                        limited to those which SeqIO system supports.
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Jason Stajich &lt;jason@bioperl.org&gt;</p>
