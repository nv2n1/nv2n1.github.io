---
title: "Bio::Search::Hit::HmmpfamHit(3)"
name: "bio-search-hit-hmmpfamhit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-hmmpfamhit/"
description: "Bio::Search::Hit::HmmpfamHit – A parser and hit object for hmmpfam hits"
---

<p>Bio::Search::Hit::HmmpfamHit – A parser and hit object for hmmpfam hits</p> <h2>SYNOPSIS</h2>
<pre><code>    # generally we use Bio::SearchIO to build these objects
    use Bio::SearchIO;
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer_pull',
                                                           -file   =&gt; 'result.hmmer');
    while (my $result = $in-&gt;next_result) {
                while (my $hit = $result-&gt;next_hit) {
                        print $hit-&gt;name, "\n";
                        print $hit-&gt;score, "\n";
                        print $hit-&gt;significance, "\n";
                        while (my $hsp = $hit-&gt;next_hsp) {
                                # process HSPI objects
                        }
                }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object implements a parser for hmmpfam hit output, a program in the HMMER package.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Search::Hit::HmmpfamHit-&gt;new();
 Function: Builds a new Bio::Search::Hit::HmmpfamHit object.
 Returns : Bio::Search::Hit::HmmpfamHit
 Args    : -chunk    =&gt; [Bio::Root::IO, $start, $end] (required if no -parent)
           -parent   =&gt; Bio::PullParserI object (required if no -chunk)
           -hit_data =&gt; array ref with [name description score significance
                                                num_hsps rank]
           where the array ref provided to -chunk contains an IO object
           for a filehandle to something representing the raw data of the
           hit, and $start and $end define the tell() position within the
           filehandle that the hit data starts and ends (optional; defaults
           to start and end of the entire thing described by the filehandle)
</pre> <h3>next_hsp</h3>
<pre> Title    : next_hsp
 Usage    : while( $hsp = $obj-&gt;next_hsp()) { ... }
 Function : Returns the next available High Scoring Pair
 Example  : 
 Returns  : L&lt;Bio::Search::HSP::HSPI&gt; object or null if finished
 Args     : none
</pre> <h3>next_domain</h3>
<pre> Title   : next_domain 
 Usage   : my $domain = $hit-&gt;next_domain();
 Function: An alias for L&lt;next_hsp()&gt;, this will return the next HSP
 Returns : L&lt;Bio::Search::HSP::HSPI&gt; object
 Args    : none
</pre> <h3>hsps</h3>
<pre> Usage     : $hit_object-&gt;hsps();
 Purpose   : Get a list containing all HSP objects.
 Example   : @hsps = $hit_object-&gt;hsps();
 Returns   : list of L&lt;Bio::Search::HSP::BlastHSP&gt; objects.
 Argument  : none
</pre> <h3>domains</h3>
<pre> Title   : domains
 Usage   : my @domains = $hit-&gt;domains();
 Function: An alias for L&lt;hsps()&gt;, this will return the full list of hsps
 Returns : array of L&lt;Bio::Search::HSP::HSPI&gt; objects
 Args    : none
</pre> <h3>hsp</h3>
<pre> Usage     : $hit_object-&gt;hsp( [string] );
 Purpose   : Get a single HSPI object for the present HitI object.
 Example   : $hspObj  = $hit_object-&gt;hsp;  # same as 'best'
           : $hspObj  = $hit_object-&gt;hsp('best');
           : $hspObj  = $hit_object-&gt;hsp('worst');
 Returns   : Object reference for a L&lt;Bio::Search::HSP::HSPI&gt; object.
 Argument  : String (or no argument).
           :   No argument (default) = highest scoring HSP (same as 'best').
           :   'best'  = highest scoring HSP.
           :   'worst' = lowest scoring HSP.
 Throws    : Exception if an unrecognized argument is used.
</pre>
<p>See Also : <b>hsps()</b>, num_hsps()</p> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Hit iterator to the beginning, so that
           next_hit() will subsequently return the first hit and so on.
 Returns : n/a
 Args    : none
</pre> <h3>strand</h3>
<pre> Usage     : $sbjct-&gt;strand( [seq_type] );
 Purpose   : Gets the strand(s) for the query, sbjct, or both sequences.
           : For hmmpfam, the answers are always 1 (forward strand).
 Example   : $qstrand = $sbjct-&gt;strand('query');
           : $sstrand = $sbjct-&gt;strand('hit');
           : ($qstrand, $sstrand) = $sbjct-&gt;strand();
 Returns   : scalar context: integer '1'
           : array context without args: list of two strings (1, 1)
           : Array context can be &quot;induced&quot; by providing an argument of 'list'
                   : or 'array'.
 Argument  : In scalar context: seq_type = 'query' or 'hit' or 'sbjct' (default
           : = 'query') ('sbjct' is synonymous with 'hit')
</pre> <h3>frac_aligned_query</h3>
<pre> Usage     : $hit_object-&gt;frac_aligned_query();
 Purpose   : Get the fraction of the query sequence which has been aligned
           : across all HSPs (not including intervals between non-overlapping
           : HSPs).
 Example   : $frac_alnq = $hit_object-&gt;frac_aligned_query();
 Returns   : undef (the length of query sequences is unknown in Hmmpfam reports)
 Argument  : none
</pre>
