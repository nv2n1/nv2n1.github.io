---
title: "Bio::SearchIO::hmmer(3)"
name: "bio-searchio-hmmer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-hmmer/"
description: "Bio::SearchIO::hmmer – A parser for HMMER2 and HMMER3 output (hmmscan, hmmsearch, hmmpfam)"
---

<p>Bio::SearchIO::hmmer – A parser for HMMER2 and HMMER3 output (hmmscan, hmmsearch, hmmpfam)</p> <h2>SYNOPSIS</h2>
<pre><code>    # do not use this class directly it is available through Bio::SearchIO
    use Bio::SearchIO;
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer',
                               -file   =&gt; 't/data/L77119.hmmer');
    while( my $result = $in-&gt;next_result ) {
        # this is a Bio::Search::Result::HMMERResult object
        print $result-&gt;query_name(), " for HMM ", $result-&gt;hmm_name(), "\n";
        while( my $hit = $result-&gt;next_hit ) {
            print $hit-&gt;name(), "\n";
            while( my $hsp = $hit-&gt;next_hsp ) {
                print "length is ", $hsp-&gt;length(), "\n";
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object implements a parser for HMMER output. It works with both HMMER2 and HMMER3</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Kai Blin</h2>
<p>Email kai.blin-at-biotech.uni-tuebingen.de</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>
