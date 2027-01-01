---
title: "Bio::Search::Hit::BlastHit(3)"
name: "bio-search-hit-blasthit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-blasthit/"
description: "Bio::Search::Hit::BlastHit – Blast-specific subclass of Bio::Search::Hit::GenericHit"
---

<p>Bio::Search::Hit::BlastHit – Blast-specific subclass of Bio::Search::Hit::GenericHit</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::Hit::BlastHit;
    my $hit = Bio::Search::Hit::BlastHit-&gt;new(-algorithm =&gt; 'blastp');</code></pre><p># See Bio::Search::Hit::GenericHit for information about working with Hits.</p><p># TODO: Describe how to configure a SearchIO stream so that it generates # GenericHit objects.</p><h2>DESCRIPTION</h2>
<p>This object is a subclass of Bio::Search::Hit::GenericHit and provides some operations that facilitate working with BLAST and PSI-BLAST Hits.</p>
<p>For general information about working with Hits, see Bio::Search::Hit::GenericHit.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich and Steve Chervitz</h2>
<p>Email jason@bioperl.org Email sac@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Hit::GenericHit-&gt;new();
 Function: Builds a new Bio::Search::Hit::GenericHit object 
 Returns : Bio::Search::Hit::GenericHit
 Args    : See Bio::Search::Hit::GenericHit() for other args.
           Here are the BLAST-specific args that can be used when
           creating BlastHit objects:
           -iteration    =&gt; integer for the PSI-Blast iteration number
           -found_again  =&gt; boolean, true if hit appears in a 
                            &quot;previously found&quot; section of a PSI-Blast report.
</pre> <h3>iteration</h3>
<pre> Usage     : $hit-&gt;iteration( $iteration_num );
 Purpose   : Gets the iteration number in which the Hit was found.
 Example   : $iteration_num = $sbjct-&gt;iteration();
 Returns   : Integer greater than or equal to 1
             Non-PSI-BLAST reports will report iteration as 1, but this number
             is only meaningful for PSI-BLAST reports.
 Argument  : iteration_num (optional, used when setting only)
 Throws    : none
</pre>
<p>See Also : <b>found_again()</b></p> <h3>found_again</h3>
<pre> Title     : found_again
 Usage     : $hit-&gt;found_again;
             $hit-&gt;found_again(1);
 Purpose   : Gets a boolean indicator whether or not the hit has
             been found in a previous iteration.
             This is only applicable to PSI-BLAST reports.
              This method indicates if the hit was reported in the 
              &quot;Sequences used in model and found again&quot; section of the
              PSI-BLAST report or if it was reported in the
              &quot;Sequences not found previously or not previously below threshold&quot;
              section of the PSI-BLAST report. Only for hits in iteration &gt; 1.
 Example   : if( $hit-&gt;found_again()) { ... };
 Returns   : Boolean, true (1) if the hit has been found in a 
             previous PSI-BLAST iteration.
             Returns false (0 or undef) for hits that have not occurred in a
             previous PSI-BLAST iteration.
 Argument  : Boolean (1 or 0). Only used for setting.
 Throws    : none
</pre>
<p>See Also : <b>iteration()</b></p>
