---
title: "Bio::SeqFeature::FeaturePair(3)"
name: "bio-seqfeature-featurepair"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-featurepair/"
description: "Bio::SeqFeature::FeaturePair – hold pair feature information e.g. blast hits"
---

<p>Bio::SeqFeature::FeaturePair – hold pair feature information e.g. blast hits</p> <h2>SYNOPSIS</h2>
<pre><code>    my $feat  = Bio::SeqFeature::FeaturePair-&gt;new(
        -feature1 =&gt; $f1,
        -feature2 =&gt; $f2,
    );
    # Bio::SeqFeatureI methods can be used
    my $start = $feat-&gt;start;
    my $end   = $feat-&gt;end;
    # Bio::FeaturePair methods can be used
    my $hstart = $feat-&gt;hstart;
    my $hend   = $feat-&gt;hend;
   my $feature1 = $feat-&gt;feature1;  # returns feature1 object</code></pre><h2>DESCRIPTION</h2>
<p>A sequence feature object where the feature is itself a feature on another sequence - e.g. a blast hit where residues 1-40 of a protein sequence SW:HBA_HUMAN has hit to bases 100 - 220 on a genomic sequence HS120G22. The genomic sequence coordinates are used to create one sequence feature $f1 and the protein coordinates are used to create feature $f2. A FeaturePair object can then be made</p>

<pre>    my $fp = Bio::SeqFeature::FeaturePair-&gt;new(
        -feature1 =&gt; $f1,   # genomic
        -feature2 =&gt; $f2,   # protein
    );
</pre>
<p>This object can be used as a standard Bio::SeqFeatureI in which case</p>

<pre>    my $gstart = $fp-&gt;start  # returns start coord on feature1 - genomic seq.
    my $gend   = $fp-&gt;end    # returns end coord on feature1.
</pre>
<p>In general standard Bio::SeqFeatureI method calls return information in feature1.</p>
<p>Data in the feature 2 object are generally obtained using the standard methods prefixed by h (for hit!)</p>

<pre>    my $pstart = $fp-&gt;hstart # returns start coord on feature2 = protein seq.
    my $pend   = $fp-&gt;hend   # returns end coord on feature2.
</pre>
<p>If you wish to swap feature1 and feature2 around :</p>

<pre>    $feat-&gt;invert
</pre>
<p>so...</p>

<pre>    $feat-&gt;start # etc. returns data in $feature2 object
</pre>
<p>No sub_SeqFeatures or tags can be stored in this object directly. Any features or tags are expected to be stored in the contained objects feature1, and feature2.</p> <h2>CONTACT</h2>
<p>Ewan Birney &lt;birney@sanger.ac.uk&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   :
 Function: Constructor for this module. Accepts the following parameters:
             -feature1   Bio::SeqFeatureI-compliant object
             -feature2   Bio::SeqFeatureI-compliant object
             -feature_factory  Bio::Factory::ObjectFactoryI compliant
                         object to be used when feature1 and/or feature2
                         are accessed without explicitly set before. This
                         is mostly useful for derived classes who want to
                         set their preferred class for feature objects.
 Example :
 Returns : 
 Args    : see above
</pre> <h3>feature1</h3>
<pre> Title   : feature1
 Usage   : $f = $featpair-&gt;feature1
           $featpair-&gt;feature1($feature)
 Function: Get/set for the query feature
 Returns : Bio::SeqFeatureI
 Args    : Bio::SeqFeatureI
</pre> <h3>feature2</h3>
<pre> Title   : feature2
 Usage   : $f = $featpair-&gt;feature2
           $featpair-&gt;feature2($feature)
 Function: Get/set for the hit feature
 Returns : Bio::SeqFeatureI
 Args    : Bio::SeqFeatureI
</pre> <h3>start</h3>
<pre> Title   : start
 Usage   : $start = $featpair-&gt;start
           $featpair-&gt;start(20)
 Function: Get/set on the start coordinate of feature1
 Returns : integer
 Args    : [optional] beginning of feature
</pre> <h3>end</h3>
<pre> Title   : end
 Usage   : $end = $featpair-&gt;end
           $featpair-&gt;end($end)
 Function: get/set on the end coordinate of feature1
 Returns : integer
 Args    : [optional] ending point of feature
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $strand = $feat-&gt;strand()
           $feat-&gt;strand($strand)
 Function: get/set on strand information, being 1,-1 or 0
 Returns : -1,1 or 0
 Args    : [optional] strand information to set
