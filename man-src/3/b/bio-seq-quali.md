---
title: "Bio::Seq::QualI(3)"
name: "bio-seq-quali"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-quali/"
description: "Bio::Seq::QualI – Interface definition for a Bio::Seq::Qual"
---

<p>Bio::Seq::QualI – Interface definition for a Bio::Seq::Qual</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a Bio::Seq::Qual compliant object somehow
    # to test this is a seq object
    $obj-&gt;isa("Bio::Seq::QualI") 
       || $obj-&gt;throw("$obj does not implement the Bio::Seq::QualI interface");
    # accessors
    $string    = $obj-&gt;qual();
    $substring = $obj-&gt;subqual(12,50);
    $display   = $obj-&gt;display_id(); # for human display
    $id        = $obj-&gt;primary_id(); # unique id for this object,
                                     # implementation defined
    $unique_key= $obj-&gt;accession_number();
                       # unique biological id</code></pre><h2>DESCRIPTION</h2>
<p>This object defines an abstract interface to basic quality information. PrimaryQual is an object just for the quality and its name(s), nothing more. There is a pure perl implementation of this in Bio::Seq::PrimaryQual. If you just want to use Bio::Seq::PrimaryQual objects, then please read that module first. This module defines the interface, and is of more interest to people who want to wrap their own Perl Objects/RDBs/FileSystems etc in way that they &quot;are&quot; bioperl quality objects, even though it is not using Perl to store the sequence etc.</p>
<p>This interface defines what bioperl consideres necessary to &quot;be&quot; a sequence of qualities, without providing an implementation of this. (An implementation is provided in Bio::Seq::PrimaryQual). If you want to provide a Bio::Seq::PrimaryQual 'compliant' object which in fact wraps another object/database/out-of-perl experience, then this is the correct thing to wrap, generally by providing a wrapper class which would inherit from your object and this Bio::Seq::QualI interface. The wrapper class then would have methods lists in the &quot;Implementation Specific Functions&quot; which would provide these methods for your object.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chad Matsalla</h2>
<p>This module is heavily based on Bio::Seq::PrimarySeq and is modeled after or outright copies sections of it. Thanks Ewan!</p>
<p>Email bioinformatics@dieselwurks.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Implementation Specific Functions</h2>
<p>These functions are the ones that a specific implementation must define.</p> <h3><b>qual()</b></h3>
<pre> Title   : qual()
 Usage   : @quality_values  = @{$obj-&gt;qual()};
 Function: Returns the quality as a reference to an array containing the
        quality values. The individual elements of the quality array are
        not validated and can be any numeric value.
 Returns : A reference to an array.
 Status  :
</pre> <h3>subqual($start,$end)</h3>
<pre> Title   : subqual($start,$end)
 Usage   : @subset_of_quality_values = @{$obj-&gt;subseq(10,40)};
 Function: returns the quality values from $start to $end, where the
        first value is 1 and the number is inclusive, ie 1-2 are the first
        two bases of the sequence. Start cannot be larger than end but can
        be equal.
 Returns : A reference to an array.
 Args    : a start position and an end position
</pre> <h3><b>display_id()</b></h3>
<pre> Title   : display_id()
 Usage   : $id_string = $obj-&gt;display_id() _or_
           $id_string = $obj-&gt;display_id($new_display_id);
 Function: Returns the display id, aka the common name of the Quality 
        object.
        The semantics of this is that it is the most likely string to be
        used as an identifier of the quality sequence, and likely to have
        &quot;human&quot; readability.  The id is equivalent to the ID field of the
        GenBank/EMBL databanks and the id field of the Swissprot/sptrembl
        database. In fasta format, the &gt;(\S+) is presumed to be the id,
        though some people overload the id to embed other information.
        Bioperl does not use any embedded information in the ID field,
        and people are encouraged to use other mechanisms (accession field
        for example, or extending the sequence object) to solve this.
        Notice that $seq-&gt;id() maps to this function, mainly for 
        legacy/convience issues
 Returns : A string
 Args    : If an arg is provided, it will replace the existing display_id
        in the object.
</pre> <h3><b>accession_number()</b></h3>
<pre> Title   : accession_number()
 Usage   : $unique_biological_key = $obj-&gt;accession_number(); _or_
           $unique_biological_key = $obj-&gt;accession_number($new_acc_num);
 Function: Returns the unique biological id for a sequence, commonly 
        called the accession_number. For sequences from established 
        databases, the implementors should try to use the correct 
        accession number. Notice that primary_id() provides the unique id 
        for the implementation, allowing multiple objects to have the same
        accession number in a particular implementation. For sequences
        with no accession number, this method should return &quot;unknown&quot;.
 Returns : A string.
 Args    : If an arg is provided, it will replace the existing
        accession_number in the object.
