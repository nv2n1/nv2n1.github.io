---
title: "bp_seqcut(1)"
name: "bp_seqcut"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_seqcut/"
description: "bp_seqcut.pl – cut FASTA sequences with a given range"
---

<p>bp_seqcut.pl – cut FASTA sequences with a given range</p> <h2>USAGE</h2>
<pre> bp_seqcut.pl [options -h,-s,-e,-f,-w] &lt;FILES&gt;...
 bp_seqcut.pl [options -h,-f,-w] s-e &lt;FILES&gt;...
   -h this help message
   -s which residue to start cutting on
   -e which residue to finish cutting on
   -f format of the files, defaults to FASTA but you can specify anything supported by SeqIO from BioPerl
   -w hard wrap width, this might not be supported depending on which format you are using
</pre> <h2>Description</h2>
<p>A script to cut FASTA sequences with a given range `fastacut -s 1 -e 10 *.fasta` or `fastacut 1-10 *.fasta`. This is just a convenience wrapper around the Bio::SeqIO module. Useful if you wish to trim out a section of an alignment to build a profile of a specific region of sequence.</p> <h2>AUTHOR</h2>
<p><b>Matt Oates</b> - <i>Matt.Oates@bristol.ac.uk</i></p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>EDIT HISTORY</h2>
<p>2010-11-22 - Matt Oates First features added.</p> <h2>DEPENDENCY</h2>
<p><b>Getopt::Long</b> Used to parse command line options. <b>Pod::Usage</b> Used for usage and help output. <b>Bio::SeqIO</b> Used to cut up sequences and parse FASTA.</p>