</pre> <h3>location</h3>
<pre> Title   : location
 Usage   : $location = $featpair-&gt;location
           $featpair-&gt;location($location)
 Function: Get/set location object (using feature1)
 Returns : Bio::LocationI object
 Args    : [optional] LocationI to store
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $score = $feat-&gt;score()
           $feat-&gt;score($score)
 Function: get/set on score information
 Returns : float
 Args    : none if get, the new value if set
</pre> <h3>frame</h3>
<pre> Title   : frame
 Usage   : $frame = $feat-&gt;frame()
           $feat-&gt;frame($frame)
 Function: get/set on frame information
 Returns : 0,1,2
 Args    : none if get, the new value if set
</pre> <h3>primary_tag</h3>
<pre> Title   : primary_tag
 Usage   : $ptag = $featpair-&gt;primary_tag
 Function: get/set on the primary_tag of feature1
 Returns : 0,1,2
 Args    : none if get, the new value if set
</pre> <h3>source_tag</h3>
<pre> Title   : source_tag
 Usage   : $tag = $feat-&gt;source_tag()
           $feat-&gt;source_tag('genscan');
 Function: Returns the source tag for a feature,
           eg, 'genscan' 
 Returns : a string 
 Args    : none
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
</pre> <h3>hseqname</h3>
<pre> Title   : hseqname
 Usage   : $featpair-&gt;hseqname($newval)
 Function: Get/set method for the name of
           feature2.
 Returns : value of $feature2-&gt;seq_id
 Args    : newvalue (optional)
</pre> <h3>hstart</h3>
<pre> Title   : hstart
 Usage   : $start = $featpair-&gt;hstart
           $featpair-&gt;hstart(20)
 Function: Get/set on the start coordinate of feature2
 Returns : integer
 Args    : none
</pre> <h3>hend</h3>
<pre> Title   : hend
 Usage   : $end = $featpair-&gt;hend
           $featpair-&gt;hend($end)
 Function: get/set on the end coordinate of feature2
 Returns : integer
 Args    : none
</pre> <h3>hstrand</h3>
<pre> Title   : hstrand
 Usage   : $strand = $feat-&gt;strand()
           $feat-&gt;strand($strand)
 Function: get/set on strand information, being 1,-1 or 0
 Returns : -1,1 or 0
 Args    : none
</pre> <h3>hscore</h3>
<pre> Title   : hscore
 Usage   : $score = $feat-&gt;score()
           $feat-&gt;score($score)
 Function: get/set on score information
 Returns : float
 Args    : none if get, the new value if set
</pre> <h3>hframe</h3>
<pre> Title   : hframe
 Usage   : $frame = $feat-&gt;frame()
           $feat-&gt;frame($frame)
 Function: get/set on frame information
 Returns : 0,1,2
 Args    : none if get, the new value if set
</pre> <h3>hprimary_tag</h3>
<pre> Title   : hprimary_tag
 Usage   : $ptag = $featpair-&gt;hprimary_tag
 Function: Get/set on the primary_tag of feature2
 Returns : 0,1,2
 Args    : none if get, the new value if set
</pre> <h3>hsource_tag</h3>
<pre> Title   : hsource_tag
 Usage   : $tag = $feat-&gt;hsource_tag()
           $feat-&gt;source_tag('genscan');
 Function: Returns the source tag for a feature,
           eg, 'genscan' 
 Returns : a string 
 Args    : none
</pre> <h3>invert</h3>
<pre> Title   : invert
 Usage   : $tag = $feat-&gt;invert
 Function: Swaps feature1 and feature2 around
 Returns : Nothing
 Args    : none
</pre> <h3>feature_factory</h3>
<pre> Title   : feature_factory
 Usage   : $obj-&gt;feature_factory($newval)
 Function: Get/set the feature object factory for this feature pair.
           The feature object factory will be used to create a feature
           object if feature1() or feature2() is called in get mode
           without having been set before.
           The default is an instance of Bio::Factory::ObjectFactory
           and hence allows the type to be changed dynamically at any
           time.
 Example : 
 Returns : The feature object factory in use (a 
           Bio::Factory::ObjectFactoryI compliant object)
 Args    : on set, a Bio::Factory::ObjectFactoryI compliant object
</pre>
