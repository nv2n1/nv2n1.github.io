---
title: "Bio::SeqIO::game::seqHandler(3)"
name: "bio-seqio-game-seqhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-game-seqhandler/"
description: "Bio::SeqIO::game::seqHandler – a class for handling game-XML sequences"
---

<p>Bio::SeqIO::game::seqHandler -- a class for handling game-XML sequences</p> <h2>SYNOPSIS</h2>
<pre><code>This modules is not used directly</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqIO::game::seqHandler processes all of the sequences associated with a game record and, via feature handlers, processes the associated annotations</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $seqHandler = Bio::SeqIO::game::seqHandler-&gt;new($seq, $ann, $comp, $map, $src )
 Function: constructor method to create a sequence handler
 Returns : a sequence handler object
 Args    : $seq  -- an XML sequence element
           $ann  -- a ref. to a list of &lt;annotation&gt; elements
           $comp -- a ref. to a list of &lt;computational_analysis&gt; elements (not used yet)
           $map  -- a &lt;map_position&gt; element
           $src  -- a flag to indicate that the sequence already has a source feature
</pre> <h3>convert</h3>
<pre> Title   : convert
 Usage   : @seqs = $seqHandler-&gt;convert
 Function: converts the main XML sequence element and associated annotations to Bio::
 Returns : a ref. to a an array containing the sequence object and a ref. to a list of  features
 Args    : none
 Note    : The features and sequence are kept apart to facilitate downstream filtering of features
</pre> <h3>_order_feats</h3>
<pre> Title   : _order_feats
 Usage   : $self-&gt;_order_feats( $self-&gt;{seq_h} )
 Function: an internal method to ensure the source feature comes first
           and keep gene, mRNA and CDS features together 
 Returns : a ref. to an array containing the sequence object and a ref. to a list of  features 
 Args    : a ref. to a hash of sequences
</pre> <h3>_add_seq</h3>
<pre> Title   : _add_seq
 Usage   : $self-&gt;_add_seq($seq_element)
 Function: an internal method to process the sequence elements
 Returns : nothing
 Args    : a sequence element
</pre> <h3>_map_position</h3>
<pre> Title   : _map_position
 Usage   : $self-&gt;_map_position($map_posn_element)
 Function: an internal method to process the &lt;map_position&gt; element
 Returns : nothing
 Args    : a map_position element
</pre> <h3>_annotation</h3>
<pre> Title   : _annotation
 Usage   : $self-&gt;_annotation($annotation_element)
 Function: an internal method to process &lt;annotation&gt; elements
 Returns : nothing
 Args    : an annotation element
</pre> <h3>_seq</h3>
<pre> Title   : _seq
 Usage   : my $seq = $self-&gt;_seq
 Function: an internal sequence getter/setter
 Returns : a Bio::RichSeq object
 Args    : a sequence ID
</pre> <h3>_feat_handler</h3>
<pre> Title   : _feat_handler
 Usage   : my $featHandler = $self-&gt;_featHandler
 Function: an internal getter/setter for feature handling objects 
 Returns : a Bio::SeqIO::game::featHandler object
 Args    : none
</pre>
