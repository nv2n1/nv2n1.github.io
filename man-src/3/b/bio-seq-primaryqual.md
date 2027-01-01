---
title: "Bio::Seq::PrimaryQual(3)"
name: "bio-seq-primaryqual"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-primaryqual/"
description: "Bio::Seq::PrimaryQual – Bioperl lightweight Quality Object"
---

<p>Bio::Seq::PrimaryQual – Bioperl lightweight Quality Object</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Seq::PrimaryQual;
 # you can use either a space-delimited string for quality
 my $string_quals = "10 20 30 40 50 40 30 20 10";
 my $qualobj = Bio::Seq::PrimaryQual-&gt;new(
     -qual             =&gt; $string_quals,
     -id               =&gt; 'QualityFragment-12',
     -accession_number =&gt; 'X78121',
 );
 # _or_ you can use an array of quality values
 my @q2 = split/ /,$string_quals;
 $qualobj = Bio::Seq::PrimaryQual-&gt;new(
     -qual              =&gt; \@q2,
     -primary_id        =&gt; 'chads primary_id',
     -desc              =&gt; 'chads desc',
     -accession_number  =&gt; 'chads accession_number',
     -id                =&gt; 'chads id'
 );
 # to get the quality values out:
 my @quals = @{$qualobj-&gt;qual()};
 # to give _new_ quality values
 my $newqualstring = "50 90 1000 20 12 0 0";
 $qualobj-&gt;qual($newqualstring);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a mechanism for storing quality values. Much more useful as part of Bio::Seq::Quality where these quality values are associated with the sequence information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email bioinformatics@dieselwurks.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>new()</b></h3>
<pre> Title   : new()
 Usage   : $qual = Bio::Seq::PrimaryQual-&gt;new(
               -qual             =&gt; '10 20 30 40 50 50 20 10',
               -id               =&gt; 'human_id',
               -accession_number =&gt; 'AL000012',
           );
 Function: Returns a new Bio::Seq::PrimaryQual object from basic 
           constructors, being a string _or_ a reference to an array for the
           sequence and strings for id and accession_number. Note that you
           can provide an empty quality string.
 Returns : a new Bio::Seq::PrimaryQual object
</pre> <h3><b>qual()</b></h3>
<pre> Title   : qual()
 Usage   : @quality_values  = @{$obj-&gt;qual()};
 Function: Get or set the quality as a reference to an array containing the
           quality values. An error is generated if the quality scores are
           invalid, see validate_qual().
 Returns : A reference to an array.
</pre> <h3><b>seq()</b></h3>
<pre> Title    : seq()
 Usager   : $sequence = $obj-&gt;seq();
 Function : Returns the quality numbers as a space-separated string.
 Returns  : Single string.
 Args     : None.
</pre> <h3>validate_qual($qualstring)</h3>
<pre> Title   : validate_qual($qualstring)
 Usage   : print(&quot;Valid.&quot;) if { &amp;validate_qual($self, $quality_string); }
 Function: Test that the given quality string is valid. It is expected to
           contain space-delimited numbers that can be parsed using split /\d+/.
           However, this validation takes shortcuts and only tests that the
           string contains characters valid in numbers: 0-9 . eE +-
           Note that empty quality strings are valid too.
 Returns : 1 for a valid sequence, 0 otherwise
 Args    : - Scalar containing the quality string to validate.
           - Boolean to optionally throw an error if validation failed
</pre> <h3>subqual($start,$end)</h3>
<pre> Title   : subqual($start,$end)
 Usage   : @subset_of_quality_values = @{$obj-&gt;subqual(10,40)};
 Function: returns the quality values from $start to $end, where the
           first value is 1 and the number is inclusive, ie 1-2 are the
           first two bases of the sequence. Start cannot be larger than
           end but can be equal.
 Returns : A reference to an array.
 Args    : a start position and an end position
</pre> <h3><b>display_id()</b></h3>
<pre> Title   : display_id()
 Usage   : $id_string = $obj-&gt;display_id();
 Function: returns the display id, aka the common name of the Quality
           object.
           The semantics of this is that it is the most likely string to be
           used as an identifier of the quality sequence, and likely to have
           &quot;human&quot; readability.  The id is equivalent to the ID field of the
           GenBank/EMBL databanks and the id field of the Swissprot/sptrembl
           database. In fasta format, the &gt;(\S+) is presumed to be the id,
           though some people overload the id to embed other information.
           Bioperl does not use any embedded information in the ID field,
           and people are encouraged to use other mechanisms (accession
           field for example, or extending the sequence object) to solve
           this. Notice that $seq-&gt;id() maps to this function, mainly for
           legacy/convience issues
 Returns : A string
 Args    : None
</pre> <h3><b>header()</b></h3>
<pre> Title   : header()
 Usage   : $header = $obj-&gt;header();
 Function: Get/set the header that the user wants printed for this
     quality object.
 Returns : A string
 Args    : None
</pre> <h3><b>accession_number()</b></h3>
<pre> Title   : accession_number()
 Usage   : $unique_biological_key = $obj-&gt;accession_number();
 Function: Returns the unique biological id for a sequence, commonly
        called the accession_number. For sequences from established
        databases, the implementors should try to use the correct
        accession number. Notice that primary_id() provides the unique id
        for the implementation, allowing multiple objects to have the same
        accession number in a particular implementation. For sequences
        with no accession number, this method should return &quot;unknown&quot;.
 Returns : A string
 Args    : None
</pre> <h3><b>primary_id()</b></h3>
<pre> Title   : primary_id()
 Usage   : $unique_implementation_key = $obj-&gt;primary_id();
 Function: Returns the unique id for this object in this implementation.
        This allows implementations to manage their own object ids in a
        way the implementation can control clients can expect one id to
        map to one object. For sequences with no accession number, this
        method should return a stringified memory location.
 Returns : A string
 Args    : None
</pre> <h3><b>desc()</b></h3>
<pre> Title   : desc()
 Usage   : $qual-&gt;desc($newval);
           $description = $qual-&gt;desc();
 Function: Get/set description text for a qual object
 Example :
 Returns : Value of desc
 Args    : newvalue (optional)
</pre> <h3><b>id()</b></h3>
<pre> Title   : id()
 Usage   : $id = $qual-&gt;id();
 Function: Return the ID of the quality. This should normally be (and
           actually is in the implementation provided here) just a synonym
           for display_id().
 Returns : A string.
 Args    : None.
</pre> <h3><b>length()</b></h3>
<pre> Title   : length()
 Usage   : $length = $qual-&gt;length();
 Function: Return the length of the array holding the quality values.
           Under most circumstances, this should match the number of quality
           values but no validation is done when the PrimaryQual object is
           constructed and non-digits could be put into this array. Is this
           a bug? Just enough rope...
 Returns : A scalar (the number of elements in the quality array).
 Args    : None.
</pre> <h3><b>qualat()</b></h3>
<pre> Title   : qualat
 Usage   : $quality = $obj-&gt;qualat(10);
 Function: Return the quality value at the given location, where the
           first value is 1 and the number is inclusive, ie 1-2 are the first
           two bases of the sequence. Start cannot be larger than end but can
           be equal.
 Returns : A scalar.
 Args    : A position.
</pre> <h3><b>to_string()</b></h3>
<pre> Title   : to_string()
 Usage   : $quality = $obj-&gt;to_string();
 Function: Return a textual representation of what the object contains.
           For this module, this function will return:
                qual
                display_id
                accession_number
                primary_id
                desc
                id
                length
 Returns : A scalar.
 Args    : None.
</pre>
