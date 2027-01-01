---
title: "Bio::Search::Result::INFERNALResult(3)"
name: "bio-search-result-infernalresult"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-infernalresult/"
description: "Bio::Search::Result::INFERNALResult – A Result object for INFERNAL results"
---

<p>Bio::Search::Result::INFERNALResult – A Result object for INFERNAL results</p> <h2>SYNOPSIS</h2>
<pre><code>    # typically one gets Results from a SearchIO stream
    use Bio::SearchIO;
    my $io = Bio::SearchIO-&gt;new(-format =&gt; 'infernal',
                                -file   =&gt; 't/data/cmsearch_output.txt');
    while( my $result = $io-&gt;next_result ) {
        while( my $hit = $result-&gt;next_hit ) {
          print join(" ", $result-&gt;query_name, $result-&gt;algorithm, $result-&gt;num_hits), "\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object is a specialization of Bio::Search::Result::GenericResult. There is one extra method called cm_name.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre>  <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Result::INFERNALResult-&gt;new();
 Function: Builds a new Bio::Search::Result::INFERNALResult object
 Returns : Bio::Search::Result::INFERNALResult
 Args    : -cm_name    =&gt; string, name of covariance model (CM) file.
           plus Bio::Search::Result::GenericResult parameters
</pre> <h3>cm_name</h3>
<pre> Title   : cm_name
 Usage   : $obj-&gt;cm_name($newvalue)
 Function: Get/Set value of the covariance model file name (cm_name)
 Returns : value of cm_name
 Args    : newvalue (optional)
</pre>
