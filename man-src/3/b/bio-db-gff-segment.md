---
title: "Bio::DB::GFF::Segment(3)"
name: "bio-db-gff-segment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-segment/"
description: "Bio::DB::GFF::Segment – Simple DNA segment object"
---

<p>Bio::DB::GFF::Segment -- Simple DNA segment object</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::DB::GFF.</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Segment provides the basic representation of a range of DNA contained in a GFF database. It is the base class from which the Bio::DB::GFF::RelSegment and Bio::DB::GFF::Feature classes are derived.</p>
<p>Generally, you will not create or manipulate Bio::DB::GFF::Segment objects directly, but use those that are returned by the Bio::DB::GFF module.</p> <h2>API</h2>
<p>The remainder of this document describes the API for Bio::DB::GFF::Segment.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $s = Bio::DB::GFF::Segment-&gt;new(@args)
 Function: create a new segment
 Returns : a new Bio::DB::GFF::Segment object
 Args    : see below
 Status  : Public
</pre>
<p>This method creates a new Bio::DB::GFF::Segment object. Generally this is called automatically by the Bio::DB::GFF module and derivatives.</p>
<p>There are five positional arguments:</p>

<pre> $factory      a Bio::DB::GFF::Adaptor to use for database access
 $sourceseq    ID of the source sequence
 $sourceclass  class of the source sequence
 $start        start of the desired segment relative to source sequence
 $stop         stop of the desired segment relative to source sequence
</pre> <h3>factory</h3>
<pre> Title   : factory
 Usage   : $s-&gt;factory
 Function: get the factory object
 Returns : a Bio::DB::GFF::Adaptor
 Args    : none
 Status  : Public
</pre>
<p>This is a read-only accessor for the Bio::DB::GFF::Adaptor object used to create the segment.</p> <h3>start</h3>
<pre> Title   : start
 Usage   : $s-&gt;start
 Function: start of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>This is a read-only accessor for the start of the segment.</p> <h3>end</h3>
<pre> Title   : end
 Usage   : $s-&gt;end
 Function: end of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>This is a read-only accessor for the end of the segment.</p> <h3>stop</h3>
<pre> Title   : stop
 Usage   : $s-&gt;stop
 Function: stop of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>This is an alias for <b>end()</b>, provided for AcePerl compatibility.</p> <h3>length</h3>
<pre> Title   : length
 Usage   : $s-&gt;length
 Function: length of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>Returns the length of the segment. Always a positive number.</p> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $s-&gt;strand
 Function: strand of segment
 Returns : +1,0,-1
 Args    : none
 Status  : Public
</pre>
<p>Returns the strand on which the segment resides, either +1, 0 or -1.</p> <h3>low</h3>
<pre> Title   : low
 Usage   : $s-&gt;low
 Function: return lower coordinate
 Returns : lower coordinate
 Args    : none
 Status  : Public
</pre>
<p>Returns the lower coordinate, either start or end.</p> <h3>high</h3>
<pre> Title   : high
 Usage   : $s-&gt;high
 Function: return higher coordinate
 Returns : higher coordinate
 Args    : none
 Status  : Public
</pre>
<p>Returns the higher coordinate, either start or end.</p> <h3>sourceseq</h3>
<pre> Title   : sourceseq
 Usage   : $s-&gt;sourceseq
 Function: get the segment source
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>Returns the name of the source sequence for this segment.</p> <h3>class</h3>
<pre> Title   : class
 Usage   : $s-&gt;class([$newclass])
 Function: get the source sequence class
 Returns : a string
 Args    : new class (optional)
 Status  : Public
</pre>
<p>Gets or sets the class for the source sequence for this segment.</p> <h3>subseq</h3>
<pre> Title   : subseq
 Usage   : $s-&gt;subseq($start,$stop)
 Function: generate a subsequence
 Returns : a Bio::DB::GFF::Segment object
 Args    : start and end of subsequence
 Status  : Public
</pre>
<p>This method generates a new segment from the start and end positions given in the arguments. If stop &lt; start, then the strand is reversed.</p> <h3>seq</h3>
<pre> Title   : seq
 Usage   : $s-&gt;seq
 Function: get the sequence string for this segment
 Returns : a Bio::PrimarySeq
 Args    : none
 Status  : Public
