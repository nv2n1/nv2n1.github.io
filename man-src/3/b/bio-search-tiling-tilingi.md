---
title: "Bio::Search::Tiling::TilingI(3)"
name: "bio-search-tiling-tilingi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-tiling-tilingi/"
description: "Bio::Search::Tiling::TilingI – Abstract interface for an HSP tiling module"
---

<p>Bio::Search::Tiling::TilingI – Abstract interface for an HSP tiling module</p> <h2>SYNOPSIS</h2>
<p>Not used directly. Useful POD here for developers, however.</p><p>The interface is designed to make the following code conversion as simple as possible:</p><p>From:</p><pre><code> # Bio::Search::SearchUtils-based
 while ( local $_ = $result-&gt;next_hit ) {
    printf( "E-value: %g; Fraction aligned: %f; Number identical: %d\n",
      $hit-&gt;significance, $hit-&gt;frac_aligned_query, $hit-&gt;num_identical);
 }</code></pre><p>To:</p><pre><code> # TilingI-based
 while ( local $_ = $result-&gt;next_hit ) {
    my $tiling = Bio::Search::Tiling::MyTiling($_);
    printf( "E-value: %g; Fraction aligned: %f; Number identical: %d\n",
      $hit-&gt;significance, $tiling-&gt;frac_aligned_query, $tiling-&gt;num_identical);
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides strong suggestions for any intended HSP tiling object implementation. An object subclassing TilingI should override the methods defined here according to their descriptions below.</p>
<p>See the section STATISTICS METHODS for hints on implementing methods that are valid across different algorithms and report types.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Mark A. Jensen</h2>
<p>Email maj@fortinbras.us</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>STATISTICS METHODS</h3>
<p>The tiling statistics can be thought of as global counterparts to similar statistics defined for the individual HSPs. We therefore prescribe definitions for many of the synonymous methods defined in Bio::Search::HSP::HSPI.</p>
<p>The tiling statistics must be able to keep track of the coordinate systems in which both the query and subject sequences exist; i.e., either nucleotide or amino acid. This information is typically inferred from the name of the algorithm used to perform the original search (contained in &quot;$hit_object-&gt;algorithm&quot;). Here is a table of algorithm information that may be useful (if you trust us).</p>

<pre> algorithm   query on hit   coordinates(q/h)
 ---------   ------------   ---------------
  blastn      dna on dna         dna/dna
  blastp      aa  on aa           aa/aa
  blastx      xna on aa          dna/aa
 tblastn      aa  on xna          aa/dna
 tblastx      xna on xna         dna/dna
   fasta      dna on dna         dna/dna
   fasta      aa  on aa           aa/aa
   fastx      xna on aa          dna/aa
   fasty      xna on aa          dna/aa
  tfasta      aa  on xna          aa/dna
  tfasty      aa  on xna          aa/dna
 megablast    dna on dna         dna/dna
  xna: translated nucleotide data
</pre>
<p>Statistics methods must also be aware of differences in reporting among the algorithms. Hit attributes are not necessarily normalized over all algorithms. Devs, please feel free to add examples to the list below.</p>
<dl> 
<dt>NCBI BLAST vs WU-BLAST (AB-BLAST) lengths</dt> 
<dd>The total length of the alignment is reported differently between these two flavors. &quot;$hit_object-&gt;length()&quot; will contain the number in the denominator of the stats line; i.e., 120 in  <pre> Identical = 34/120 Positives = 67/120
    </pre> <p>NCBI BLAST uses the total length of the query sequence as input by the user (a.k.a. &quot;with gaps&quot;). WU-BLAST uses the length of the query sequence actually aligned by the algorithm (a.k.a. &quot;without gaps&quot;).</p> </dd>
</dl>
<p>Finally, developers should remember that sequence data may or may not be associated with the HSPs contained in the hit object. This will typically depend on whether a full report (e.g, &quot;blastall -m0&quot;) or a summary (e.g., &quot;blastall -m8&quot;) was parsed. Statistics methods that depend directly on the sequence data will need to check that that data is present.</p> <h3>identities</h3>
<pre> Title   : identities
 Alias   : num_identical
 Usage   : $num_identities = $tiling-&gt;identities()
 Function: Return the estimated or exact number of identities in the
           tiling, accounting for overlapping HSPs
 Example : 
 Returns : number of identical residue pairs
 Args    :
</pre> <h3>conserved</h3>
<pre> Title   : conserved
 Alias   : num_conserved
 Usage   : $num_conserved = $tiling-&gt;conserved()
 Function: Return the estimated or exact number of conserved sites in the 
           tiling, accounting for overlapping HSPs
 Example : 
 Returns : number of conserved residue pairs
 Args    :
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : $max_length = $tiling-&gt;length($type)
 Function: Return the total number of residues of the subject or query
           sequence covered by the tiling
 Returns : number of &quot;logical&quot; residues covered
 Args    : scalar $type, one of 'hit', 'subject', 'query'
</pre> <h3>frac_identical</h3>
<pre> Title   : frac_identical
 Usage   : $tiling-&gt;frac_identical($type)
 Function: Return the fraction of sequence length consisting
           of identical pairs
 Returns : scalar float
 Args    : scalar $type, one of 'hit', 'subject', 'query'
 Note    : This method must take account of the $type coordinate
           system and the length reporting method (see STATISTICS
           METHODS above)
</pre> <h3>percent_identity</h3>
<pre> Title   : percent_identity
 Usage   : $tiling-&gt;percent_identity($type)
 Function: Return the fraction of sequence length consisting
           of identical pairs as a percentage
 Returns : scalar float
 Args    : scalar $type, one of 'hit', 'subject', 'query'
</pre> <h3>frac_conserved</h3>
<pre> Title   : frac_conserved
 Usage   : $tiling-&gt;frac_conserved($type)
 Function: Return the fraction of sequence length consisting
           of conserved pairs
 Returns : scalar float
 Args    : scalar $type, one of 'hit', 'subject', 'query'
 Note    : This method must take account of the $type coordinate
           system and the length reporting method (see STATISTICS
           METHODS above)
</pre> <h3>percent_conserved</h3>
<pre> Title   : percent_conserved
 Usage   : $tiling-&gt;percent_conserved($type)
 Function: Return the fraction of sequence length consisting
           of conserved pairs as a percentage
 Returns : scalar float
 Args    : scalar $type, one of 'hit', 'subject', 'query'
</pre> <h3>frac_aligned</h3>
<pre> Title   : frac_aligned
 Usage   : $tiling-&gt;frac_aligned($type)
 Function: Return the fraction of B&lt;input&gt; sequence length consisting
           that was aligned by the algorithm
 Returns : scalar float
 Args    : scalar $type, one of 'hit', 'subject', 'query'
 Note    : This method must take account of the $type coordinate
           system and the length reporting method (see STATISTICS
           METHODS above)
</pre> <h3>range</h3>
<pre> Title   : range
 Usage   : $tiling-&gt;range($type)
 Function: Returns the extent of the longest tiling
           as ($min_coord, $max_coord)
 Returns : array of two scalar integers
 Args    : scalar $type, one of 'hit', 'subject', 'query'
</pre> <h2>TILING ITERATORS</h2> <h3>next_tiling</h3>
<pre> Title   : next_tiling
 Usage   : @hsps = $self-&gt;next_tiling($type);
 Function: Obtain a tiling of HSPs over the $type ('hit', 'subject',
           'query') sequence
 Example :
 Returns : an array of HSPI objects
 Args    : scalar $type: one of 'hit', 'subject', 'query', with
           'subject' an alias for 'hit'
</pre> <h3>rewind_tilings</h3>
<pre> Title   : rewind_tilings
 Usage   : $self-&gt;rewind_tilings($type)
 Function: Reset the next_tilings($type) iterator
 Example :
 Returns : True on success
 Args    : scalar $type: one of 'hit', 'subject', 'query', with
           'subject' an alias for 'hit'
</pre> <h2>INFORMATIONAL ACCESSORS</h2> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : $tiling-&gt;algorithm
 Function: Retrieve the algorithm name associated with the 
           invocant's hit object
 Returns : scalar string 
 Args    :
</pre>
