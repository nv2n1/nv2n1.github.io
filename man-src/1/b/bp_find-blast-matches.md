---
title: "bp_find-blast-matches(1)"
name: "bp_find-blast-matches"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_find-blast-matches/"
description: "bp_find-blast-matches.pl – extract DNA sequences based on BLAST hits"
---

<p>bp_find-blast-matches.pl – extract DNA sequences based on BLAST hits</p> <h2>SYNOPSIS</h2>
<pre><code>bp_find-blast-matches.pl [-h -e -p -5 -n -o -3 -header] -blast &lt;BLAST_FILE&gt; -fasta &lt;FASTA_FILE&gt;</code></pre><h2>OPTIONS</h2> <h3>Mandatory:</h3>
<dl> 
<dt><b>-blast</b></dt> 
<dd>BLAST output file to read from. The alignment should use the file specified by '-fasta' option ideally</dd> 
<dt><b>-fasta</b></dt> 
<dd>FASTA file to read from. This is where the sequence will be extracted from</dd>
</dl> <h3>Optional:</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Displays this help message</dd> 
<dt><b>-e</b></dt> 
<dd>Maximum e-value for matches (0.01 by default)</dd> 
<dt><b>-p</b></dt> 
<dd>Number of base pairs of 5' region to be included with the sequence</dd> 
<dt><b>-5</b></dt> 
<dd>Number of base pairs of 5' region only, excluding the regular sequence</dd> 
<dt><b>-3</b></dt> 
<dd>Number of base pairs of 3' region only, excluding the regular sequence</dd> 
<dt><b>-n</b></dt> 
<dd>Number of top hits to display, starting with the best hit</dd> 
<dt><b>-o</b></dt> 
<dd>Exact match to display (this option can't be used in conjunction with '-n'</dd> 
<dt><b>-header</b></dt> 
<dd>The FASTA header to display instead of the default</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This script takes a BLAST output file and a FASTA file as arguments, given after the '-blast' and '-fasta' options respectively. The BLAST output file should have been generated with your sequence of interest and the FASTA file supplied as an argument. Example: find-blast-matches.pl -blast BLAST_FILE -fasta FASTA_FILE</p>
<p>It parses through the BLAST file to check for high quality matches, which are then searched for in the FASTA file. The sequence may vary from you candidate sequence, hence the BLAST search prior.</p>
<p>The sequence from the FASTA file is then displayed to STDOUT. Optional arguments can be used, such as to extract the 5' or 3' region.</p> <h2>AUTHOR</h2>
<p>Gabriel Abud - &lt;gabriel.jabud-at-gmail.com&gt;</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>EDIT HISTORY</h2>
<p>2014-08-04 - Gabriel Abud <br/> First features added</p> <h2>DEPENDANCIES</h2>
<p>Getopt::long, Pod::Usage, Bio::SearchIO, Bio::Seq, Bio::SeqIO, File::Basename</p>