</pre>
<p>Returns the sequence for this segment as a Bio::PrimarySeq. (-) strand segments are automatically reverse complemented</p>
<p>The method is called <b>dna()</b> return the data as a simple sequence string.</p> <h3>dna</h3>
<pre> Title   : dna
 Usage   : $s-&gt;dna
 Function: get the DNA string for this segment
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>Returns the sequence for this segment as a simple string. (-) strand segments are automatically reverse complemented</p>
<p>The method is also called <b>protein()</b>.</p> <h3>primary_seq</h3>
<pre> Title   : primary_seq
 Usage   : $s-&gt;primary_seq
 Function: returns a Bio::PrimarySeqI compatible object
 Returns : a Bio::PrimarySeqI object
 Args    : none
 Status  : Public
</pre>
<p>This is for compatibility with BioPerl's separation of SeqI from PrimarySeqI. It just returns itself.</p> <h3>type</h3>
<pre> Title   : type
 Usage   : $s-&gt;type
 Function: return the string &quot;feature&quot;
 Returns : the string &quot;feature&quot;
 Args    : none
 Status  : Public
</pre>
<p>This is for future sequence ontology-compatibility and represents the default type of a feature on the genome</p> <h3>equals</h3>
<pre> Title   : equals
 Usage   : $s-&gt;equals($d)
 Function: segment equality
 Returns : true, if two segments are equal
 Args    : another segment
 Status  : Public
</pre>
<p>Returns true if the two segments have the same source sequence, start and stop.</p> <h3>asString</h3>
<pre> Title   : asString
 Usage   : $s-&gt;asString
 Function: human-readable string for segment
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>Returns a human-readable string representing this sequence. Format is:</p>

<pre>   sourceseq/start,stop
</pre> <h3>clone</h3>
<pre> Title   : clone
 Usage   : $copy = $s-&gt;clone
 Function: make a copy of this segment
 Returns : a Bio::DB::GFF::Segment object
 Args    : none
 Status  : Public
</pre>
<p>This method creates a copy of the segment and returns it.</p> <h3>error</h3>
<pre> Title   : error
 Usage   : $error = $s-&gt;error([$new_error])
 Function: get or set the last error
 Returns : a string
 Args    : an error message (optional)
 Status  : Public
</pre>
<p>In case of a fault, this method can be used to obtain the last error message. Internally it is called to set the error message.</p> <h2>Relative Addressing Methods</h2>
<p>The following methods are provided for compatibility with Bio::DB::GFF::RelSegment, which provides relative addressing functions.</p> <h3>abs_start</h3>
<pre> Title   : abs_start
 Usage   : $s-&gt;abs_start
 Function: the absolute start of the segment
 Returns : an integer
 Args    : none
 Status  : Public
</pre>
<p>This is an alias to <b>start()</b>, and provided for API compatibility with Bio::DB::GFF::RelSegment.</p> <h3>abs_end</h3>
<pre> Title   : abs_end
 Usage   : $s-&gt;abs_end
 Function: the absolute stop of the segment
 Returns : an integer
 Args    : none
 Status  : Public
</pre>
<p>This is an alias to <b>stop()</b>, and provided for API compatibility with Bio::DB::GFF::RelSegment.</p> <h3>abs_strand</h3>
<pre> Title   : abs_strand
 Usage   : $s-&gt;abs_strand
 Function: the absolute strand of the segment
 Returns : +1,0,-1
 Args    : none
 Status  : Public
</pre>
<p>This is an alias to <b>strand()</b>, and provided for API compatibility with Bio::DB::GFF::RelSegment.</p> <h3>abs_ref</h3>
<pre> Title   : abs_ref
 Usage   : $s-&gt;abs_ref
 Function: the reference sequence for this segment
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This is an alias to <b>sourceseq()</b>, and is here to provide API compatibility with Bio::DB::GFF::RelSegment.</p> <h3>refseq</h3>
<pre> Title   : refseq
 Usage   : $s-&gt;refseq
 Function: get or set the reference sequence
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>Examine or change the reference sequence. This is an alias to <b>sourceseq()</b>, provided here for API compatibility with Bio::DB::GFF::RelSegment.</p> <h3>ref</h3>
<pre> Title   : ref
 Usage   : $s-&gt;refseq
 Function: get or set the reference sequence
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>An alias for <b>refseq()</b></p> <h3>seq_id</h3>
<pre> Title   : seq_id
 Usage   : $ref = $s-&gt;seq_id
 Function: get the reference sequence in a LocationI-compatible way
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>An alias for <b>refseq()</b> but only allows reading.</p> <h3>truncated</h3>
<pre> Title   : truncated
 Usage   : $truncated = $s-&gt;truncated
 Function: Flag indicating that the segment was truncated during creation
 Returns : A boolean flag
 Args    : none
 Status  : Public
