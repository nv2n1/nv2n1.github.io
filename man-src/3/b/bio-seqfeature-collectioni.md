---
title: "Bio::SeqFeature::CollectionI(3)"
name: "bio-seqfeature-collectioni"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-collectioni/"
description: "Bio::SeqFeature::CollectionI – An interface for a collection of SeqFeatureI objects."
---

<p>Bio::SeqFeature::CollectionI – An interface for a collection of SeqFeatureI objects.</p> <h2>SYNOPSIS</h2>
<p># get a Bio::SeqFeature::CollectionI somehow # perhaps a Bio::SeqFeature::Collection</p><pre><code>    use Bio::SeqFeature::Collection;
    my $collection = Bio::SeqFeature::Collection-&gt;new();
    $collection-&gt;add_features(\@featurelist);
    $collection-&gt;features(-attributes =&gt; 
                          [ { 'location' =&gt; Bio::Location::Simple-&gt;new
                                  (-start=&gt; 1, -end =&gt; 300) ,
                                  'overlaps' }]);</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes the basic methods needed for a collection of Sequence Features.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>add_features</h3>
<pre> Title   : add_features
 Usage   : $collection-&gt;add_features(\@features);
 Function:
 Returns : number of features added
 Args    : arrayref of Bio::SeqFeatureI objects to index
</pre> <h3>features</h3>
<pre> Title   : features
 Usage   : my @f = $collection-&gt;features(@args);
 Returns : a list of Bio::SeqFeatureI objects
 Args    : see below
 Status  : public
</pre>
<p>This routine will retrieve features associated with this collection object. It can be used to return all features, or a subset based on their type, location, or attributes.</p>

<pre>  -types     List of feature types to return.  Argument is an array
             of Bio::Das::FeatureTypeI objects or a set of strings
             that can be converted into FeatureTypeI objects.
  -callback   A callback to invoke on each feature.  The subroutine
              will be passed to each Bio::SeqFeatureI object in turn.
  -attributes A hash reference containing attributes to match.
</pre>
<p>The -attributes argument is a hashref containing one or more attributes to match against:</p>

<pre>  -attributes =&gt; { Gene =&gt; 'abc-1',
                   Note =&gt; 'confirmed' }
</pre>
<p>Attribute matching is simple exact string matching, and multiple attributes are ANDed together. See Bio::DB::ConstraintsI for a more sophisticated take on this.</p>
<p>If one provides a callback, it will be invoked on each feature in turn. If the callback returns a false value, iteration will be interrupted. When a callback is provided, the method returns undef.</p>
