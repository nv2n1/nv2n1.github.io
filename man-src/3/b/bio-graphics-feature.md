---
title: "Bio::Graphics::Feature(3)"
name: "bio-graphics-feature"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-feature/"
description: "Bio::Graphics::Feature – A simple feature object for use with Bio::Graphics::Panel"
---

<p>Bio::Graphics::Feature – A simple feature object for use with Bio::Graphics::Panel</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Graphics::Feature;
 # create a simple feature with no internal structure
 $f = Bio::Graphics::Feature-&gt;new(-start =&gt; 1000,
                                  -stop  =&gt; 2000,
                                  -type  =&gt; 'transcript',
                                  -name  =&gt; 'alpha-1 antitrypsin',
                                  -desc  =&gt; 'an enzyme inhibitor',
                                 );
 # create a feature composed of multiple segments, all of type "similarity"
 $f = Bio::Graphics::Feature-&gt;new(-segments =&gt; [[1000,1100],[1500,1550],[1800,2000]],
                                  -name     =&gt; 'ABC-3',
                                  -type     =&gt; 'gapped_alignment',
                                  -subtype  =&gt; 'similarity');
 # build up a gene exon by exon
 $e1 = Bio::Graphics::Feature-&gt;new(-start=&gt;1,-stop=&gt;100,-type=&gt;'exon');
 $e2 = Bio::Graphics::Feature-&gt;new(-start=&gt;150,-stop=&gt;200,-type=&gt;'exon');
 $e3 = Bio::Graphics::Feature-&gt;new(-start=&gt;300,-stop=&gt;500,-type=&gt;'exon');
 $f  = Bio::Graphics::Feature-&gt;new(-segments=&gt;[$e1,$e2,$e3],-type=&gt;'gene');</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple Bio::SeqFeatureI-compliant object that is compatible with Bio::Graphics::Panel. With it you can create lightweight feature objects for drawing.</p>
<p>All methods are as described in Bio::SeqFeatureI with the following additions:</p> <h3>The <b>new()</b> Constructor</h3>
<pre> $feature = Bio::Graphics::Feature-&gt;new(@args);
</pre>
<p>This method creates a new feature object. You can create a simple feature that contains no subfeatures, or a hierarchically nested object.</p>
<p>Arguments are as follows:</p>

<pre>  -seq_id      the reference sequence
  -start       the start position of the feature
  -end         the stop position of the feature
  -stop        an alias for end
  -name        the feature name (returned by seqname())
  -type        the feature type (returned by primary_tag())
  -primary_tag the same as -type
  -source      the source tag
  -score       the feature score (for GFF compatibility)
  -desc        a description of the feature
  -segments    a list of subfeatures (see below)
  -subtype     the type to use when creating subfeatures
  -strand      the strand of the feature (one of -1, 0 or +1)
  -phase       the phase of the feature (0..2)
  -id          an alias for -name
  -seqname     an alias for -name
  -display_id  an alias for -name
  -display_name an alias for -name  (do you get the idea the API has changed?)
  -primary_id  unique database ID
  -url         a URL to link to when rendered with Bio::Graphics
  -configurator an object (like a Bio::Graphics::FeatureFile) that knows how 
               to configure the graphical representation of the object based
               on its type.
  -attributes  a hashref of tag value attributes, in which the key is the tag
               and the value is an array reference of values
  -factory     a reference to a feature factory, used for compatibility with
               more obscure parts of Bio::DB::GFF
</pre>
<p>The subfeatures passed in -segments may be an array of Bio::Graphics::Feature objects, or an array of [$start,$stop] pairs. Each pair should be a two-element array reference. In the latter case, the feature type passed in -subtype will be used when creating the subfeatures.</p>
<p>If no feature type is passed, then it defaults to &quot;feature&quot;.</p> <h3>Non-SeqFeatureI methods</h3>
<p>A number of new methods are provided for compatibility with Ace::Sequence, which has a slightly different API from SeqFeatureI:</p>
<dl> 
<dt><b>attributes()</b></dt> 
<dd>An alternative interface to get_tag_values. Pass the name of an attribute to get the value(s) of that attribute:  <pre>   $expression_level = $gene-&gt;attributes('expression');
    </pre> <p>Call <b>attributes()</b> without any arguments to get a hash of all attributes:</p>  <pre>  %attributes = $gene-&gt;attributes;
    </pre> </dd> 
