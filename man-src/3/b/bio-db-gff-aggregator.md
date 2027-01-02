---
title: "Bio::DB::GFF::Aggregator(3)"
name: "bio-db-gff-aggregator"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator/"
description: "Bio::DB::GFF::Aggregator – Aggregate GFF groups into composite features"
---

<p>Bio::DB::GFF::Aggregator -- Aggregate GFF groups into composite features</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::GFF;
 my $agg1 = Bio::DB::GFF::Aggregator-&gt;new(-method       =&gt; 'cistron',
                                          -main_method  =&gt; 'locus',
                                          -sub_parts    =&gt; ['allele','variant']
                                         );
 my $agg2 = Bio::DB::GFF::Aggregator-&gt;new(-method       =&gt; 'splice_group',
                                          -sub_parts    =&gt; 'transcript');
 my $db      = Bio::DB::GFF-&gt;new( -adaptor    =&gt; 'dbi:mysql',
                                  -aggregator =&gt; [$agg1,$agg2],
                                  -dsn        =&gt; 'dbi:mysql:elegans42',
                                 );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator is used to aggregate GFF groups into composite features. Each composite feature has a &quot;main part&quot;, the top-level feature, and a series of zero or more subparts, retrieved with the <b>sub_SeqFeature()</b> method. The aggregator class is designed to be subclassable, allowing a variety of GFF feature types to be supported.</p>
<p>The base Bio::DB::GFF::Aggregator class is generic, and can be used to create specific instances to be passed to the -aggregator argument of Bio::DB::GFF-&gt;<b>new()</b> call. The various subclasses of Bio::DB::GFF::Aggregator are tuned for specific common feature types such as clones, gapped alignments and transcripts.</p>
<p>Instances of Bio::DB::GFF::Aggregator have three attributes:</p>
<ul> <li>method <p>This is the GFF method field of the composite feature as a whole. For example, &quot;transcript&quot; may be used for a composite feature created by aggregating individual intron, exon and UTR features.</p> </li> <li>main method <p>Sometimes GFF groups are organized hierarchically, with one feature logically containing another. For example, in the C. elegans schema, methods of type &quot;Sequence:curated&quot; correspond to regions covered by curated genes. There can be zero or one main methods.</p> </li> <li>subparts <p>This is a list of one or more methods that correspond to the component features of the aggregates. For example, in the C. elegans database, the subparts of transcript are &quot;intron&quot;, &quot;exon&quot; and &quot;CDS&quot;.</p> </li>
</ul>
<p>Aggregators have two main methods that can be overridden in subclasses:</p>
<ul> <li><b>disaggregate()</b> <p>This method is called by the Adaptor object prior to fetching a list of features. The method is passed an associative array containing the [method,source] pairs that the user has requested, and it returns a list of raw features that it would like the adaptor to fetch.</p> </li> <li><b>aggregate()</b> <p>This method is called by the Adaptor object after it has fetched features. The method is passed a list of raw features and is expected to add its composite features to the list.</p> </li>
</ul>
<p>The <b>disaggregate()</b> and <b>aggregate()</b> methods provided by the base Aggregator class should be sufficient for many applications. In this case, it suffices for subclasses to override the following methods:</p>
<ul> <li><b>method()</b> <p>Return the default method for the composite feature as a whole.</p> </li> <li><b>main_name()</b> <p>Return the default main method name.</p> </li> <li><b>part_names()</b> <p>Return a list of subpart method names.</p> </li>
</ul>
<p>Provided that <b>method()</b> and <b>part_names()</b> are overridden (and optionally <b>main_name()</b> as well), then the bare name of the aggregator subclass can be passed to the -aggregator of Bio::DB::GFF-&gt;<b>new()</b>. For example, this is a small subclass that will aggregate features of type &quot;allele&quot; and &quot;polymorphism&quot; into an aggregate named &quot;mutant&quot;:</p>

