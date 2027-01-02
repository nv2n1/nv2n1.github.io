---
title: "Bio::Search::Result::HmmpfamResult(3)"
name: "bio-search-result-hmmpfamresult"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-hmmpfamresult/"
description: "Bio::Search::Result::HmmpfamResult – A parser and result object for hmmpfam results"
---

<p>Bio::Search::Result::HmmpfamResult – A parser and result object for hmmpfam <br/> results</p> <h2>SYNOPSIS</h2>
<pre><code>    # generally we use Bio::SearchIO to build these objects
    use Bio::SearchIO;
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer_pull',
                                                           -file   =&gt; 'result.hmmer');
    while (my $result = $in-&gt;next_result) {
                print $result-&gt;query_name, " ", $result-&gt;algorithm, " ", $result-&gt;num_hits(), " hits\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object implements a parser for hmmpfam result output, a program in the HMMER package.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::Result::hmmpfam-&gt;new();
 Function: Builds a new Bio::SearchIO::Result::hmmpfam object 
 Returns : Bio::SearchIO::Result::hmmpfam
 Args    : -chunk  =&gt; [Bio::Root::IO, $start, $end] (required if no -parent)
           -parent =&gt; Bio::PullParserI object (required if no -chunk)
           -parameters =&gt; hash ref of search parameters (key =&gt; value), optional
           -statistics =&gt; hash ref of search statistics (key =&gt; value), optional
                   where the array ref provided to -chunk contains an IO object
           for a filehandle to something representing the raw data of the
           result, and $start and $end define the tell() position within the
           filehandle that the result data starts and ends (optional; defaults
           to start and end of the entire thing described by the filehandle)
</pre> <h3>next_hit</h3>
<pre> Title   : next_hit
 Usage   : while( $hit = $result-&gt;next_hit()) { ... }
 Function: Returns the next available Hit object, representing potential
           matches between the query and various entities from the database.
 Returns : a Bio::Search::Hit::HitI object or undef if there are no more.
 Args    : none
</pre> <h3>next_model</h3>
<pre> Title   : next_model
 Usage   : my $domain = $result-&gt;next_model
 Function: Returns the next domain - this is an alias for next_hit()
 Returns : L&lt;Bio::Search::Hit::HitI&gt; object
 Args    : none
</pre> <h3>hits</h3>
<pre> Title   : hits
 Usage   : my @hits = $result-&gt;hits
 Function: Returns the HitI objects contained within this Result
 Returns : Array of Bio::Search::Hit::HitI objects
 Args    : none
</pre>
<p>See Also: Bio::Search::Hit::HitI</p> <h3>models</h3>
<pre> Title   : models
 Usage   : my @domains = $result-&gt;models;
 Function: Returns the list of HMM models seen - this is an alias for hits()
 Returns : Array of L&lt;Bio::Search::Hit::HitI&gt; objects
 Args    : none
</pre> <h3>sort_hits</h3>
<pre> Title          : sort_hits
 Usage          : $result-&gt;sort_hits('&lt;score')
 Function       : Sorts the hits so that they come out in the desired order when
              hits() or next_hit() is called.
 Returns        : n/a
 Args           : A coderef for the sort function. See the documentation on the Perl
              sort() function for guidelines on writing sort functions.
                          You will be sorting array references, not HitI objects. The
                          references contain name as element 0, description as element 1,
                          score as element 2, significance as element 3 and number of hsps
                          as element 4.
                          By default the sort order is ascending significance value (ie.
                          most significant hits first).
 Note           : To access the special variables $a and $b used by the Perl sort()
              function the user function must access
                          Bio::Search::Result::HmmpfamResult namespace. 
              For example, use : 
              $result-&gt;sort_hits(
                                sub{$Bio::Search::Result::HmmpfamResult::a-&gt;[2]
                                                         &lt;=&gt; 
                                        $Bio::Search::Result::HmmpfamResult::b-&gt;[2]});
              NOT $result-&gt;sort_hits($a-&gt;[2] &lt;=&gt; $b-&gt;[2]);
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Hit iterator to the beginning, so that
           next_hit() will subsequently return the first hit and so on.
 Returns : n/a
 Args    : none
</pre>
