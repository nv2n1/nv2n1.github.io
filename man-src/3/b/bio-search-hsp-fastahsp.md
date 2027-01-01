---
title: "Bio::Search::HSP::FastaHSP(3)"
name: "bio-search-hsp-fastahsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-fastahsp/"
description: "Bio::Search::HSP::FastaHSP – HSP object for FASTA specific data"
---

<p>Bio::Search::HSP::FastaHSP – HSP object for FASTA specific data</p> <h2>SYNOPSIS</h2>
<pre><code>  # get a FastaHSP from a SearchIO stream
  my $in = Bio::SearchIO-&gt;new(-format =&gt; 'fasta', -file =&gt; 'filename.fasta');
  while( my $r = $in-&gt;next_result) {
      while( my $hit = $r-&gt;next_result ) {
           while( my $hsp = $hit-&gt;next_hsp ) {
              print "smith-waterman score (if available): ", 
                    $hsp-&gt;sw_score(),"\n";
           }
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Describe the object here</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::FastaHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::FastaHSP object 
 Returns : Bio::Search::HSP::FastaHSP
 Args    : -swscore =&gt; smith-waterman score
</pre> <h3>sw_score</h3>
<pre> Title   : sw_score
 Usage   : $obj-&gt;sw_score($newval)
 Function: Get/Set Smith-Waterman score
 Returns : value of sw_score
 Args    : newvalue (optional)
</pre> <h3>evalue2</h3>
<pre> Title   : evalue2
 Usage   : $obj-&gt;evalue2($newval)
 Function: Get/Set E2() expectation value
 Returns : value of evalue2
 Args    : newvalue (optional)
</pre>