<pre>  package Bio::DB::GFF::Aggregator::mutant;
  use strict;
  use Bio::DB::GFF::Aggregator;
  use base qw(Bio::DB::GFF::Aggregator);
  sub method { 'mutant' }
  sub part_names {
    return qw(allele polymorphism);
  }
  1;
</pre>
<p>Once installed, this aggregator can be passed to Bio::DB::GFF-&gt;<b>new()</b> by name like so:</p>

<pre> my $db      = Bio::DB::GFF-&gt;new( -adaptor    =&gt; 'dbi:mysql',
                                  -aggregator =&gt; 'mutant',
                                  -dsn        =&gt; 'dbi:mysql:elegans42',
                                 );
</pre> <h2>API</h2>
<p>The remainder of this document describes the public and private methods implemented by this module.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $a = Bio::DB::GFF::Aggregator-&gt;new(@args)
 Function: create a new aggregator
 Returns : a Bio::DB::GFF::Aggregator object
 Args    : see below
 Status  : Public
</pre>
<p>This is the constructor for Bio::DB::GFF::Aggregator. Named arguments are as follows:</p>

<pre>  -method           the method for the composite feature
  -main_method      the top-level raw feature, if any
  -sub_parts        the list of raw features that will form the subparts
                    of the composite feature (array reference or scalar)
</pre> <h3>disaggregate</h3>
<pre> Title   : disaggregate
 Usage   : $a-&gt;disaggregate($types,$factory)
 Function: disaggregate type list into components
 Returns : a true value if this aggregator should be called to reaggregate
 Args    : see below
 Status  : Public
</pre>
<p>This method is called to disaggregate a list of types into the set of low-level features to be retrieved from the GFF database. The list of types is passed as an array reference containing a series of [method,source] pairs. This method synthesizes a new set of [method,source] pairs, and appends them to the list of requested types, changing the list in situ.</p>
<p>Arguments:</p>

<pre>  $types           reference to an array of [method,source] pairs
  $factory         reference to the Adaptor object that is calling
                   this method
</pre>
<p>Note that the API allows <b>disaggregate()</b> to remove types from the type list. This feature is probably not desirable and may be deprecated in the future.</p> <h3>aggregate</h3>
<pre> Title   : aggregate
 Usage   : $features = $a-&gt;aggregate($features,$factory)
 Function: aggregate a feature list into composite features
 Returns : an array reference containing modified features
 Args    : see below
 Status  : Public
</pre>
<p>This method is called to aggregate a list of raw GFF features into the set of composite features. The method is called an array reference to a set of Bio::DB::GFF::Feature objects. It runs through the list, creating new composite features when appropriate. The method result is an array reference containing the composite features.</p>
<p>Arguments:</p>

<pre>  $features        reference to an array of Bio::DB::GFF::Feature objects
  $factory         reference to the Adaptor object that is calling
                   this method
</pre>
<p>NOTE: The reason that the function result contains the raw features as well as the aggregated ones is to allow queries like this one:</p>

<pre>  @features =  $segment-&gt;features('exon','transcript:curated');
</pre>
<p>Assuming that &quot;transcript&quot; is the name of an aggregated feature and that &quot;exon&quot; is one of its components, we do not want the transcript aggregator to remove features of type &quot;exon&quot; because the user asked for them explicitly.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $string = $a-&gt;method
 Function: get the method type for the composite feature
 Returns : a string
 Args    : none
 Status  : Protected
</pre>
<p>This method is called to get the method to be assigned to the composite feature once it is aggregated. It is called if the user did not explicitly supply a -method argument when the aggregator was created.</p>
<p>This is the method that should be overridden in aggregator subclasses.</p> <h3>main_name</h3>
<pre> Title   : main_name
 Usage   : $string = $a-&gt;main_name
 Function: get the method type for the &quot;main&quot; component of the feature
 Returns : a string
 Args    : none
 Status  : Protected
