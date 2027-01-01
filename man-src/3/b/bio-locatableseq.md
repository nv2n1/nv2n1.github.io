---
title: "Bio::LocatableSeq(3)"
name: "bio-locatableseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-locatableseq/"
description: "Bio::LocatableSeq – A Bio::PrimarySeq object with start/end points on it that can be projected into a MSA or have coordinates relative to another seq."
---

<p>Bio::LocatableSeq – A Bio::PrimarySeq object with start/end points on it that can be projected into a MSA or have coordinates relative to another seq.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::LocatableSeq;
    my $seq = Bio::LocatableSeq-&gt;new(-seq =&gt; "CAGT-GGT",
                    -id  =&gt; "seq1",
                    -start =&gt; 1,
                    -end   =&gt; 7);
    # a normal sequence object
    $locseq-&gt;seq();
    $locseq-&gt;id();
    # has start,end points
    $locseq-&gt;start();
    $locseq-&gt;end();
    # inherits off RangeI, so range operations possible</code></pre><h2>DESCRIPTION</h2>
<p>The LocatableSeq sequence object was developed mainly because the SimpleAlign object requires this functionality, and in the rewrite of the Sequence object we had to decide what to do with this.</p>
<p>It is, to be honest, not well integrated with the rest of bioperl. For example, the <b>trunc()</b> function does not return a LocatableSeq object, as some might have thought. Also, the sequence is not a Bio::SeqI, so the location is simply inherited from Bio::RangeI and is not stored in a Bio::Location.</p>
<p>There are all sorts of nasty gotcha's about interactions between coordinate systems when these sort of objects are used. Some mapping now occurs to deal with HSP data, however it can probably be integrated in better and most methods do not implement it correctly yet. Also, several PrimarySeqI methods (<b>subseq()</b>, <b>trunc()</b>, etc.) do not behave as expected and must be used with care. Due to this, LocatableSeq functionality is to be refactored in a future BioPerl release. However, for alignment functionality it works adequately for the time being.</p>
<p>If you do not need alignment functionality, Bio::SeqfeatureI-implementing modules may be a suitable alternative to Bio::LocatableSeq. For example, Bio::SeqFeature::Generic and Bio::SeqFeature::Lite provide methods to attach a sequence to a specific region of a parent sequence and to set other useful attributes.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>start</h3>
<pre> Title   : start
 Usage   : $obj-&gt;start($newval)
 Function: Get/set the 1-based start position of this sequence in the original
           sequence. '0' means before the original sequence starts.
 Returns : value of start
 Args    : newvalue (optional)
</pre> <h3>end</h3>
<pre> Title   : end
 Usage   : $obj-&gt;end($newval)
 Function: Get/set the 1-based end position of this sequence in the original
           sequence. '0' means before the original sequence starts.
 Returns : value of end
 Args    : newvalue (optional)
 Note    : although this is a get/set, it checks passed values against the
           calculated end point ( derived from the sequence and based on
           $GAP_SYMBOLS and possible frameshifts() ).  If there is no match,
           it will warn and set the proper value.  Probably best used for
           debugging proper sequence calculations.
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $obj-&gt;strand($newval)
 Function: return or set the strandedness
 Returns : the value of the strandedness (-1, 0 or 1)
 Args    : the value of the strandedness (-1, 0 or 1)
