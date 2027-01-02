---
title: "Bio::Search::HSP::HmmpfamHSP(3)"
name: "bio-search-hsp-hmmpfamhsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-hmmpfamhsp/"
description: "Bio::Search::HSP::HmmpfamHSP – A parser and HSP object for hmmpfam hsps"
---

<p>Bio::Search::HSP::HmmpfamHSP – A parser and HSP object for hmmpfam hsps</p> <h2>SYNOPSIS</h2>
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
<p>This object implements a parser for hmmpfam hsp output, a program in the HMMER package.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Search::HSP::HmmpfamHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::HmmpfamHSP object.
 Returns : Bio::Search::HSP::HmmpfamHSP
 Args    : -chunk  =&gt; [Bio::Root::IO, $start, $end] (required if no -parent)
           -parent =&gt; Bio::PullParserI object (required if no -chunk)
           -hsp_data =&gt; array ref with [rank query_start query_end hit_start
                                                                                hit_end score evalue]
           where the array ref provided to -chunk contains an IO object
           for a filehandle to something representing the raw data of the
           hsp, and $start and $end define the tell() position within the
           filehandle that the hsp data starts and ends (optional; defaults
           to start and end of the entire thing described by the filehandle)
</pre> <h3>query</h3>
<pre> Title   : query
 Usage   : my $query = $hsp-&gt;query
 Function: Returns a SeqFeature representing the query in the HSP
 Returns : L&lt;Bio::SeqFeature::Similarity&gt;
 Args    : none
</pre> <h3>hit</h3>
<pre> Title   : hit
 Usage   : my $hit = $hsp-&gt;hit
 Function: Returns a SeqFeature representing the hit in the HSP
 Returns : L&lt;Bio::SeqFeature::Similarity&gt;
 Args    : [optional] new value to set
</pre> <h3>gaps</h3>
<pre> Title    : gaps
 Usage    : my $gaps = $hsp-&gt;gaps( ['query'|'hit'|'total'] );
 Function : Get the number of gaps in the query, hit, or total alignment.
 Returns  : Integer, number of gaps or 0 if none
 Args     : 'query' = num conserved / length of query seq (without gaps)
            'hit'   = num conserved / length of hit seq (without gaps)
            'total' = num conserved / length of alignment (with gaps)
            default = 'total'
</pre> <h3>pvalue</h3>
<pre> Title   : pvalue
 Usage   : my $pvalue = $hsp-&gt;pvalue();
 Function: Returns the P-value for this HSP
 Returns : undef (Hmmpfam reports do not have p-values)
 Args    : none
</pre>