</pre>
<p>This indicates that the sequence was truncated during creation. The returned flag is undef if no truncation occurred. If truncation did occur, the flag is actually an array ref in which the first element is true if truncation occurred on the left, and the second element occurred if truncation occurred on the right.</p> <h3>Bio::RangeI Methods</h3>
<p>The following Bio::RangeI methods are supported:</p>
<p><b>overlaps()</b>, <b>contains()</b>, <b>equals()</b>,<b>intersection()</b>,<b>union()</b>,<b>overlap_extent()</b></p> <h3>Bio::SeqI implementation</h3> <h3>primary_id</h3>
<pre> Title   : primary_id
 Usage   : $unique_implementation_key = $obj-&gt;primary_id;
 Function: Returns the unique id for this object in this
           implementation. This allows implementations to manage their
           own object ids in a way the implementation can control
           clients can expect one id to map to one object.
           For sequences with no accession number, this method should
           return a stringified memory location.
 Returns : A string
 Args    : None
 Status  : Virtual
</pre> <h3>display_name</h3>
<pre> Title   : display_name
 Usage   : $id = $obj-&gt;display_name or $obj-&gt;display_name($newid);
 Function: Gets or sets the display id, also known as the common name of
           the Seq object.
           The semantics of this is that it is the most likely string
           to be used as an identifier of the sequence, and likely to
           have &quot;human&quot; readability.  The id is equivalent to the LOCUS
           field of the GenBank/EMBL databanks and the ID field of the
           Swissprot/sptrembl database. In fasta format, the &gt;(\S+) is
           presumed to be the id, though some people overload the id
           to embed other information. Bioperl does not use any
           embedded information in the ID field, and people are
           encouraged to use other mechanisms (accession field for
           example, or extending the sequence object) to solve this.
           Notice that $seq-&gt;id() maps to this function, mainly for
           legacy/convenience issues.
 Returns : A string
 Args    : None or a new id
</pre>
<p>Note, this used to be called <b>display_id()</b>, and this name is preserved for backward compatibility. The default is to return the <b>seq_id()</b>.</p> <h3>accession_number</h3>
<pre> Title   : accession_number
 Usage   : $unique_biological_key = $obj-&gt;accession_number;
 Function: Returns the unique biological id for a sequence, commonly
           called the accession_number. For sequences from established
           databases, the implementors should try to use the correct
           accession number. Notice that primary_id() provides the
           unique id for the implementation, allowing multiple objects
           to have the same accession number in a particular implementation.
           For sequences with no accession number, this method should return
           &quot;unknown&quot;.
 Returns : A string
 Args    : None
</pre> <h3>alphabet</h3>
<pre> Title   : alphabet
 Usage   : if( $obj-&gt;alphabet eq 'dna' ) { /Do Something/ }
 Function: Returns the type of sequence being one of
           'dna', 'rna' or 'protein'. This is case sensitive.
           This is not called &lt;type&gt; because this would cause
           upgrade problems from the 0.5 and earlier Seq objects.
 Returns : a string either 'dna','rna','protein'. NB - the object must
           make a call of the type - if there is no type specified it
           has to guess.
 Args    : none
 Status  : Virtual
</pre> <h3>desc</h3>
<pre> Title   : desc
 Usage   : $seqobj-&gt;desc($string) or $seqobj-&gt;desc()
 Function: Sets or gets the description of the sequence
 Example :
 Returns : The description
 Args    : The description or none
</pre> <h3>species</h3>
<pre> Title   : species
 Usage   : $species = $seq-&gt;species() or $seq-&gt;species($species)
 Function: Gets or sets the species
 Example :
 Returns : Bio::Species object
 Args    : None or Bio::Species object
</pre>
<p>See Bio::Species for more information</p> <h3>annotation</h3>
<pre> Title   : annotation
 Usage   : $ann = $seq-&gt;annotation or $seq-&gt;annotation($annotation)
 Function: Gets or sets the annotation
 Example :
 Returns : Bio::Annotation object
 Args    : None or Bio::Annotation object
</pre>
<p>See Bio::Annotation for more information</p> <h3>is_circular</h3>
<pre> Title   : is_circular
 Usage   : if( $obj-&gt;is_circular) { /Do Something/ }
 Function: Returns true if the molecule is circular
 Returns : Boolean value
 Args    : none
</pre> <h2>BUGS</h2>
<p>Report them please.</p> <h2>SEE ALSO</h2>
<p>bioperl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich &lt;jason@bioperl.org&gt;.</p>
