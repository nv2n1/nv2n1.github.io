---
title: "TFBS::PatternGen::SimplePFM(3)"
name: "tfbs-patterngen-simplepfm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-patterngen-simplepfm/"
description: "TFBS::PatternGen::SimplePFM – a simple position frequency matrix factory"
---

<p>TFBS::PatternGen::SimplePFM – a simple position frequency matrix factory</p> <h2>SYNOPSIS</h2>
<pre><code>    my @sequences = qw( AAGCCT AGGCAT AAGCCT
                        AAGCCT AGGCAT AGGCCT
                        AGGCAT AGGTTT AGGCAT
                        AGGCCT AGGCCT );
    my $patterngen =
            TFBS::PatternGen::SimplePFM-&gt;new(-seq_list=&gt;\@sequences);
  
    my $pfm = $patterngen-&gt;pattern(); # $pfm is now a TFBS::Matrix::PFM object</code></pre><h2>DESCRIPTION</h2>
<p>TFBS::PatternGen::SimplePFM generates a position frequency matrix from a set of nucleotide sequences of equal length, The sequences can be passed either as strings, as Bio::Seq objects or as a fasta file.</p>
<p>This pattern generator always creates only one pattern from a given set of sequences.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $db = TFBS::PatternGen::SimplePFM-&gt;new(%args);
 Function: the constructor for the TFBS::PatternGen::SimplePFM
            object
 Returns : a TFBS::PatternGen::SimplePFM obkect
 Args    : This method takes named arguments;
            you must specify one of the following
            -seq_list     # a reference to an array of strings
                          # and/or Bio::Seq objects
              # or
            -seq_stream   # A Bio::SeqIO object
              # or
            -seq_file     # the name of the fasta file containing
                          # all the sequences
</pre> <h3>pattern</h3> <h3>all_patterns</h3> <h3>patternSet</h3>
<p>The three above methods are used fro the retrieval of patterns, and are common to all TFBS::PatternGen::* classes. Please see TFBS::PatternGen for details.</p>