</pre> <h3>mapping</h3>
<pre> Title   : mapping
 Usage   : $obj-&gt;mapping($newval)
 Function: return or set the mapping indices (indicates # symbols/positions in
           the source string mapping to # of coordinate positions)
 Returns : two-element array (# symbols =&gt; # coordinate pos)
 Args    : two elements (# symbols =&gt; # coordinate pos); this can also be
           passed in as an array reference of the two elements (as might be
           passed upon Bio::LocatableSeq instantiation, for instance).
</pre> <h3>frameshifts</h3>
<pre> Title   : frameshifts
 Usage   : $obj-&gt;frameshifts($newval)
 Function: get/set the frameshift hash, which contains sequence positions as
           keys and the shift (-2, -1, 1, 2) as the value
 Returns : hash
 Args    : hash or hash reference
</pre> <h3>get_nse</h3>
<pre> Title   : get_nse
 Usage   :
 Function: read-only name of form id/start-end
 Example :
 Returns :
 Args    :
</pre> <h3>force_nse</h3>
<pre> Title   : force_nse
 Usage   : $ls-&gt;force_nse()
 Function: Boolean which forces get_nse() to build an NSE, regardless
           of whether id(), start(), or end() is set
 Returns : Boolean value
 Args    : (optional) Boolean (1 or 0)
 Note    : This will convert any passed value evaluating as TRUE/FALSE to 1/0
           respectively
</pre> <h3>num_gaps</h3>
<pre> Title   : num_gaps
 Usage   :$self-&gt;num_gaps('.')
 Function:Gets number of gaps in the sequence. The count excludes
           leading or trailing gap characters.
           Valid bioperl sequence characters are [A-Za-z\-\.\*]. Of
           these, '.' and '-' are counted as gap characters unless an
           optional argument specifies one of them.
 Returns : number of internal gaps in the sequence.
 Args    : a gap character (optional)
 Status  : Stable
 Note    : replaces no_gaps
</pre> <h3>column_from_residue_number</h3>
<pre> Title   : column_from_residue_number
 Usage   : $col = $seq-&gt;column_from_residue_number($resnumber)
 Function:
           This function gives the position in the alignment
           (i.e. column number) of the given residue number in the
           sequence. For example, for the sequence
         Seq1/91-97 AC..DEF.GH
           column_from_residue_number(94) returns 6.
           An exception is thrown if the residue number would lie
           outside the length of the aligment
           (e.g. column_from_residue_number( &quot;Seq2&quot;, 22 )
 Returns : A column number for the position of the
           given residue in the given sequence (1 = first column)
 Args    : A residue number in the whole sequence (not just that
           segment of it in the alignment)
</pre> <h3>location_from_column</h3>
<pre> Title   : location_from_column
 Usage   : $loc = $ali-&gt;location_from_column($column_number)
 Function:
           This function gives the residue number for a given position
           in the alignment (i.e. column number) of the given. Gaps
           complicate this process and force the output to be a
           L&lt;Bio::Location::Simple&gt; where values can be undefined. 
           For example, for the sequence:
         Seq/91-96 .AC..DEF.G.
           location_from_column( 3 ) position 92
           location_from_column( 4 ) position 92^93
           location_from_column( 9 ) position 95^96
           location_from_column( 1 ) position undef
           An exact position returns a Bio::Location::Simple object
           where where location_type() returns 'EXACT', if a position
           is between bases location_type() returns 'IN-BETWEEN'.
           Column before the first residue returns undef. Note that if
           the position is after the last residue in the alignment,
           that there is no guarantee that the original sequence has
           residues after that position.
           An exception is thrown if the column number is not within
           the sequence.
 Returns : Bio::Location::Simple or undef
 Args    : A column number
 Throws  : If column is not within the sequence
</pre>
<p>See Bio::Location::Simple for more.</p> <h3>revcom</h3>
<pre> Title   : revcom
 Usage   : $rev = $seq-&gt;revcom()
 Function: Produces a new Bio::LocatableSeq object which
           has the reversed complement of the sequence. For protein
           sequences this throws an exception of &quot;Sequence is a
           protein. Cannot revcom&quot;
 Returns : A new Bio::LocatableSeq object
 Args    : none
</pre> <h3>trunc</h3>
<pre> Title   : trunc
 Usage   : $subseq = $myseq-&gt;trunc(10,100);
 Function: Provides a truncation of a sequence,
 Returns : a fresh Bio::PrimarySeqI implementing object
 Args    : Two integers denoting first and last columns of the
           sequence to be included into sub-sequence.
</pre> <h3>validate_seq</h3>
<pre> Title   : validate_seq
 Usage   : if(! $seqobj-&gt;validate_seq($seq_str) ) {
                print &quot;sequence $seq_str is not valid for an object of
                alphabet &quot;,$seqobj-&gt;alphabet, &quot;\n&quot;;
           }
 Function: Test that the given sequence is valid, i.e. contains only valid
           characters. The allowed characters are all letters (A-Z) and '-','.',
           '*','?','=' and '~'. Spaces are not valid. Note that this
           implementation does not take alphabet() into account.
 Returns : 1 if the supplied sequence string is valid, 0 otherwise.
 Args    : - Sequence string to be validated
           - Boolean to throw an error if the sequence is invalid
</pre>
