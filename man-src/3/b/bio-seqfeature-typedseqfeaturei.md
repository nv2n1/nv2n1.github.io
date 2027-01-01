---
title: "Bio::SeqFeature::TypedSeqFeatureI(3)"
name: "bio-seqfeature-typedseqfeaturei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-typedseqfeaturei/"
description: "Bio::SeqFeature::TypedSeqFeatureI – a strongly typed SeqFeature"
---

<p>Bio::SeqFeature::TypedSeqFeatureI – a strongly typed SeqFeature</p> <h2>SYNOPSIS</h2>
<pre><code>   # get Sequence Features in some manner, eg
   # from a Sequence object
    foreach $sf ( $seq-&gt;get_SeqFeatures() ) {
        # all sequence features must have primary_tag() return a string
        $type_as_string = $sf-&gt;primary_tag();
        if( $sf-&gt;isa("Bio::SeqFeature::TypedSeqFeatureI") ) {
            $ot = $sf-&gt;ontology_term();
            print "Ontology identifier:",$ot-&gt;identifier(),
                  " name:",$ot-&gt;name(),
                  " Description:",$ot-&gt;description(),"\n";
        } else {
            print "Sequence Feature does not have an ontology type\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes the extension of SeqFeatureI to being a strongly typed SeqFeature.</p>
<p>Bio::SeqFeature::TypedSeqFeatureI extends the Bio::SeqFeatureI interface (ie, a TypedSeqFeatureI feature must also implement all the Bio::SeqFeatureI interface as well).</p>
<p>It is suggested that the <b>primary_tag()</b> method of SeqFeatureI return the same as the <b>ontology_term()</b>-&gt;<b>name()</b> of the OntologyTypedI (ie, the &quot;string&quot; name of the ontology type is used as the primary tag), but this should not be assumed by client code as they are scenarios where one would like to maintain the difference.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email - please email the BioPerl mailing list above.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>ontology_term</h3>
<pre>  Title   : ontology_term
  Usage   : my $ot = $seqfeature-&gt;ontology_term()
  Returns : a Bio::Ontology::TermI compliant object
  Args    : none
  Status  : public
</pre>
<p>This method returns the ontology term for a strongly typed sequence feature.</p>
