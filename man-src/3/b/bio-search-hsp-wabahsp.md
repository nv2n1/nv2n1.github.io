---
title: "Bio::Search::HSP::WABAHSP(3)"
name: "bio-search-hsp-wabahsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-wabahsp/"
description: "Bio::Search::HSP::WABAHSP – HSP object suitable for describing WABA alignments"
---

<p>Bio::Search::HSP::WABAHSP – HSP object suitable for describing WABA alignments</p> <h2>SYNOPSIS</h2>
<pre><code># use this object as you would a GenericHSP # a few other methods have been added including state</code></pre><h2>DESCRIPTION</h2>
<p>This object implements a few of the extra methods such as hmmstate_string which returns the HMM state representation for the WABA alignment. We also must implement a method to calculate homology_string since it is not returned by the algorithm in the machine readable format.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::WABAHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::WABAHSP object 
 Returns : Bio::Search::HSP::WABAHSP
 Args    : -hmmstate_seq =&gt; the string representing the state output from WABA
</pre> <h3>hmmstate_string</h3>
<pre> Title   : hmmstate_string
 Usage   : my $hmmseq = $wabahsp-&gt;hmmstate_string();
 Function: Get/Set the WABA HMM stateseq
 Returns : string
 Args    : [optional] string
</pre> <h3>homology_string</h3>
<pre> Title   : homolgy_string
 Usage   : my $homology_str = $hsp-&gt;homology_string();
 Function: Homology string must be calculated for a WABA HSP so we can do
           so here and cache the result so it is only done once
 Returns : string
 Args    : none
</pre>
