---
title: "Bio::SeqFeature::PositionProxy(3)"
name: "bio-seqfeature-positionproxy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-positionproxy/"
description: "Bio::SeqFeature::PositionProxy – handle features when truncation/revcom sequences span a feature"
---

<p>Bio::SeqFeature::PositionProxy – handle features when truncation/revcom sequences span a feature</p> <h2>SYNOPSIS</h2>
<pre><code>   $proxy = Bio::SeqFeature::PositionProxy-&gt;new( -loc =&gt; $loc,
                                                 -parent =&gt; $basefeature);
   $seq-&gt;add_SeqFeature($feat);</code></pre><h2>DESCRIPTION</h2>
<p>PositionProxy is a Proxy Sequence Feature to handle truncation and revcomp without duplicating all the data within the sequence features. It holds a new location for a sequence feature and the original feature it came from to provide the additional annotation information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Ewan Birney &lt;birney@sanger.ac.uk&gt;</p> <h2>DEVELOPERS</h2>
<p>This class has been written with an eye out of inheritance. The fields the actual object hash are:</p>

<pre>   _gsf_tag_hash  = reference to a hash for the tags
   _gsf_sub_array = reference to an array for sub arrays
   _gsf_start     = scalar of the start point
   _gsf_end       = scalar of the end point
   _gsf_strand    = scalar of the strand
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>location</h3>
<pre> Title   : location
 Usage   : my $location = $seqfeature-&gt;location()
 Function: returns a location object suitable for identifying location 
           of feature on sequence or parent feature  
 Returns : Bio::LocationI object
 Args    : none
</pre> <h3>parent</h3>
<pre> Title   : parent
 Usage   : my $sf = $proxy-&gt;parent()
 Function: returns the seqfeature parent of this proxy
 Returns : Bio::SeqFeatureI object
 Args    : none
</pre> <h3>start</h3>
<pre> Title   : start
 Usage   : $start = $feat-&gt;start
           $feat-&gt;start(20)
 Function: Get
 Returns : integer
 Args    : none
</pre> <h3>end</h3>
<pre> Title   : end
 Usage   : $end = $feat-&gt;end
           $feat-&gt;end($end)
 Function: get
 Returns : integer
 Args    : none
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $strand = $feat-&gt;strand()
           $feat-&gt;strand($strand)
 Function: get/set on strand information, being 1,-1 or 0
 Returns : -1,1 or 0
 Args    : none
</pre> <h3>attach_seq</h3>
<pre> Title   : attach_seq
 Usage   : $sf-&gt;attach_seq($seq)
 Function: Attaches a Bio::Seq object to this feature. This
           Bio::Seq object is for the *entire* sequence: ie
           from 1 to 10000
 Example :
 Returns : TRUE on success
 Args    :
</pre> <h3>seq</h3>
<pre> Title   : seq
 Usage   : $tseq = $sf-&gt;seq()
 Function: returns the truncated sequence (if there) for this
 Example :
 Returns : sub seq on attached sequence bounded by start &amp; end
 Args    : none
</pre> <h3>entire_seq</h3>
<pre> Title   : entire_seq
 Usage   : $whole_seq = $sf-&gt;entire_seq()
 Function: gives the entire sequence that this seqfeature is attached to
 Example :
 Returns :
 Args    :
</pre> <h3>seqname</h3>
<pre> Title   : seqname
 Usage   : $obj-&gt;seq_id($newval)
 Function: There are many cases when you make a feature that you
           do know the sequence name, but do not know its actual
           sequence. This is an attribute such that you can store
           the seqname.
           This attribute should *not* be used in GFF dumping, as
           that should come from the collection in which the seq
           feature was found.
 Returns : value of seqname
 Args    : newvalue (optional)
</pre> <h3>Proxies</h3>
<p>These functions chain back to the parent for all non sequence related stuff.</p> <h3>primary_tag</h3>
<pre> Title   : primary_tag
 Usage   : $tag = $feat-&gt;primary_tag()
 Function: Returns the primary tag for a feature,
           eg 'exon'
 Returns : a string 
 Args    : none
</pre> <h3>source_tag</h3>
<pre> Title   : source_tag
 Usage   : $tag = $feat-&gt;source_tag()
 Function: Returns the source tag for a feature,
           eg, 'genscan' 
 Returns : a string 
 Args    : none
</pre> <h3>has_tag</h3>
<pre> Title   : has_tag
 Usage   : $tag_exists = $self-&gt;has_tag('some_tag')
 Function: 
 Returns : TRUE if the specified tag exists, and FALSE otherwise
 Args    :
</pre> <h3>get_tag_values</h3>
<pre> Title   : get_tag_values
 Usage   : @values = $self-&gt;get_tag_values('some_tag')
 Function: 
 Returns : An array comprising the values of the specified tag.
 Args    :
</pre> <h3>get_all_tags</h3>
<pre> Title   : get_all_tags
 Usage   : @tags = $feat-&gt;get_all_tags()
 Function: gives all tags for this feature
 Returns : an array of strings
 Args    : none
</pre>
