---
title: "bp_mutate(1)"
name: "bp_mutate"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_mutate/"
description: "bp_mutate.pl – randomly mutagenize a single protein or DNA sequence"
---

<p>bp_mutate.pl – randomly mutagenize a single protein or DNA sequence</p> <h2>SYNOPSIS</h2>
<pre><code>  ./bp_mutate.pl -p 25 -i test.fa -n 5 -f swiss -o muts.swiss
  #or
  ./bp_mutate.pl --percent=25 --input=test.fa --number=5 -output=x.fa</code></pre><h2>DESCRIPTION</h2>
<p>Randomly mutagenize a single protein or DNA sequence one or more times. Specify percentage mutated and number of resulting mutant sequences. Print mutagenized sequences to STDOUT or write to an output file.</p>

<pre>  -h|--help    Help
  -p|--percent Percent mutagenized
  -n|--number  Number of mutant sequences created
  -o|--output  Output file (optional)
  -f|--format  Output format (default: fasta)
  -i|--input   Input file
</pre> <h2>FEEDBACK</h2>
<p>User feedback is an integral part of the evolution of this and other Bioperl scripts. Send your comments and suggestions to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Brian Osborne, bosborne at alum.mit.edu</p>
