---
title: "Bio::Search::HSP::PSLHSP(3)"
name: "bio-search-hsp-pslhsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-pslhsp/"
description: "Bio::Search::HSP::PSLHSP – A HSP for PSL output"
---

<p>Bio::Search::HSP::PSLHSP – A HSP for PSL output</p> <h2>SYNOPSIS</h2>
<pre><code>  # get a PSLHSP somehow (SearchIO::psl)</code></pre><h2>DESCRIPTION</h2>
<p>This is a HSP for PSL output so we can handle seq_inds differently.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::PSLHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::PSLHSP object 
 Returns : an instance of Bio::Search::HSP::PSLHSP
 Args    : -gapblocks =&gt; arrayref of gap locations which are [start,length]
                         of gaps
</pre> <h3>gap_blocks</h3>
<pre> Title   : gap_blocks
 Usage   : $obj-&gt;gap_blocks($seqtype,$blocks)
 Function: Get/Set the gap blocks
 Returns : value of gap_blocks (a scalar)
 Args    : sequence type - 'query' or 'hit'
           blocks - arrayref of block start,length
</pre> <h3>mismatches</h3>
<pre> Title   : mismatches
 Usage   : $obj-&gt;mismatches($newval)
 Function: Get/Set the number of mismatches
 Returns : value of mismatches (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
