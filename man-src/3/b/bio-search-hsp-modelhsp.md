---
title: "Bio::Search::HSP::ModelHSP(3)"
name: "bio-search-hsp-modelhsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-modelhsp/"
description: "Bio::Search::HSP::ModelHSP – A HSP object for model-based searches"
---

<p>Bio::Search::HSP::ModelHSP – A HSP object for model-based searches</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::HSP::ModelHSP;
    # us it just like a Bio::Search::HSP::ModelHSP object</code></pre><h2>DESCRIPTION</h2>
<p>This object is a specialization of Bio::Search::HSP::ModelHSP and is used for searches which involve a query model, such as a Hidden Markov Model (HMM), covariance model (CM), descriptor, or anything else besides a sequence. Note that results from any HSPI class methods which rely on the query being a sequence are unreliable and have thus been overridden with warnings indicating they have not been implemented at this time.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Fields</h2>
<p>Email cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::ModelHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::ModelHSP object 
 Returns : Bio::Search::HSP::ModelHSP
 Args    :
</pre>
<p>Plus Bio::Seach::HSP::ModelHSP methods</p>

<pre>           -algorithm =&gt; algorithm used (Infernal, RNAMotif, ERPIN, etc)
           -evalue    =&gt; evalue
           -pvalue    =&gt; pvalue
           -bits      =&gt; bit value for HSP
           -score     =&gt; score value for HSP (typically z-score but depends on
                                              analysis)
           -hsp_length=&gt; Length of the HSP (including gaps)
           -identical =&gt; # of residues that that matched identically
           -conserved =&gt; # of residues that matched conservatively 
                           (only protein comparisons;
                            conserved == identical in nucleotide comparisons)
           -hsp_gaps   =&gt; # of gaps in the HSP
           -query_gaps =&gt; # of gaps in the query in the alignment
           -hit_gaps   =&gt; # of gaps in the subject in the alignment    
           -query_name  =&gt; HSP Query sequence name (if available)
           -query_start =&gt; HSP Query start (in original query sequence coords)
           -query_end   =&gt; HSP Query end (in original query sequence coords)
           -hit_name    =&gt; HSP Hit sequence name (if available)
           -hit_start   =&gt; HSP Hit start (in original hit sequence coords)
           -hit_end     =&gt; HSP Hit end (in original hit sequence coords)
           -hit_length  =&gt; total length of the hit sequence
           -query_length=&gt; total length of the query sequence
           -query_seq   =&gt; query sequence portion of the HSP
           -hit_seq     =&gt; hit sequence portion of the HSP
           -homology_seq=&gt; homology sequence for the HSP
           -hit_frame   =&gt; hit frame (only if hit is translated protein)
           -query_frame =&gt; query frame (only if query is translated protein)
           -meta        =&gt; optional meta data (sec structure, markup, etc)
           -custom_score=&gt; custom score data
</pre> <h3>meta</h3>
<pre> Title   : meta
 Usage   : my $meta = $hsp-&gt;meta();
 Function: Returns meta data for this HSP or undef
 Returns : string of meta data or undef
 Args    : [optional] string to set value
 Note    : At some point very soon this will likely be a Bio::AnnotationI.
           Don't get used to a simple string!
</pre> <h3>noncanonical_string</h3>
<pre> Title   : noncanonical_string
 Usage   : my $nc_seq = $hsp-&gt;noncanonical_string();
 Function: Returns noncanonical string (NC) data for this HSP or undef
 Returns : string of noncanonical data or undef
 Args    : [optional] string to set value
</pre> <h3>custom_score</h3>
<pre> Title   : custom_score
 Usage   : my $data = $hsp-&gt;custom_score();
 Function: Returns custom_score data for this HSP, or undef
 Returns : custom_score data or undef
 Args    : [optional] custom_score
 Note    : This is a Get/Set used to deal with odd score-like data generated
           from RNAMotif (and other programs) where the score section
           can be customized to include non-standard data, including sequence
           data, user-based scores, and other values.
</pre> <h3>Bio::Search::HSP::HSPI methods</h3>
<p>Implementation of Bio::Search::HSP::HSPI methods follow</p> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $r_type = $hsp-&gt;algorithm
 Function: Obtain the name of the algorithm used to obtain the HSP
 Returns : string (e.g., BLASTP)
 Args    : [optional] scalar string to set value
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $hsp-&gt;strand('hit')
 Function: Retrieves the strand for the HSP component requested
 Returns : +1 or -1 (0 if unknown)
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the strand of the subject.
           There is no strand available for 'query', as the query is a model
           and not a true sequence.
</pre> <h3>seq</h3>
<pre> Usage     : $hsp-&gt;seq( [seq_type] );
 Purpose   : Get the query or sbjct sequence as a Bio::Seq.pm object.
 Example   : $seqObj = $hsp-&gt;seq('sbjct');
 Returns   : Object reference for a Bio::Seq.pm object.
 Argument  : seq_type = 'query' or 'hit' or 'sbjct' (default = 'sbjct').
           :  ('sbjct' is synonymous with 'hit') 
           : default is 'sbjct'
           : Note: if there is no sequence available (eg for a model-based
           : search), this returns a LocatableSeq object w/o a sequence
 Throws    : Propagates any exception that occurs during construction
           : of the Bio::Seq.pm object.
 Comments  : The sequence is returned in an array of strings corresponding
           : to the strings in the original format of the Blast alignment.
           : (i.e., same spacing).
</pre>
<p>See Also : <b>seq_str()</b>, Bio::Seq</p> <h3>pvalue</h3>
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
</pre> <h3>Inherited from Bio::SeqFeature::SimilarityPair</h3>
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
</pre> <h2>ModelHSP methods overridden in ModelHSP</h2>
<p>The following methods have been overridden due to their current reliance on sequence-based queries. They may be implemented in future versions of this class.</p> <h3>seq_inds</h3> <h3>frac_identical</h3> <h3>frac_conserved</h3> <h3>matches</h3> <h3>num_conserved</h3> <h3>num_identical</h3> <h3>cigar_string</h3> <h3>generate_cigar_string</h3> <h3>percent_identity</h3>
