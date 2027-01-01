---
title: "Bio::Search::HSP::PullHSPI(3)"
name: "bio-search-hsp-pullhspi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-pullhspi/"
description: "Bio::Search::HSP::PullHSPI – Bio::Search::HSP::HSPI interface for pull parsers."
---

<p>Bio::Search::HSP::PullHSPI – Bio::Search::HSP::HSPI interface for pull parsers.</p> <h2>SYNOPSIS</h2>
<pre><code>  # This is an interface and cannot be instantiated
  # generally we use Bio::SearchIO to build these objects
  use Bio::SearchIO;
  my $in = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer_pull',
                              -file   =&gt; 'result.hmmer');
  while (my $result = $in-&gt;next_result) {
      while (my $hit = $result-&gt;next_hit) {
          while (my $hsp = $hit-&gt;next_hsp) {
              $r_type = $hsp-&gt;algorithm;
              $pvalue = $hsp-&gt;p();
              $evalue = $hsp-&gt;evalue();
              $frac_id = $hsp-&gt;frac_identical( ['query'|'hit'|'total'] );
              $frac_cons = $hsp-&gt;frac_conserved( ['query'|'hit'|'total'] );
              $gaps = $hsp-&gt;gaps( ['query'|'hit'|'total'] );
              $qseq = $hsp-&gt;query_string;
              $hseq = $hsp-&gt;hit_string;
              $homo_string = $hsp-&gt;homology_string;
              $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
              $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
              $rank = $hsp-&gt;rank;
          }
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>PullHSP is for fast implementations that only do parsing work on the hsp data when you actually request information by calling one of the HSPI methods.</p>
<p>Many methods of HSPI are implemented in a way suitable for inheriting classes that use Bio::PullParserI. It only really makes sense for PullHSP modules to be created by (and have as a -parent) PullHit modules.</p>
<p>In addition to the usual -chunk and -parent, -hsp_data is all you should supply when making a PullHSP object. This will store that data and make it accessible via _raw_hsp_data, which you can access in your subclass. It would be best to simply provide the data as the input -chunk instead, if the raw data is large enough.</p> <h2>SEE ALSO</h2>
<p>This module inherits methods from these other modules:</p>
<p>Bio::SeqFeatureI, Bio::SeqFeature::FeaturePair Bio::SeqFeature::SimilarityPair</p>
<p>Please refer to these modules for documentation of the many additional inherited methods.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email bix@sendu.me.uk</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 Sendu Bala. All Rights Reserved.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_setup</h3>
<pre> Title   : _setup
 Usage   : $self-&gt;_setup(@args)
 Function: Implementers should call this to setup common fields and deal with
           common arguments to new().
 Returns : n/a
 Args    : @args received in new().
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $r_type = $hsp-&gt;algorithm
 Function: Obtain the name of the algorithm used to obtain the HSP
 Returns : string (e.g., BLASTP)
 Args    : none
</pre> <h3>pvalue</h3>
<pre> Title   : pvalue
 Usage   : my $pvalue = $hsp-&gt;pvalue();
 Function: Returns the P-value for this HSP or undef 
 Returns : float or exponential (2e-10)
 Args    : none
</pre> <h3>evalue</h3>
<pre> Title   : evalue
 Usage   : my $evalue = $hsp-&gt;evalue();
 Function: Returns the e-value for this HSP
 Returns : float or exponential (2e-10)
 Args    : none
</pre> <h3>frac_identical</h3>
<pre> Title   : frac_identical
 Usage   : my $frac_id = $hsp-&gt;frac_identical( ['query'|'hit'|'total'] );
 Function: Returns the fraction of identitical positions for this HSP 
 Returns : Float in range 0.0 -&gt; 1.0
 Args    : 'query' = num identical / length of query seq (without gaps)
           'hit'   = num identical / length of hit seq (without gaps)
           'total' = num identical / length of alignment (with gaps)
           default = 'total'
</pre> <h3>frac_conserved</h3>
<pre> Title    : frac_conserved
 Usage    : my $frac_cons = $hsp-&gt;frac_conserved( ['query'|'hit'|'total'] );
 Function : Returns the fraction of conserved positions for this HSP.
            This is the fraction of symbols in the alignment with a 
            positive score.
 Returns : Float in range 0.0 -&gt; 1.0
 Args    : 'query' = num conserved / length of query seq (without gaps)
           'hit'   = num conserved / length of hit seq (without gaps)
           'total' = num conserved / length of alignment (with gaps)
           default = 'total'
</pre> <h3>num_identical</h3>
<pre> Title   : num_identical
 Usage   : $obj-&gt;num_identical($newval)
 Function: returns the number of identical residues in the alignment
 Returns : integer
 Args    : integer (optional)
</pre> <h3>num_conserved</h3>
<pre> Title   : num_conserved
 Usage   : $obj-&gt;num_conserved($newval)
 Function: returns the number of conserved residues in the alignment
 Returns : inetger
 Args    : integer (optional)
</pre> <h3>gaps</h3>
<pre> Title    : gaps
 Usage    : my $gaps = $hsp-&gt;gaps( ['query'|'hit'|'total'] );
 Function : Get the number of gap characters in the query, hit, or total alignment.
 Returns  : Integer, number of gap characters or 0 if none
 Args     : 'query', 'hit' or 'total'; default = 'total'
</pre> <h3>query_string</h3>
<pre> Title   : query_string
 Usage   : my $qseq = $hsp-&gt;query_string;
 Function: Retrieves the query sequence of this HSP as a string
 Returns : string
 Args    : none
</pre> <h3>hit_string</h3>
<pre> Title   : hit_string
 Usage   : my $hseq = $hsp-&gt;hit_string;
 Function: Retrieves the hit sequence of this HSP as a string
 Returns : string
 Args    : none
</pre> <h3>homology_string</h3>
<pre> Title   : homology_string
 Usage   : my $homo_string = $hsp-&gt;homology_string;
 Function: Retrieves the homology sequence for this HSP as a string.
         : The homology sequence is the string of symbols in between the 
         : query and hit sequences in the alignment indicating the degree
         : of conservation (e.g., identical, similar, not similar).
 Returns : string
 Args    : none
</pre> <h3>length</h3>
<pre> Title    : length
 Usage    : my $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
 Function : Returns the length of the query or hit in the alignment (without gaps) 
            or the aggregate length of the HSP (including gaps;
            this may be greater than either hit or query )
 Returns  : integer
 Args     : 'query' = length of query seq (without gaps)
            'hit'   = length of hit seq (without gaps)
            'total' = length of alignment (with gaps)
            default = 'total' 
 Args    : none
</pre> <h3>hsp_length</h3>
<pre> Title   : hsp_length
 Usage   : my $len = $hsp-&gt;hsp_length()
 Function: shortcut  length('hsp')
 Returns : floating point between 0 and 100 
 Args    : none
</pre> <h3>percent_identity</h3>
<pre> Title   : percent_identity
 Usage   : my $percentid = $hsp-&gt;percent_identity()
 Function: Returns the calculated percent identity for an HSP
 Returns : floating point between 0 and 100 
 Args    : none
</pre> <h3>get_aln</h3>
<pre> Title   : get_aln
 Usage   : my $aln = $hsp-&gt;get_aln
 Function: Returns a Bio::SimpleAlign representing the HSP alignment
 Returns : Bio::SimpleAlign
 Args    : none
</pre> <h3>seq_inds</h3>
<pre> Title   : seq_inds
 Purpose   : Get a list of residue positions (indices) for all identical 
           : or conserved residues in the query or sbjct sequence.
 Example   : @s_ind = $hsp-&gt;seq_inds('query', 'identical');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved', 1);
 Returns   : List of integers 
           : May include ranges if collapse is true.
 Argument  : seq_type  = 'query' or 'hit' or 'sbjct'  (default = query)
              ('sbjct' is synonymous with 'hit') 
             class     = 'identical' or 'conserved' or 'nomatch' or 'gap'
                          (default = identical)
                          (can be shortened to 'id' or 'cons')
                                  Note that 'conserved' includes identical unless you
                                  use 'conserved-not-identical'
             collapse  = boolean, if true, consecutive positions are merged
                         using a range notation, e.g., &quot;1 2 3 4 5 7 9 10 11&quot; 
                         collapses to &quot;1-5 7 9-11&quot;. This is useful for 
                         consolidating long lists. Default = no collapse.
 Throws    : n/a.
 Comments  :
</pre>
<p>See Also : <b>Bio::Search::BlastUtils::collapse_nums()</b>, <b>Bio::Search::Hit::HitI::seq_inds()</b></p> <h3>Inherited from Bio::SeqFeature::SimilarityPair</h3>
<p>These methods come from Bio::SeqFeature::SimilarityPair</p> <h3>query</h3>
<pre> Title   : query
 Usage   : my $query = $hsp-&gt;query
 Function: Returns a SeqFeature representing the query in the HSP
 Returns : Bio::SeqFeature::Similarity
 Args    : [optional] new value to set
</pre> <h3>hit</h3>
<pre> Title   : hit
 Usage   : my $hit = $hsp-&gt;hit
 Function: Returns a SeqFeature representing the hit in the HSP
 Returns : Bio::SeqFeature::Similarity
 Args    : [optional] new value to set
</pre> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $evalue = $obj-&gt;significance();
           $obj-&gt;significance($evalue);
 Function: Get/Set the significance value (see Bio::SeqFeature::SimilarityPair)
 Returns : significance value (scientific notation string)
 Args    : significance value (sci notation string)
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : my $score = $hsp-&gt;score();
 Function: Returns the score for this HSP or undef 
 Returns : numeric           
 Args    : [optional] numeric to set value
</pre> <h3>bits</h3>
<pre> Title   : bits
 Usage   : my $bits = $hsp-&gt;bits();
 Function: Returns the bit value for this HSP or undef 
 Returns : numeric
 Args    : none
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $hsp-&gt;strand('query')
 Function: Retrieves the strand for the HSP component requested
 Returns : +1 or -1 (0 if unknown)
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the strand of the subject
           'query' to retrieve the query strand (default)
           'list' or 'array' to retrieve both query and hit together
</pre> <h3>start</h3>
<pre> Title   : start
 Usage   : $hsp-&gt;start('query')
 Function: Retrieves the start for the HSP component requested
 Returns : integer, or list of two integers (query start and subject start) in
           list context
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the start of the subject
           'query' to retrieve the query start (default)
</pre> <h3>end</h3>
<pre> Title   : end
 Usage   : $hsp-&gt;end('query')
 Function: Retrieves the end for the HSP component requested
 Returns : integer, or list of two integers (query end and subject end) in
           list context
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the end of the subject
           'query' to retrieve the query end (default)
</pre> <h3>seq</h3>
<pre> Usage     : $hsp-&gt;seq( [seq_type] );
 Purpose   : Get the query or sbjct sequence as a Bio::Seq.pm object.
 Example   : $seqObj = $hsp-&gt;seq('query');
 Returns   : Object reference for a Bio::LocatableSeq object.
 Argument  : seq_type = 'query' or 'hit' or 'sbjct' (default = 'query').
           : ('sbjct' is synonymous with 'hit') 
           : default is 'query'
</pre> <h3>seq_str</h3>
<pre> Usage     : $hsp-&gt;seq_str( seq_type );
 Purpose   : Get the full query, sbjct, or 'match' sequence as a string.
           : The 'match' sequence is the string of symbols in between the 
           : query and sbjct sequences.
 Example   : $str = $hsp-&gt;seq_str('query');
 Returns   : String
 Argument  : seq_Type = 'query' or 'hit' or 'sbjct' or 'match'
           :  ('sbjct' is synonymous with 'hit')
           : default is 'query'
 Throws    : Exception if the argument does not match an accepted seq_type.
 Comments  :
</pre>
<p>See Also : <b>seq()</b>, <b>seq_inds()</b>, <b>_set_match_seq()</b></p> <h3>rank</h3>
<pre> Usage     : $hsp-&gt;rank( [string] );
 Purpose   : Get the rank of the HSP within a given Blast hit.
 Example   : $rank = $hsp-&gt;rank;
 Returns   : Integer (1..n) corresponding to the order in which the HSP
             appears in the BLAST report.
</pre> <h3>matches</h3>
<pre> Usage     : $hsp-&gt;matches(-seq   =&gt; 'hit'|'query', 
                           -start =&gt; $start, 
                           -stop  =&gt; $stop);
 Purpose   : Get the total number of identical and conservative matches 
           : in the query or sbjct sequence for the given HSP. Optionally can
           : report data within a defined interval along the seq.
 Example   : ($id,$cons) = $hsp_object-&gt;matches(-seq   =&gt; 'hit');
           : ($id,$cons) = $hsp_object-&gt;matches(-seq   =&gt; 'query',
                                                -start =&gt; 300,
                                                -stop  =&gt; 400);
 Returns   : 2-element array of integers 
 Argument  : (1) seq_type = 'query' or 'hit' or 'sbjct' (default = query)
           :  ('sbjct' is synonymous with 'hit') 
           : (2) start = Starting coordinate (optional)
           : (3) stop  = Ending coordinate (optional)
</pre> <h3>n</h3>
<pre> Usage     : $hsp_obj-&gt;n()
 Purpose   : Get the N value (num HSPs on which P/Expect is based).
 Returns   : Integer or null string if not defined.
 Argument  : n/a
 Throws    : n/a
 Comments  : The 'N' value is listed in parenthesis with P/Expect value:
           : e.g., P(3) = 1.2e-30  ---&gt; (N = 3).
           : Not defined in NCBI Blast2 with gaps.
           : This typically is equal to the number of HSPs but not always.
</pre> <h3>range</h3>
<pre> Usage     : $hsp-&gt;range( [seq_type] );
 Purpose   : Gets the (start, end) coordinates for the query or sbjct sequence
           : in the HSP alignment.
 Example   : ($query_beg, $query_end) = $hsp-&gt;range('query');
           : ($hit_beg, $hit_end) = $hsp-&gt;range('hit');
 Returns   : Two-element array of integers 
 Argument  : seq_type = string, 'query' or 'hit' or 'sbjct'  (default = 'query')
           :  ('sbjct' is synonymous with 'hit') 
 Throws    : n/a
 Comments  : This is a convenience method for constructions such as
             ($hsp-&gt;query-&gt;start, $hsp-&gt;query-&gt;end)
</pre>
