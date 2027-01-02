---
title: "TFBS::PatternGen::Gibbs(3)"
name: "tfbs-patterngen-gibbs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-patterngen-gibbs/"
description: "TFBS::PatternGen::Gibbs – a pattern factory that uses Chip Lawrences Gibbs program"
---

<p>TFBS::PatternGen::Gibbs – a pattern factory that uses Chip Lawrences Gibbs program</p> <h2>SYNOPSIS</h2>
<pre><code>    my $patterngen =
            TFBS::PatternGen::Gibbs-&gt;new(-seq_file=&gt;'sequences.fa',
                                         -binary =&gt; '/Programs/Gibbs-1.0/bin/Gibbs'
                                         -nr_hits =&gt; 24,
                                         -motif_length =&gt; [8, 9, 10],
                                         -additional_params =&gt; '-x -r -e');
    my $pfm = $patterngen-&gt;pattern(); # $pfm is now a TFBS::Matrix::PFM object</code></pre><h2>DESCRIPTION</h2>
<p>TFBS::PatternGen::Gibbs builds position frequency matrices using an advanced Gibbs sampling algorithm implemented in external <i>Gibbs</i> program by Chip Lawrence. The algorithm can produce multiple patterns from a single set of sequences.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $db = TFBS::PatternGen::Gibbs-&gt;new(%args);
 Function: the constructor for the TFBS::PatternGen::Gibbs object
 Returns : a TFBS::PatternGen::Gibbs object
 Args    : This method takes named arguments;
            you must specify one of the following three
            -seq_list     # a reference to an array of strings
                          #   and/or Bio::Seq objects
              # or
            -seq_stream   # A Bio::SeqIO object
              # or
            -seq_file     # the name of the fasta file containing
                          #   all the sequences
           Other arguments are:
            -binary       # a fully qualified path to Gibbs executable
                          #  OPTIONAL: default 'Gibbs'
            -nr_hits      # a presumed number of pattern occurrences in the
                          #   sequence set: it can be a single integer, e.g.
                          #   -nr_hits =&gt; 24 , or a reference to an array of
                          #   integers, e.g -nr_hits =&gt; [12, 24, 36]
            -motif_length # an expected length of motif in nucleotides:
                          #   it can be a single integer, e.g.
                          #   -motif_length =&gt; 8 , or a reference to an
                          #   array ofintegers, e.g -motif_length =&gt; [8..12]
            -additional_params  # a string containing additional
                                #   command-line switches for the
                                #   Gibbs program
</pre> <h3>pattern</h3> <h3>all_patterns</h3> <h3>patternSet</h3>
<p>The three methods listed above are used for the retrieval of patterns, and are common to all TFBS::PatternGen::* classes. Please see TFBS::PatternGen for details.</p>