</pre> <h3><b>primary_id()</b></h3>
<pre> Title   : primary_id()
 Usage   : $unique_implementation_key = $obj-&gt;primary_id(); _or_
           $unique_implementation_key = $obj-&gt;primary_id($new_prim_id);
 Function: Returns the unique id for this object in this implementation.
        This allows implementations to manage their own object ids in a
        way the implementation can control clients can expect one id to
        map to one object. For sequences with no accession number, this
        method should return a stringified memory location.
 Returns : A string
 Args    : If an arg is provided, it will replace the existing
        primary_id in the object.
</pre> <h3><b>can_call_new()</b></h3>
<pre> Title   : can_call_new()
 Usage   : if( $obj-&gt;can_call_new ) {
             $newobj = $obj-&gt;new( %param );
         }
 Function: can_call_new returns 1 or 0 depending on whether an
        implementation allows new constructor to be called. If a new
        constructor is allowed, then it should take the followed hashed
        constructor list.
           $myobject-&gt;new( -qual =&gt; $quality_as_string,
                           -display_id  =&gt; $id,
                           -accession_number =&gt; $accession,
                           );
 Example :
 Returns : 1 or 0
 Args    :
</pre> <h3>qualat($position)</h3>
<pre> Title   : qualat($position)
 Usage   : $quality = $obj-&gt;qualat(10);
 Function: Return the quality value at the given location, where the
        first value is 1 and the number is inclusive, ie 1-2 are the first
        two bases of the sequence. Start cannot be larger than end but can
        be equal.
 Returns : A scalar.
 Args    : A position.
</pre> <h2>Optional Implementation Functions</h2>
<p>The following functions rely on the above functions. A implementing class does not need to provide these functions, as they will be provided by this class, but is free to override these functions.</p>
<p>All of <b>revcom()</b>, <b>trunc()</b>, and <b>translate()</b> create new sequence objects. They will call <b>new()</b> on the class of the sequence object instance passed as argument, unless <b>can_call_new()</b> returns FALSE. In the latter case a Bio::PrimarySeq object will be created. Implementors which really want to control how objects are created (eg, for object persistence over a database, or objects in a CORBA framework), they are encouraged to override these methods</p> <h3>revcom</h3>
<pre> Title   : revcom
 Usage   : @rev = @{$qual-&gt;revcom()};
 Function: Produces a new Bio::Seq::QualI implementing object which
        is reversed from the original quality array.
        The id is the same id as the original sequence, and the accession number
        is also identical. If someone wants to track that this sequence has
        been reversed, it needs to define its own extensions
        To do an inplace edit of an object you can go:
        $qual = $qual-&gt;revcom();
        This of course, causes Perl to handle the garbage collection of the old
        object, but it is roughly speaking as efficient as an inplace edit.
 Returns : A new (fresh) Bio::Seq::PrimaryQualI object
 Args    : none
</pre> <h3><b>trunc()</b></h3>
<pre> Title   : trunc
 Usage   : $subseq = $myseq-&gt;trunc(10,100);
 Function: Provides a truncation of a sequence,
 Returns : a fresh Bio::Seq::QualI implementing object
 Args    : Two integers denoting first and last base of the sub-sequence.
</pre> <h3><b>translate()</b></h3>
<pre> Title   : translate()
 Usage   : $protein_seq_obj = $dna_seq_obj-&gt;translate
           #if full CDS expected:
           $protein_seq_obj = $cds_seq_obj-&gt;translate(undef,undef,undef,undef,1);
 Function: Completely useless in this interface.
 Returns : Nothing.
 Args    : Nothing.
</pre> <h3><b>id()</b></h3>
<pre> Title   : id()
 Usage   : $id = $qual-&gt;id()
 Function: ID of the quality. This should normally be (and actually is in
           the implementation provided here) just a synonym for display_id().
 Example :
 Returns : A string.
 Args    :
</pre> <h3><b>length()</b></h3>
<pre> Title   : length()
 Usage   : $length = $qual-&gt;length();
 Function: Return the length of the array holding the quality values.
        Under most circumstances, this should match the number of quality
        values but no validation is done when the PrimaryQual object is
        constructed and non-digits could be put into this array. Is this a
        bug? Just enough rope...
 Returns : A scalar (the number of elements in the quality array).
 Args    : None.
</pre> <h3><b>desc()</b></h3>
<pre> Title   : desc()
 Usage   : $qual-&gt;desc($newval);
           $description = $seq-&gt;desc();
 Function: Get/set description text for a qual object
 Example :
 Returns : value of desc
 Args    : newvalue (optional)
</pre> <h2>Private functions</h2>
<p>These are some private functions for the PrimarySeqI interface. You do not need to implement these functions</p> <h3>_attempt_to_load_Seq</h3>
<pre> Title   : _attempt_to_load_Seq
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre>
