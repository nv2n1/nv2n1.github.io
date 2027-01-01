---
title: "Bio::Search::Result::BlastResult(3)"
name: "bio-search-result-blastresult"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-blastresult/"
description: "Bio::Search::Result::BlastResult – Blast-specific subclass of Bio::Search::Result::GenericResult"
---

<p>Bio::Search::Result::BlastResult – Blast-specific subclass of Bio::Search::Result::GenericResult</p> <h2>SYNOPSIS</h2>
<pre><code>    # Working with iterations (PSI-BLAST results)
    $result-&gt;next_iteration();
    $result-&gt;num_iterations();
    $result-&gt;iteration();
    $result-&gt;iterations();</code></pre><p># See Bio::Search::Result::GenericResult for information about working with Results.</p><p># See Bio::Search::Iteration::IterationI # for details about working with iterations.</p><p># TODO: # * Show how to configure a SearchIO stream so that it generates # BlastResult objects.</p><h2>DESCRIPTION</h2>
<p>This object is a subclass of Bio::Search::Result::GenericResult and provides some operations that facilitate working with BLAST and PSI-BLAST results.</p>
<p>For general information about working with Results, see Bio::Search::Result::GenericResult.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Steve Chervitz</h2>
<p>Email sac@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Result::BlastResult-&gt;new();
 Function: Builds a new Bio::Search::Result::BlastResult object
 Returns : Bio::Search::Result::BlastResult
 Args    : See Bio::Search::Result::GenericResult();
           The following parameters are specific to BlastResult:
             -iterations  =&gt; array ref of Bio::Search::Iteration::IterationI objects
             -inclusion_threshold =&gt; e-value threshold for inclusion in the
                                     PSI-BLAST score matrix model (blastpgp)
</pre> <h3>hits</h3>
<pre> Title   : hits
 Usage   : my @hits = $result-&gt;hits
 Function: Returns the available hits for this Result
 Returns : Array of L&lt;Bio::Search::Hit::HitI&gt; objects
 Args    : none
 Note    : This method overrides L&lt;Bio::Search::Result::GenericResult::hits&gt; to
           take into account the possibility of multiple iterations, as occurs
           in PSI-BLAST reports.
           If there are multiple iterations, all 'new' hits for all iterations
           are returned. These are the hits that did not occur in a previous
           iteration.
           See Also: L&lt;Bio::Search::Result::GenericResult::hits&gt;
</pre> <h3>next_hit</h3>
<pre> Title   : next_hit
 Usage   : while( $hit = $result-&gt;next_hit()) { ... }
 Function: Returns the next available Hit object, representing potential
           matches between the query and various entities from the database.
 Returns : a Bio::Search::Hit::HitI object or undef if there are no more.
 Args    : none
 Note    : This method overrides L&lt;Bio::Search::Result::GenericResult::next_hit&gt;
           to take into account the possibility of multiple iterations, as
           occurs in PSI-BLAST reports.
           If there are multiple iterations, calling next_hit() traverses the
           all of the hits, old and new, for each iteration, calling next_hit()
           on each iteration.
           See Also: L&lt;Bio::Search::Iteration::GenericIteration::next_hit&gt;
</pre> <h3>num_hits</h3>
<pre> Title   : num_hits
 Usage   : my $hitcount= $result-&gt;num_hits
 Function: returns the number of hits for this query result
 Returns : integer
 Args    : none
 Note    : This method overrides L&lt;Bio::Search::Result::GenericResult::num_hits&gt;
           to take into account the possibility of multiple iterations, as
           occurs in PSI-BLAST reports.
           If there are multiple iterations, calling num_hits() returns the
           number of 'new' hits for each iteration. These are the hits that did
           not occur in a previous iteration.
           See Also: L&lt;Bio::Search::Result::GenericResult::num_hits&gt;
</pre> <h3>add_hit</h3>
<pre> Title   : add_hit
 Usage   : $report-&gt;add_hit($hit)
 Function: Adds a HitI to the stored list of hits
 Returns : Number of HitI currently stored
 Args    : Bio::Search::Hit::HitI
</pre> <h3>add_iteration</h3>
<pre> Title   : add_iteration
 Usage   : $report-&gt;add_iteration($iteration)
 Function: Adds a IterationI to the stored list of iterations
 Returns : Number of IterationI currently stored
 Args    : Bio::Search::Iteration::IterationI