</pre>
<p>This method is called to get the method of the &quot;main component&quot; of the composite feature. It is called if the user did not explicitly supply a -main-method argument when the aggregator was created.</p>
<p>This is the method that should be overridden in aggregator subclasses.</p> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : @methods = $a-&gt;part_names
 Function: get the methods for the non-main various components of the feature
 Returns : a list of strings
 Args    : none
 Status  : Protected
</pre>
<p>This method is called to get the list of methods of the &quot;main component&quot; of the composite feature. It is called if the user did not explicitly supply a -main-method argument when the aggregator was created.</p>
<p>This is the method that should be overridden in aggregator subclasses.</p> <h3>require_whole_object</h3>
<pre> Title   : require_whole_object
 Usage   : $bool = $a-&gt;require_whole_object
 Function: see below
 Returns : a boolean flag
 Args    : none
 Status  : Internal
</pre>
<p>This method returns true if the aggregator should refuse to aggregate an object unless both its main part and its subparts are present.</p> <h3>match_sub</h3>
<pre> Title   : match_sub
 Usage   : $coderef = $a-&gt;match_sub($factory)
 Function: generate a code reference that will match desired features
 Returns : a code reference
 Args    : see below
 Status  : Internal
</pre>
<p>This method is used internally to generate a code sub that will quickly filter out the raw features that we're interested in aggregating. The returned sub accepts a Feature and returns true if we should aggregate it, false otherwise.</p> <h3>strict_match</h3>
<pre> Title   : strict_match
 Usage   : $strict = $a-&gt;strict_match
 Function: generate a hashref that indicates which subfeatures
           need to be tested strictly for matching sources before
           aggregating
 Returns : a hash ref
 Status  : Internal
</pre> <h3>components</h3>
<pre> Title   : components
 Usage   : @array= $a-&gt;components([$components])
 Function: get/set stored list of parsed raw feature types
 Returns : an array in list context, an array ref in scalar context
 Args    : new arrayref of feature types
 Status  : Internal
</pre>
<p>This method is used internally to remember the parsed list of raw features that we will aggregate. The need for this subroutine is seen when a user requests a composite feature of type &quot;clone:cosmid&quot;. This generates a list of components in which the source is appended to the method, like &quot;clone_left_end:cosmid&quot; and &quot;clone_right_end:cosmid&quot;. <b>components()</b> stores this information for later use.</p> <h3>get_part_names</h3>
<pre> Title   : get_part_names
 Usage   : @array = $a-&gt;get_part_names
 Function: get list of sub-parts for this type of feature
 Returns : an array
 Args    : none
 Status  : Internal
</pre>
<p>This method is used internally to fetch the list of feature types that form the components of the composite feature. Type names in the format &quot;method:source&quot; are recognized, as are &quot;method&quot; and Bio::DB::GFF::Typename objects as well. It checks instance variables first, and if not defined calls the <b>part_names()</b> method.</p> <h3>get_main_name</h3>
<pre> Title   : get_main_name
 Usage   : $string = $a-&gt;get_main_name
 Function: get the &quot;main&quot; method type for this feature
 Returns : a string
 Args    : none
 Status  : Internal
</pre>
<p>This method is used internally to fetch the type of the &quot;main part&quot; of the feature. It checks instance variables first, and if not defined calls the <b>main_name()</b> method.</p> <h3>get_method</h3>
<pre> Title   : get_method
 Usage   : $string = $a-&gt;get_method
 Function: get the method type for the composite feature
 Returns : a string
 Args    : none
 Status  : Internal
</pre>
<p>This method is used internally to fetch the type of the method that will be assigned to the composite feature once it is synthesized.</p> <h2>BUGS</h2>
<p>None known yet.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::Aggregator::alignment, Bio::DB::GFF::Aggregator::clone, Bio::DB::GFF::Aggregator::coding, Bio::DB::GFF::Aggregator::match, Bio::DB::GFF::Aggregator::processed_transcript, Bio::DB::GFF::Aggregator::transcript, Bio::DB::GFF::Aggregator::none</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
