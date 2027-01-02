---
title: "TFBS::PatternGen::MEME(3)"
name: "tfbs-patterngen-meme"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-patterngen-meme/"
description: "TFBS::PatternGen::MEME – a pattern factory that uses the MEME program"
---

<p>TFBS::PatternGen::MEME – a pattern factory that uses the MEME program</p> <h2>SYNOPSIS</h2>
<pre><code>    my $patterngen =
            TFBS::PatternGen::MEME-&gt;new(-seq_file=&gt;'sequences.fa',
                                            -binary =&gt; 'meme'
    my $pfm = $patterngen-&gt;pattern(); # $pfm is now a TFBS::Matrix::PFM object</code></pre><h2>DESCRIPTION</h2>
<p>TFBS::PatternGen::MEME builds position frequency matrices using an external program MEME written by Bailey and Elkan. For information and source code of MEME see</p>
<p>http://www.sdsc.edu/MEME</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Wynand Alkema</h2>
<p>Wynand Alkema &lt;Wynand.Alkema@cgb.ki.se&gt;</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $pattrengen = TFBS::PatternGen::MEME-&gt;new(%args);
 Function: the constructor for the TFBS::PatternGen::MEME object
 Returns : a TFBS::PatternGen::MEME object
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
            -binary       # a fully qualified path to the 'meme' executable
                          #  OPTIONAL: default 'meme'
            -additional_params  # a string containing additional
                                #   command-line switches for the
                                #   meme program
</pre> <h3>pattern</h3> <h3>all_patterns</h3> <h3>patternSet</h3>
<p>The three methods listed above are used for the retrieval of patterns, and are common to all TFBS::PatternGen::* classes. Please see TFBS::PatternGen for details.</p>