</pre> <h3>next_iteration</h3>
<pre> Title   : next_iteration
 Usage   : while( $it = $result-&gt;next_iteration()) { ... }
 Function: Returns the next Iteration object, representing all hits
           found within a given PSI-Blast iteration.
 Returns : a Bio::Search::Iteration::IterationI object or undef if there are no more.
 Args    : none
</pre> <h3>iteration</h3>
<pre> Usage     : $iteration = $blast-&gt;iteration( $number );
 Purpose   : Get an IterationI object for the specified iteration
             in the search result (PSI-BLAST).
 Returns   : Bio::Search::Iteration::IterationI object
 Throws    : Bio::Root::NoSuchThing exception if $number is not within 
             range of the number of iterations in this report.
 Argument  : integer (optional, if not specified get the last iteration)
             First iteration = 1
</pre> <h3>num_iterations</h3>
<pre> Usage     : $num_iterations = $blast-&gt;num_iterations; 
 Purpose   : Get the number of iterations in the search result (PSI-BLAST).
 Returns   : Total number of iterations in the report
 Argument  : none (read-only)
</pre> <h3>number_of_iterations</h3>
<pre> Usage     : $num_iterations = $blast-&gt;number_of_iterations; 
 Purpose   : Get the number of iterations in the search result (PSI-BLAST).
 Returns   : Total number of iterations in the report
 Argument  : none (read-only)
 Note      : Alias of L&lt;num_iterations&gt;.
</pre> <h3>round</h3>
<pre> Usage     : $round = $blast-&gt;round( $number );
 Purpose   : Get an IterationI object for the specified iteration
             in the search result (PSI-BLAST).
 Returns   : Bio::Search::Iteration::IterationI object
 Throws    : Bio::Root::NoSuchThing exception if $number is not within 
             range of the number of iterations in this report.
 Argument  : integer (optional, if not specified get the last iteration)
             First iteration = 1
 Note      : Alias of L&lt;iteration&gt;.
</pre> <h3>iterations</h3>
<pre> Title   : iterations
 Usage   : my @iterations = $result-&gt;iterations
 Function: Returns the IterationI objects contained within this Result
 Returns : Array of L&lt;Bio::Search::Iteration::IterationI&gt; objects
 Args    : none
</pre> <h3>psiblast</h3>
<pre> Usage     : if( $blast-&gt;psiblast ) { ... }
 Purpose   : Set/get a boolean indicator whether or not the report 
             is a PSI-BLAST report.
 Returns   : 1 if PSI-BLAST, undef if not.
 Argument  : 1 (when setting)
</pre> <h3>no_hits_found</h3>
<pre> Usage     : $nohits = $blast-&gt;no_hits_found( $iteration_number );
 Purpose   : Get boolean indicator indicating whether or not any hits
             were present in the report.
             This is NOT the same as determining the number of hits via
             the hits() method, which will return zero hits if there were no
             hits in the report or if all hits were filtered out during the parse.
             Thus, this method can be used to distinguish these possibilities
             for hitless reports generated when filtering.
 Returns   : Boolean
 Argument  : (optional) integer indicating the iteration number (PSI-BLAST)
             If iteration number is not specified and this is a PSI-BLAST result,
             then this method will return true only if all iterations had
             no hits found.
</pre> <h3>set_no_hits_found</h3>
<pre> Usage     : $blast-&gt;set_no_hits_found( $iteration_number ); 
 Purpose   : Set boolean indicator indicating whether or not any hits
             were present in the report.
 Returns   : n/a
 Argument  : (optional) integer indicating the iteration number (PSI-BLAST)
</pre> <h3>_next_iteration_index</h3>
<pre> Title   : _next_iteration_index
 Usage   : private
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Iteration iterator to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
</pre> <h3>inclusion_threshold</h3>
<pre> Title   : inclusion_threshold
 Usage   : my $incl_thresh = $result-&gt;inclusion_threshold; (read-only)
 Function: Gets the e-value threshold for inclusion in the PSI-BLAST 
           score matrix model (blastpgp) that was used for generating the report
           being parsed.
 Returns : number (real) or undef if not a PSI-BLAST report.
 Args    : none
</pre>
