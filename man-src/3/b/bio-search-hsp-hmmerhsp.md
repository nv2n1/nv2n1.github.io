---
title: "Bio::Search::HSP::HMMERHSP(3)"
name: "bio-search-hsp-hmmerhsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-hmmerhsp/"
description: "Bio::Search::HSP::HMMERHSP – A HSP object for HMMER results"
---

<p>Bio::Search::HSP::HMMERHSP – A HSP object for HMMER results</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::HSP::HMMERHSP;
    # use it just like a Bio::Search::HSP::GenericHSP object</code></pre><h2>DESCRIPTION</h2>
<p>This object is a specialization of Bio::Search::HSP::GenericHSP.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::HMMERHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::HMMERHSP object
 Returns : Bio::Search::HSP::HMMERHSP
 Args    :
</pre>
<p>Plus Bio::Search::HSP::GenericHSP methods</p>

<pre>    -algorithm    =&gt; algorithm used (BLASTP, TBLASTX, FASTX, etc)
    -evalue       =&gt; evalue
    -pvalue       =&gt; pvalue
    -bits         =&gt; bit value for HSP
    -score        =&gt; score value for HSP (typically z-score but depends on
                                                   analysis)
    -hsp_length   =&gt; Length of the HSP (including gaps)
    -identical    =&gt; # of residues that that matched identically
    -conserved    =&gt; # of residues that matched conservatively
                     (only protein comparisons -
                     conserved == identical in nucleotide comparisons)
    -hsp_gaps     =&gt; # of gaps in the HSP
    -query_gaps   =&gt; # of gaps in the query in the alignment
    -hit_gaps     =&gt; # of gaps in the subject in the alignment
    -query_name   =&gt; HSP Query sequence name (if available)
    -query_start  =&gt; HSP Query start (in original query sequence coords)
    -query_end    =&gt; HSP Query end (in original query sequence coords)
    -hit_name     =&gt; HSP Hit sequence name (if available)
    -hit_start    =&gt; HSP Hit start (in original hit sequence coords)
    -hit_end      =&gt; HSP Hit end (in original hit sequence coords)
    -hit_length   =&gt; total length of the hit sequence
    -query_length =&gt; total length of the query sequence
    -query_seq    =&gt; query sequence portion of the HSP
    -hit_seq      =&gt; hit sequence portion of the HSP
    -homology_seq =&gt; homology sequence for the HSP
    -hit_frame    =&gt; hit frame (only if hit is translated protein)
    -query_frame  =&gt; query frame (only if query is translated protein)
</pre> <h3>Bio::Search::HSP::HSPI methods</h3>
<p>Implementation of Bio::Search::HSP::HSPI methods follow</p> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $r_type = $hsp-&gt;algorithm
 Function: Obtain the name of the algorithm used to obtain the HSP
 Returns : string (e.g., BLASTP)
 Args    : [optional] scalar string to set value
</pre> <h3>pvalue</h3>
<pre> Title   : pvalue
 Usage   : my $pvalue = $hsp-&gt;pvalue();
 Function: Returns the P-value for this HSP or undef
 Returns : float or exponential (2e-10)
           P-value is not defined with NCBI Blast2 reports.
 Args    : [optional] numeric to set value
</pre> <h3>evalue</h3>
<pre> Title   : evalue
 Usage   : my $evalue = $hsp-&gt;evalue();
 Function: Returns the e-value for this HSP
 Returns : float or exponential (2e-10)
 Args    : [optional] numeric to set value
</pre> <h3>frac_identical</h3>
<pre> Title   : frac_identical
 Usage   : my $frac_id = $hsp-&gt;frac_identical( ['query'|'hit'|'total'] );
 Function: Returns the fraction of identitical positions for this HSP
 Returns : Float in range 0.0 -&gt; 1.0
 Args    : arg 1:  'query' = num identical / length of query seq (without gaps)
                   'hit'   = num identical / length of hit seq (without gaps)
                   'total' = num identical / length of alignment (with gaps)
                   default = 'total'
           arg 2: [optional] frac identical value to set for the type requested
</pre> <h3>frac_conserved</h3>
<pre> Title    : frac_conserved
 Usage    : my $frac_cons = $hsp-&gt;frac_conserved( ['query'|'hit'|'total'] );
 Function : Returns the fraction of conserved positions for this HSP.
            This is the fraction of symbols in the alignment with a
            positive score.
 Returns : Float in range 0.0 -&gt; 1.0
 Args    : arg 1: 'query' = num conserved / length of query seq (without gaps)
                  'hit'   = num conserved / length of hit seq (without gaps)
                  'total' = num conserved / length of alignment (with gaps)
                  default = 'total'
           arg 2: [optional] frac conserved value to set for the type requested
