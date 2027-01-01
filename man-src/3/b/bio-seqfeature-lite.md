---
title: "Bio::SeqFeature::Lite(3)"
name: "bio-seqfeature-lite"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-lite/"
description: "Bio::SeqFeature::Lite – Lightweight Bio::SeqFeatureI class"
---

<p>Bio::SeqFeature::Lite – Lightweight Bio::SeqFeatureI class</p> <h2>SYNOPSIS</h2>
<pre><code> # create a simple feature with no internal structure
 $f = Bio::SeqFeature::Lite-&gt;new(-start =&gt; 1000,
                                  -stop  =&gt; 2000,
                                  -type  =&gt; 'transcript',
                                  -name  =&gt; 'alpha-1 antitrypsin',
                                  -desc  =&gt; 'an enzyme inhibitor',
                                 );
 # create a feature composed of multiple segments, all of type "similarity"
 $f = Bio::SeqFeature::Lite-&gt;new(-segments =&gt; [[1000,1100],[1500,1550],[1800,2000]],
                                  -name     =&gt; 'ABC-3',
                                  -type     =&gt; 'gapped_alignment',
                                  -subtype  =&gt; 'similarity');
 # build up a gene exon by exon
 $e1 = Bio::SeqFeature::Lite-&gt;new(-start=&gt;1,-stop=&gt;100,-type=&gt;'exon');
 $e2 = Bio::SeqFeature::Lite-&gt;new(-start=&gt;150,-stop=&gt;200,-type=&gt;'exon');
 $e3 = Bio::SeqFeature::Lite-&gt;new(-start=&gt;300,-stop=&gt;500,-type=&gt;'exon');
 $f  = Bio::SeqFeature::Lite-&gt;new(-segments=&gt;[$e1,$e2,$e3],-type=&gt;'gene');</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple Bio::SeqFeatureI-compliant object that is compatible with Bio::Graphics::Panel. With it you can create lightweight feature objects for drawing.</p>
<p>All methods are as described in Bio::SeqFeatureI with the following additions:</p> <h3>The <b>new()</b> Constructor</h3>
<pre> $feature = Bio::SeqFeature::Lite-&gt;new(@args);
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
  -seq         a dna or protein sequence string to attach to feature
  -id          an alias for -name
  -seqname     an alias for -name
  -display_id  an alias for -name
  -display_name an alias for -name  (do you get the idea the API has changed?)
  -primary_id  unique database ID
  -url         a URL to link to when rendered with Bio::Graphics
  -attributes  a hashref of tag value attributes, in which the key is the tag
               and the value is an array reference of values
  -factory     a reference to a feature factory, used for compatibility with
               more obscure parts of Bio::DB::GFF
</pre>
<p>The subfeatures passed in -segments may be an array of Bio::SeqFeature::Lite objects, or an array of [$start,$stop] pairs. Each pair should be a two-element array reference. In the latter case, the feature type passed in -subtype will be used when creating the subfeatures.</p>
<p>If no feature type is passed, then it defaults to &quot;feature&quot;.</p> <h3>Non-SeqFeatureI methods</h3>
<p>A number of new methods are provided for compatibility with Ace::Sequence, which has a slightly different API from SeqFeatureI:</p>
<dl> 
<dt><b>url()</b></dt> 
<dd>Get/set the URL that the graphical rendering of this feature will link to.</dd> 
<dt>add_segment(@segments)</dt> 
<dd>Add one or more segments (a subfeature). Segments can either be Feature objects, or [start,stop] arrays, as in the -segments argument to <b>new()</b>. The feature endpoints are automatically adjusted.</dd> 
<dt><b>segments()</b></dt> 
<dd>An alias for <b>sub_SeqFeature()</b>.</dd> 
<dt><b>get_SeqFeatures()</b></dt> 
<dd>Alias for <b>sub_SeqFeature()</b></dd> 
<dt><b>get_all_SeqFeatures()</b></dt> 
<dd>Alias for <b>sub_SeqFeature()</b></dd> 
<dt><b>merged_segments()</b></dt> 
<dd>Another alias for <b>sub_SeqFeature()</b>.</dd> 
<dt><b>stop()</b></dt> 
<dd>An alias for <b>end()</b>.</dd> 
<dt><b>name()</b></dt> 
<dd>An alias for <b>seqname()</b>.</dd> 
<dt><b>exons()</b></dt> 
<dd>An alias for <b>sub_SeqFeature()</b> (you don't want to know why!)</dd>
</dl> <h3>display_name</h3>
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
<p>This is a convenience function used by the generic genome browser. It returns the location of the feature and its subfeatures in the compact form &quot;start1..end1,start2..end2,...&quot;. Use $seqfeature-&gt;<b>location()</b>-&gt;<b>toFTString()</b> to obtain a standard GenBank/EMBL location representation.</p> <h3>clone</h3>
<pre> Title   : clone
 Usage   : my $feature = $seqfeature-&gt;clone
 Function: Create a deep copy of the feature
 Returns : A copy of the feature
 Args    : none
</pre> <h3>refseq</h3>
<pre> Title   : refseq
 Usage   : $ref = $s-&gt;refseq([$newseq] [,$newseqclass])
 Function: get/set reference sequence
 Returns : current reference sequence
 Args    : new reference sequence and class (optional)
 Status  : Public
</pre>
<p>This method will get or set the reference sequence. Called with no arguments, it returns the current reference sequence. Called with any Bio::SeqFeatureI object that provides the <b>seq_id()</b>, <b>start()</b>, <b>end()</b> and <b>strand()</b> methods.</p>
<p>The method will generate an exception if you attempt to set the reference sequence to a sequence that has a different seq_id from the current feature.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Feature</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.edu&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
