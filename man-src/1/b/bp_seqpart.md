---
title: "bp_seqpart(1)"
name: "bp_seqpart"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_seqpart/"
description: "bp_seqpart.pl – Takes one or more sequence files and splits them into a number of load balanced files."
---

<p>bp_seqpart.pl – Takes one or more sequence files and splits them into a number of load balanced files.</p> <h2>USAGE</h2>
<pre> bp_seqpart.pl -n &lt;NUM_PARTS&gt; [-h, -p &lt;PREFIX&gt;, -f &lt;FORMAT&gt;, -o &lt;OUT_DIR&gt;] &lt;FILES...&gt;
   -n number of files to create through partitioning
   -h this help message
   -p prefix for all FASTA file names output, files are of the form &lt;outdir&gt;/&lt;prefix&gt;#.&lt;format&gt;
   -f format of the files, defaults to FASTA but you can specify anything supported by SeqIO from BioPerl
   -o output directory where to dump the split sequence files
</pre> <h2>DESCRIPTION</h2>
<p>Script wrapping SeqIO that allows partitioning of multiple sequence files into near equal sized parts for later parallel processing. Even if you have 10 input files outputting to 10 files will balance the files to contain similar total length of sequence. ID's are ignored when deciding on how to balance each sequence.</p> <h2>AUTHOR</h2>
<p><b>Matt Oates</b> - <i>mattoates+support@gmail.com</i></p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>EDIT HISTORY</h2>
<p>2012-04-03 - Matt Oates 	First features added.</p> <h2>DEPENDANCY <b>Getopt::Long</b> Used to parse command line options. <b>Pod::Usage</b> Used for usage and help output. <b>Bio::SeqIO</b> Used to cut up sequences and parse FASTA.</h2>