</pre> <h3>gaps</h3>
<pre> Title    : gaps
 Usage    : my $gaps = $hsp-&gt;gaps( ['query'|'hit'|'total'] );
 Function : Get the number of gaps in the query, hit, or total alignment.
 Returns  : Integer, number of gaps or 0 if none
 Args     : arg 1: 'query' = num gaps in query seq
                   'hit'   = num gaps in hit seq
                   'total' = num gaps in whole alignment
                   default = 'total'
            arg 2: [optional] integer gap value to set for the type requested
</pre> <h3>query_string</h3>
<pre> Title   : query_string
 Usage   : my $qseq = $hsp-&gt;query_string;
 Function: Retrieves the query sequence of this HSP as a string
 Returns : string
 Args    : [optional] string to set for query sequence
</pre> <h3>hit_string</h3>
<pre> Title   : hit_string
 Usage   : my $hseq = $hsp-&gt;hit_string;
 Function: Retrieves the hit sequence of this HSP as a string
 Returns : string
 Args    : [optional] string to set for hit sequence
</pre> <h3>homology_string</h3>
<pre> Title   : homology_string
 Usage   : my $homo_string = $hsp-&gt;homology_string;
 Function: Retrieves the homology sequence for this HSP as a string.
         : The homology sequence is the string of symbols in between the
         : query and hit sequences in the alignment indicating the degree
         : of conservation (e.g., identical, similar, not similar).
 Returns : string
 Args    : [optional] string to set for homology sequence
</pre> <h3>length</h3>
<pre> Title    : length
 Usage    : my $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
 Function : Returns the length of the query or hit in the alignment
            (without gaps)
            or the aggregate length of the HSP (including gaps;
            this may be greater than either hit or query )
 Returns  : integer
 Args     : arg 1: 'query' = length of query seq (without gaps)
                   'hit'   = length of hit seq (without gaps)
                   'total' = length of alignment (with gaps)
                   default = 'total'
            arg 2: [optional] integer length value to set for specific type
</pre> <h3>percent_identity</h3>
<pre> Title   : percent_identity
 Usage   : my $percentid = $hsp-&gt;percent_identity()
 Function: Returns the calculated percent identity for an HSP
 Returns : floating point between 0 and 100
 Args    : none
</pre> <h3>frame</h3>
<pre> Title   : frame
 Usage   : my ($qframe, $hframe) = $hsp-&gt;frame('list',$queryframe,$subjectframe)
 Function: Set the Frame for both query and subject and insure that
           they agree.
           This overrides the frame() method implementation in
           FeaturePair.
 Returns : array of query and subject frame if return type wants an array
           or query frame if defined or subject frame if not defined
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the frame of the subject (default)
           'query' to retrieve the query frame
           'list' or 'array' to retrieve both query and hit frames together
 Note    : Frames are stored in the GFF way (0-2) not 1-3
           as they are in BLAST (negative frames are deduced by checking
                                 the strand of the query or hit)
</pre> <h3>get_aln</h3>
<pre> Title   : get_aln
 Usage   : my $aln = $hsp-&gt;gel_aln
 Function: Returns a Bio::SimpleAlign representing the HSP alignment
 Returns : Bio::SimpleAlign
 Args    : none
</pre> <h3>num_conserved</h3>
<pre> Title   : num_conserved
 Usage   : $obj-&gt;num_conserved($newval)
 Function: returns the number of conserved residues in the alignment
 Returns : inetger
 Args    : integer (optional)
</pre> <h3>num_identical</h3>
<pre> Title   : num_identical
 Usage   : $obj-&gt;num_identical($newval)
 Function: returns the number of identical residues in the alignment
 Returns : integer
 Args    : integer (optional)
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
           :  ('sbjct' is synonymous with 'hit')
           : class     = 'identical' or 'conserved' or 'nomatch' or 'gap'
           :              (default = identical)
           :              (can be shortened to 'id' or 'cons')
           :
           : collapse  = boolean, if true, consecutive positions are merged
           :             using a range notation, e.g., &quot;1 2 3 4 5 7 9 10 11&quot;
           :             collapses to &quot;1-5 7 9-11&quot;. This is useful for
           :             consolidating long lists. Default = no collapse.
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
 Function: Get/Set the significance value
 Returns : numeric
 Args    : [optional] new value to set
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
</pre>
