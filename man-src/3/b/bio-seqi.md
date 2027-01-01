---
title: "Bio::SeqI(3)"
name: "bio-seqi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqi/"
description: "Bio::SeqI – [Developers] Abstract Interface of Sequence (with features)"
---

<p>Bio::SeqI – [Developers] Abstract Interface of Sequence (with features)</p> <h2>SYNOPSIS</h2>
<pre><code>    # Bio::SeqI is the interface class for sequences.
    # If you are a newcomer to bioperl, you should
    # start with Bio::Seq documentation. This
    # documentation is mainly for developers using
    # Bioperl.
    # Bio::SeqI implements Bio::PrimarySeqI
    $seq      = $seqobj-&gt;seq(); # actual sequence as a string
    $seqstr   = $seqobj-&gt;subseq(10,50);
    # Bio::SeqI has annotationcollections
    $ann      = $seqobj-&gt;annotation(); # annotation object
    # Bio::SeqI has sequence features
    # features must implement Bio::SeqFeatureI
    @features = $seqobj-&gt;get_SeqFeatures();     # just top level
    @features = $seqobj-&gt;get_all_SeqFeatures(); # descend into sub features</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqI is the abstract interface of annotated Sequences. These methods are those which you can be guaranteed to get for any Bio::SeqI. For most users of the package the documentation (and methods) in this class are not at useful - this is a developers only class which defines what methods have to be implemented by other Perl objects to comply to the Bio::SeqI interface. Go &quot;perldoc Bio::Seq&quot; or &quot;man Bio::Seq&quot; for more information.</p>
<p>There aren't many method here, because too many complicated functions here would prevent implementations which are just wrappers around a database or similar delayed mechanisms.</p>
<p>Most of the clever stuff happens inside the SeqFeatureI system.</p>
<p>A good reference implementation is Bio::Seq which is a pure perl implementation of this class with a lot of extra pieces for extra manipulation. However, if you want to be able to use any sequence object in your analysis, if you can do it just using these methods, then you know you will be future proof and compatible with other implementations of Seq.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_SeqFeatures</h3>
<pre> Title   : get_SeqFeatures
 Usage   : my @feats = $seq-&gt;get_SeqFeatures();
 Function: retrieve just the toplevel sequence features attached to this seq
 Returns : array of Bio::SeqFeatureI objects
 Args    : none
</pre>
<p>This method comes through extension of Bio::FeatureHolderI. See Bio::FeatureHolderI and Bio::SeqFeatureI for more information.</p> <h3>get_all_SeqFeatures</h3>
<pre> Title   : get_all_SeqFeatures
 Usage   : my @feats = $seq-&gt;get_all_SeqFeatures();
 Function: returns all SeqFeatures, including sub SeqFeatures
 Returns : an array of Bio::SeqFeatureI objects
 Args    : none
</pre>
<p>This method comes through extension of Bio::FeatureHolderI. See Bio::FeatureHolderI and Bio::SeqFeatureI for more information.</p> <h3>feature_count</h3>
<pre> Title   : feature_count
 Usage   : my $count = $seq-&gt;feature_count();
 Function: Return the number of SeqFeatures attached to a sequence
 Returns : integer representing the number of SeqFeatures
 Args    : none
</pre>
<p>This method comes through extension of Bio::FeatureHolderI. See Bio::FeatureHolderI for more information.</p> <h3>seq</h3>
<pre> Title   : seq
 Usage   : my $string = $seq-&gt;seq();
 Function: Retrieves the sequence string for the sequence object
 Returns : string
 Args    : none
</pre> <h3>write_GFF</h3>
<pre> Title   : write_GFF
 Usage   : $seq-&gt;write_GFF(\*FILEHANDLE);
 Function: Convenience method to write out all the sequence features
           in GFF format to the provided filehandle (STDOUT by default)
 Returns : none
 Args    : [optional] filehandle to write to (default is STDOUT)
</pre> <h3>annotation</h3>
<pre> Title   : annotation
 Usage   : my $ann = $seq-&gt;annotation($seq_obj);
 Function: retrieve the attached annotation object
 Returns : Bio::AnnotationCollectionI or none;
</pre>
<p>See Bio::AnnotationCollectionI and Bio::Annotation::Collection for more information. This method comes through extension from Bio::AnnotatableI.</p> <h3>species</h3>
<pre> Title   : species
 Usage   :
 Function: Gets or sets the species
 Example : my $species = $seq-&gt;species();
 Returns : Bio::Species object
 Args    : Bio::Species object or none;
</pre>
<p>See Bio::Species for more information</p> <h3>primary_seq</h3>
<pre> Title   : primary_seq
 Usage   : my $primaryseq = $seq-&gt;primary_seq($newval)
 Function: Retrieve the underlying Bio::PrimarySeqI object if available.
           This is in the event one has a sequence with lots of features
           but want to be able to narrow the object to just one with
           the basics of a sequence (no features or annotations).
 Returns : Bio::PrimarySeqI
 Args    : Bio::PrimarySeqI or none;
</pre>
<p>See Bio::PrimarySeqI for more information</p>
