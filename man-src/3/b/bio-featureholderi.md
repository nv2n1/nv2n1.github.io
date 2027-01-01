---
title: "Bio::FeatureHolderI(3)"
name: "bio-featureholderi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureholderi/"
description: "Bio::FeatureHolderI – the base interface an object with features must implement"
---

<p>Bio::FeatureHolderI – the base interface an object with features must implement</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::SeqIO;
    # get a feature-holding object somehow: for example, Bio::SeqI objects
    # have features
    my $seqio = Bio::SeqIO-&gt;new(-fh =&gt; \*STDIN, -format =&gt; 'genbank');
    while (my $seq = $seqio-&gt;next_seq()) {
        # $seq is-a Bio::FeatureHolderI, hence:
        my @feas = $seq-&gt;get_SeqFeatures();
        # each element is-a Bio::SeqFeatureI
        foreach my $fea (@feas) {
            # do something with the feature objects
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is the base interface that all feature-holding objects must implement.</p>
<p>Popular feature-holders are for instance Bio::Seq objects. Since Bio::SeqFeatureI defines a <b>sub_SeqFeature()</b> method, most Bio::SeqFeatureI implementations like Bio::SeqFeature::Generic will implement the feature holder interface as well.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>CONTRIBUTORS</h2>
<p>Steffen Grossmann [SG], grossman-at-molgen.mpg.de Mark A. Jensen, maj -at- fortinbras -dot- us</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>get_SeqFeatures()</b></h3>
<pre> Usage   : @feats = $obj-&gt;get_SeqFeatures()
 Function: Get the feature objects held by this feature holder.
 Example :
 Returns : an array of Bio::SeqFeatureI implementing objects
           if tag specified, return features having that tag
 Args    : [optional] scalar string (feature tag)
</pre> <h3><b>add_SeqFeature()</b></h3>
<pre> Usage   : $feat-&gt;add_SeqFeature($subfeat);
           $feat-&gt;add_SeqFeature($subfeat,'EXPAND')
 Function: Add a SeqFeature into the subSeqFeature array.
           with no 'EXPAND' qualifer, subfeat will be tested
           as to whether it lies inside the parent, and throw
           an exception if not.
           If EXPAND is used and the object implements Bio::RangeI
           (which is not guaranteed), the parent''s start/end/strand
           will be extended so that the new subFeature can be accomodated.
 Example :
 Returns : nothing
 Args    : a Bio::SeqFeatureI object
</pre> <h3><b>remove_SeqFeatures()</b></h3>
<pre> Usage   : $obj-&gt;remove_SeqFeatures
 Function: Removes all sub SeqFeatures.  If you want to remove only a subset,
           remove that subset from the returned array, and add back the rest.
 Returns : The array of Bio::SeqFeatureI implementing sub-features that was
           deleted from this feature.
 Args    : none
</pre> <h3>feature_count</h3>
<pre> Title   : feature_count
 Usage   : $obj-&gt;feature_count()
 Function: Return the number of SeqFeatures attached to a feature holder.
           This is before flattening a possible sub-feature tree.
           We provide a default implementation here that just counts
           the number of objects returned by get_SeqFeatures().
           Implementors may want to override this with a more
           efficient implementation.
 Returns : integer representing the number of SeqFeatures
 Args    : None
</pre>
<p>At some day we may want to expand this method to allow for a feature filter to be passed in.</p>
<p>Our default implementation allows for any number of additional arguments and will pass them on to <b>get_SeqFeatures()</b>. I.e., in order to support filter arguments, just support them in <b>get_SeqFeatures()</b>.</p> <h3>get_all_SeqFeatures</h3>
<pre> Title   : get_all_SeqFeatures
 Usage   :
 Function: Get the flattened tree of feature objects held by this
           feature holder. The difference to get_SeqFeatures is that
           the entire tree of sub-features will be flattened out.
           We provide a default implementation here, so implementors
           don''t necessarily need to implement this method.
 Example :
 Returns : an array of Bio::SeqFeatureI implementing objects
 Args    : none
</pre>
<p>At some day we may want to expand this method to allow for a feature filter to be passed in.</p>
<p>Our default implementation allows for any number of additional arguments and will pass them on to any invocation of <b>get_SeqFeatures()</b>, wherever a component of the tree implements FeatureHolderI. I.e., in order to support filter arguments, just support them in <b>get_SeqFeatures()</b>.</p>
