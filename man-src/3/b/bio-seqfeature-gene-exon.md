---
title: "Bio::SeqFeature::Gene::Exon(3)"
name: "bio-seqfeature-gene-exon"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-exon/"
description: "Bio::SeqFeature::Gene::Exon – a feature representing an exon"
---

<p>Bio::SeqFeature::Gene::Exon – a feature representing an exon</p> <h2>SYNOPSIS</h2>
<pre><code>    # obtain an exon instance $exon somehow
    print "exon from ", $exon-&gt;start(), " to ", $exon-&gt;end(),
          " on seq ", $exon-&gt;seq_id(), ", strand ", $exon-&gt;strand(),
          ", encodes the peptide sequence ", 
          $exon-&gt;cds()-&gt;translate()-&gt;seq(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a feature representing an exon by implementing the Bio::SeqFeature::Gene::ExonI interface. By default an Exon is coding. Supply -is_coding =&gt; 0 to the constructor or call $exon-&gt;<b>is_coding</b>(0) otherwise.</p>
<p>Apart from that, this class also implements Bio::SeqFeatureI by inheriting off Bio::SeqFeature::Generic.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp@gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>is_coding</h3>
<pre> Title   : is_coding
 Usage   : if($exon-&gt;is_coding()) {
                   # do something
           }
           if($is_utr) {
               $exon-&gt;is_coding(0);
           }
 Function: Get/set whether or not the exon codes for amino acid.
 Returns : TRUE if the object represents a feature translated into protein,
           and FALSE otherwise.
 Args    : A boolean value on set.
</pre> <h3>primary_tag</h3>
<pre> Title   : primary_tag
 Usage   : $tag = $feat-&gt;primary_tag()
           $feat-&gt;primary_tag('exon')
 Function: Get/set the primary tag for the exon feature.
           This method is overridden here in order to allow only for
           tag values following a certain convention. For consistency reasons,
           the tag value must either contain the string 'exon' or the string
           'utr' (both case-insensitive). In the case of 'exon', a string
           describing the type of exon may be appended or prefixed. Presently,
           the following types are allowed: initial, internal, and terminal
           (all case-insensitive). 
           If the supplied tag value matches 'utr' (case-insensitive),
           is_coding() will automatically be set to FALSE, and to TRUE
           otherwise.
 Returns : A string.
 Args    : A string on set.
</pre> <h3>location</h3>
<pre> Title   : location
 Usage   : my $location = $exon-&gt;location()
 Function: Returns a location object suitable for identifying the location 
           of the exon on the sequence or parent feature.
           This method is overridden here to restrict allowed location types
           to non-compound locations.
 Returns : Bio::LocationI object
 Args    : none
</pre> <h3>cds</h3>
<pre> Title   : cds()
 Usage   : $cds = $exon-&gt;cds();
 Function: Get the coding sequence of the exon as a sequence object.
           The sequence of the returned object is prefixed by Ns (lower case)
           if the frame of the exon is defined and different from zero. The
           result is that the first base starts a codon (frame 0).
           This implementation returns undef if the particular exon is
           not translated to protein, i.e., is_coding() returns FALSE. Undef
           will also be returned if no sequence is attached to this exon
           feature.
 Returns : A Bio::PrimarySeqI implementing object.
 Args    :
</pre>
