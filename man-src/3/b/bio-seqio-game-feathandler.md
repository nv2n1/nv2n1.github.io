---
title: "Bio::SeqIO::game::featHandler(3)"
name: "bio-seqio-game-feathandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-game-feathandler/"
description: "Bio::SeqIO::game::featHandler – a class for handling feature elements"
---

<p>Bio::SeqIO::game::featHandler -- a class for handling feature elements</p> <h2>SYNOPSIS</h2>
<pre><code>This module is not used directly</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqIO::game::featHandler converts game XML &lt;annotation&gt; elements into flattened Bio::SeqFeature::Generic objects to be added to the sequence</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sheldon McKay</h2>
<p>Email mckays@cshl.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $featHandler = Bio::SeqIO::game::featHandler-&gt;new($seq, $seq_h, $ann_l)
 Function: creates an object to deal with sequence features 
 Returns : a handler object
 Args    : $seq   -- a Bio::SeqI compliant object
           $seq_h -- ref. to a hash of other sequences associated 
                     with the main sequence (proteins, etc)
           $ann_l -- ref. to a list of annotations
</pre> <h3>add_source</h3>
<pre> Title   : add_source
 Usage   : $featHandler-&gt;add_source($seq-&gt;length, \%tags);
 Function: creates a source feature
 Returns : a Bio::SeqFeature::Generic object 
 Args    : sequence length and a ref. to a hash of tag/value attributes
</pre> <h3>has_gene</h3>
<pre> Title   : has_gene
 Usage   : my $gene = $self-&gt;_has_gene($gene, $gname, $id)
 Function: method to get/set the current gene feature
 Returns : a Bio::SeqFeature::Generic object (if there is a gene)
 Args    : (optional)
           $gene  -- an XML element for the annotation
           $gname -- gene name
           $id    -- gene ID (not always the same as the name)
</pre> <h3>_has_CDS</h3>
<pre> Title   : _has_CDS
 Usage   : my $cds = $self-&gt;_has_CDS
 Function: internal getter/setter for CDS features
 Returns : a Bio::SeqFeature::Generic transcript object (or nothing)
 Args    : a Bio::SeqFeature::Generic transcript feature
</pre> <h3>add_annotation</h3>
<pre> Title   : add_annotation
 Usage   : $featHandler-&gt;add_annotation($seq, $type, $id, $tags, $feats)
 Function: converts a containment hierarchy into an ordered list of flat features
 Returns : nothing
 Args    : $seq   -- a Bio::SeqI compliant object
           $type  -- the annotation type
           $id    -- the anotation ID
           $tags  -- ref. to a hash of tag/value attributes
           $feats -- ref to an array of Bio::SeqFeature::Generic objects
</pre> <h3>_add_generic_annotation</h3>
<pre> Title   : _add_generic_annotation
 Usage   : $self-&gt;_add_generic_annotation($seq, $type, $id, $tags, $feats)
 Function: an internal method to handle non-gene annotations
 Returns : nothing
 Args    : $seq   -- a Bio::SeqI compliant object
           $type  -- the annotation type
           $id    -- the anotation ID
           $tags  -- ref. to a hash of tag/value attributes
           $feats -- ref to an array of Bio::SeqFeature::Generic objects
</pre> <h3>feature_set</h3>
<pre> Title   : feature_set
 Usage   : push @feats, $featHandler-&gt;feature_set($id, $gname, $set, $anntype);
 Function: handles &lt;feature_span&gt; hierarchies (usually a transcript)
 Returns : a list of Bio::SeqFeature::Generic objects
 Args    : $id      -- ID of the feature set
           $gname   -- name of the gene
           $set     -- the &lt;feature_set&gt; object
           $anntype -- type of the parent annotation
</pre> <h3>_build_feature_set</h3>
<pre> Title   : _build_feature_set
 Usage   : $self-&gt;_build_feature_set($set, 1) # 1 flag means retain the exon as a subfeat
 Function: an internal method to process attributes and subfeats of a feature set
 Returns : nothing
 Args    : $set -- a &lt;feature_set&gt; element
           1    -- optional flag to retain exons as subfeats.  Otherwise, they will
                   be converted to sublocations of a parent CDS feature
</pre> <h3>_add_feature_span</h3>
<pre> Title   : _add_feature_span
 Usage   : $self-&gt;_add_feature_span($el, 1)
 Function: an internal method to process &lt;feature_span&gt; elements
 Returns : nothing
 Args    : $el -- a &lt;feature_span&gt; element
           1   -- an optional flag to retain exons as subfeatures
</pre> <h3>_add_CDS</h3>
<pre> Title   : _add_CDS
 Usage   : my $cds = $self-&gt;_add_CDS($transcript, $tags)
 Function: an internal method to create a CDS feature from a transcript feature
 Returns : a Bio::SeqFeature::Generic object
 Args    : $transcript -- a Bio::SeqFeature::Generic object for a transcript
           $tags       -- ref. to a hash of tag/value attributes
</pre>