<dt><b>url()</b></dt> 
<dd>Get/set the URL that the graphical rendering of this feature will link to.</dd> 
<dt>add_segment(@segments)</dt> 
<dd>Add one or more segments (a subfeature). Segments can either be Feature objects, or [start,stop] arrays, as in the -segments argument to <b>new()</b>. The feature endpoints are automatically adjusted.</dd> 
<dt>my @features = get_SeqFeatures('type1','type2','type3'...)</dt> 
<dd>Get the subfeatures of this feature. If an optional list of types is provided, then only returns subfeatures with the indicated primary_tag. (This is an extension of the Bio::SeqFeatureI interface).</dd> 
<dt>$feature-&gt;add_hit($hit)</dt> 
<dd>For nucleotide alignments, add a feature that is a &quot;hit&quot; on the feature.</dd> 
<dt>$hit = $feature-&gt;hit</dt> 
<dd>Return the hit.</dd> 
<dt><b>segments()</b></dt> 
<dd>An alias for <b>get_SeqFeatures()</b>.</dd> 
<dt><b>get_all_SeqFeatures()</b></dt> 
<dd>Alias for <b>get_SeqFeatures()</b></dd> 
<dt><b>merged_segments()</b></dt> 
<dd>Another alias for <b>sub_SeqFeature()</b>.</dd> 
<dt><b>stop()</b></dt> 
<dd>An alias for <b>end()</b>.</dd> 
<dt><b>name()</b></dt> 
<dd>An alias for <b>seqname()</b>.</dd> 
<dt><b>exons()</b></dt> 
<dd>An alias for <b>sub_SeqFeature()</b> (you don't want to know why!)</dd> 
<dt><b>configurator()</b></dt> 
<dd>Get/set the configurator that knows how to adjust the graphical representation of this feature based on its type. Currently the only configurator that will work is Bio::Graphics::FeatureFile.</dd>
</dl> <h3>factory</h3>
<pre> Title   : factory
 Usage   : $factory = $obj-&gt;factory([$new_factory])
 Function: Returns the feature factory from which this feature was generated.
           Mostly for compatibility with weird dependencies in gbrowse.
 Returns : A feature factory
 Args    : None
</pre> <h3>display_name</h3>
<pre> Title   : display_name
 Usage   : $id = $obj-&gt;display_name or $obj-&gt;display_name($newid);
 Function: Gets or sets the display id, also known as the common name of
           the Seq object.
           The semantics of this is that it is the most likely string
           to be used as an identifier of the sequence, and likely to
           have &quot;human&quot; readability.  The id is equivalent to the LOCUS
           field of the GenBank/EMBL databanks and the ID field of the
           Swissprot/sptrembl database. In fasta format, the &gt;(\S+) is
           presumed to be the id, though some people overload the id
           to embed other information. Bioperl does not use any
           embedded information in the ID field, and people are
           encouraged to use other mechanisms (accession field for
           example, or extending the sequence object) to solve this.
           Notice that $seq-&gt;id() maps to this function, mainly for
           legacy/convenience issues.
 Returns : A string
 Args    : None or a new id
</pre> <h3>accession_number</h3>
<pre> Title   : accession_number
 Usage   : $unique_biological_key = $obj-&gt;accession_number;
 Function: Returns the unique biological id for a sequence, commonly
           called the accession_number. For sequences from established
           databases, the implementors should try to use the correct
           accession number. Notice that primary_id() provides the
           unique id for the implementation, allowing multiple objects
           to have the same accession number in a particular implementation.
           For sequences with no accession number, this method should return
           &quot;unknown&quot;.
 Returns : A string
 Args    : None
</pre> <h3>alphabet</h3>
<pre> Title   : alphabet
 Usage   : if( $obj-&gt;alphabet eq 'dna' ) { /Do Something/ }
 Function: Returns the type of sequence being one of
           'dna', 'rna' or 'protein'. This is case sensitive.
           This is not called &lt;type&gt; because this would cause
           upgrade problems from the 0.5 and earlier Seq objects.
 Returns : a string either 'dna','rna','protein'. NB - the object must
           make a call of the type - if there is no type specified it
           has to guess.
 Args    : none
 Status  : Virtual
</pre> <h3>desc</h3>
<pre> Title   : desc
 Usage   : $seqobj-&gt;desc($string) or $seqobj-&gt;desc()
 Function: Sets or gets the description of the sequence
 Example :
 Returns : The description
 Args    : The description or none
</pre> <h3>location</h3>
<pre> Title   : location
 Usage   : my $location = $seqfeature-&gt;location()
 Function: returns a location object suitable for identifying location
           of feature on sequence or parent feature
 Returns : Bio::LocationI object
 Args    : none
</pre> <h3>location_string</h3>
<pre> Title   : location_string
 Usage   : my $string = $seqfeature-&gt;location_string()
 Function: Returns a location string in a format recognized by gbrowse
 Returns : a string
 Args    : none
</pre>
<p>This is a convenience function used by the generic genome browser. It returns the location of the feature and its subfeatures in the compact form &quot;start1..end1,start2..end2,...&quot;. Use $seqfeature-&gt;<b>location()</b>-&gt;<b>toFTString()</b> to obtain a standard GenBank/EMBL location representation.</p> <h3>configurator</h3>
<pre> Title   : configurator
 Usage   : my $configurator = $seqfeature-&gt;configurator([$new_configurator])
 Function: Get/set an object that provides configuration information for this feature
 Returns : configurator object
 Args    : new configurator object (optional)
</pre>
<p>A configurator object provides hints to the Bio::Graphics::Feature as to how to display itself on a canvas. Currently this stores the Bio::Graphics::FeatureFile and descendents.</p> <h3>url</h3>
<pre> Title   : url
 Usage   : my $url = $seqfeature-&gt;url([$new_url])
 Function: Get/set the URL associated with this feature
 Returns : a URL string
 Args    : new URL (optional)
</pre>
<p>Features link to URLs when displayed as a clickable image map. This field holds that information.</p> <h3>make_link</h3>
<pre> Title   : make_link
 Usage   : my $url = $seqfeature-&gt;make_link()
 Function: Create a URL for the feature
 Returns : a URL string
 Args    : none
</pre>
<p>This method will invoke the configurator in order to turn the feature into a link. Used by Bio::Graphics::Panel to create imagemaps.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel,Bio::Graphics::Glyph, Bio::Graphics::FeatureBase GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.edu&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
