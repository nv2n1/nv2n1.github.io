---
title: "Bio::Search::Hit::BlastPullHit(3)"
name: "bio-search-hit-blastpullhit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-blastpullhit/"
description: "Bio::Search::Hit::BlastPullHit – A parser and hit object for BLASTN hits"
---

<p>Bio::Search::Hit::BlastPullHit – A parser and hit object for BLASTN hits</p> <h2>SYNOPSIS</h2>
<pre><code>    # generally we use Bio::SearchIO to build these objects
    use Bio::SearchIO;
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'blast_pull',
                                                           -file   =&gt; 'result.blast');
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
<p>This object implements a parser for BLASTN hit output.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email bix@sendu.me.uk</p> <h2>CONTRIBUTORS</h2>
<p>Additional contributors names and emails here</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Hit::BlastNHit-&gt;new();
 Function: Builds a new Bio::Search::Hit::BlastNHit object.
 Returns : Bio::Search::Hit::BlastNHit
 Args    : -chunk    =&gt; [Bio::Root::IO, $start, $end] (required if no -parent)
           -parent   =&gt; Bio::PullParserI object (required if no -chunk)
           -hit_data =&gt; array ref with [name description score significance]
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
</pre> <h3>hsps</h3>
<pre> Usage     : $hit_object-&gt;hsps();
 Purpose   : Get a list containing all HSP objects.
 Example   : @hsps = $hit_object-&gt;hsps();
 Returns   : list of L&lt;Bio::Search::HSP::BlastHSP&gt; objects.
 Argument  : none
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
 Function: Allow one to reset the HSP iterator to the beginning, so that
           next_hsp() will subsequently return the first hsp and so on.
 Returns : n/a
 Args    : none
</pre>
