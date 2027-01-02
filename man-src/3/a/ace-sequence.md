---
title: "Ace::Sequence(3)"
name: "ace-sequence"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence/"
description: "Ace::Sequence – Examine ACeDB Sequence Objects"
---

<p>Ace::Sequence – Examine ACeDB Sequence Objects</p> <h2>SYNOPSIS</h2>
<pre><code>    # open database connection and get an Ace::Object sequence
    use Ace::Sequence;
    $db  = Ace-&gt;connect(-host =&gt; 'stein.cshl.org',-port =&gt; 200005);
    $obj = $db-&gt;fetch(Predicted_gene =&gt; 'ZK154.3');
    # Wrap it in an Ace::Sequence object 
    $seq = Ace::Sequence-&gt;new($obj);
    # Find all the exons
    @exons = $seq-&gt;features('exon');
    # Find all the exons predicted by various versions of "genefinder"
    @exons = $seq-&gt;features('exon:genefinder.*');
    # Iterate through the exons, printing their start, end and DNA
    for my $exon (@exons) {
      print join "\t",$exon-&gt;start,$exon-&gt;end,$exon-&gt;dna,"\n";
    }
    # Find the region 1000 kb upstream of the first exon
    $sub = Ace::Sequence-&gt;new(-seq=&gt;$exons[0],
                              -offset=&gt;-1000,-length=&gt;1000);
    # Find all features in that area
    @features = $sub-&gt;features;
    # Print its DNA
    print $sub-&gt;dna;
    # Create a new Sequence object from the first 500 kb of chromosome 1
    $seq = Ace::Sequence-&gt;new(-name=&gt;'CHROMOSOME_I',-db=&gt;$db,
                              -offset=&gt;0,-length=&gt;500_000);
    # Get the GFF dump as a text string
    $gff = $seq-&gt;gff;
    # Limit dump to Predicted_genes
    $gff_genes = $seq-&gt;gff(-features=&gt;'Predicted_gene');
    # Return a GFF object (using optional GFF.pm module from Sanger)
    $gff_obj = $seq-&gt;GFF;</code></pre><h2>DESCRIPTION</h2>
<p><i>Ace::Sequence</i>, and its allied classes Ace::Sequence::Feature and Ace::Sequence::FeatureList, provide a convenient interface to the ACeDB Sequence classes and the GFF sequence feature file format.</p>
<p>Using this class, you can define a region of the genome by using a landmark (sequenced clone, link, superlink, predicted gene), an offset from that landmark, and a distance. Offsets and distances can be positive or negative. This will return an <i>Ace::Sequence</i> object. Once a region is defined, you may retrieve its DNA sequence, or query the database for any features that may be contained within this region. Features can be returned as objects (using the <i>Ace::Sequence::Feature</i> class), as GFF text-only dumps, or in the form of the GFF class defined by the Sanger Centre's GFF.pm module.</p>
<p>This class builds on top of Ace and Ace::Object. Please see their manual pages before consulting this one.</p> <h2>Creating New Ace::Sequence Objects, the <b>new()</b> Method</h2>
<pre> $seq = Ace::Sequence-&gt;new($object);
 $seq = Ace::Sequence-&gt;new(-source  =&gt; $object,
                           -offset  =&gt; $offset,
                           -length  =&gt; $length,
                           -refseq  =&gt; $reference_sequence);
 $seq = Ace::Sequence-&gt;new(-name    =&gt; $name,
                           -db      =&gt; $db,
                           -offset  =&gt; $offset,
                           -length  =&gt; $length,
                           -refseq  =&gt; $reference_sequence);
</pre>
<p>In order to create an <i>Ace::Sequence</i> you will need an active <i>Ace</i> database accessor. Sequence regions are defined using a &quot;source&quot; sequence, an offset, and a length. Optionally, you may also provide a &quot;reference sequence&quot; to establish the coordinate system for all inquiries. Sequences may be generated from existing <i>Ace::Object</i> sequence objects, from other <i>Ace::Sequence</i> and <i>Ace::Sequence::Feature</i> objects, or from a sequence name and a database handle.</p>
<p>The class method named <b>new()</b> is the interface to these facilities. In its simplest, one-argument form, you provide <b>new()</b> with a previously-created <i>Ace::Object</i> that points to Sequence or sequence-like object (the meaning of &quot;sequence-like&quot; is explained in more detail below.) The <b>new()</b> method will return an <i>Ace::Sequence</i> object extending from the beginning of the object through to its natural end.</p>
<p>In the named-parameter form of <b>new()</b>, the following arguments are recognized:</p>
<dl> 
<dt>-source</dt> 
<dd>The sequence source. This must be an <i>Ace::Object</i> of the &quot;Sequence&quot; class, or be a sequence-like object containing the SMap tag (see below).</dd> 
<dt>-offset</dt> 
<dd>An offset from the beginning of the source sequence. The retrieved <i>Ace::Sequence</i> will begin at this position. The offset can be any positive or negative integer. Offsets are <b>0-based</b>.</dd> 
<dt>-length</dt> 
<dd>The length of the sequence to return. Either a positive or negative integer can be specified. If a negative length is given, the returned sequence will be complemented relative to the source sequence.</dd> 
<dt>-refseq</dt> 
<dd>The sequence to use to establish the coordinate system for the returned sequence. Normally the source sequence is used to establish the coordinate system, but this can be used to override that choice. You can provide either an <i>Ace::Object</i> or just a sequence name for this argument. The source and reference sequences must share a common ancestor, but do not have to be directly related. An attempt to use a disjunct reference sequence, such as one on a different chromosome, will fail.</dd> 
<dt>-name</dt> 
<dd>As an alternative to using an <i>Ace::Object</i> with the <b>-source</b> argument, you may specify a source sequence using <b>-name</b> and <b>-db</b>. The <i>Ace::Sequence</i> module will use the provided database accessor to fetch a Sequence object with the specified name. <b>new()</b> will return undef is no Sequence by this name is known.</dd> 
<dt>-db</dt> 
<dd>This argument is required if the source sequence is specified by name rather than by object reference.</dd>
</dl>
<p>If <b>new()</b> is successful, it will create an <i>Ace::Sequence</i> object and return it. Otherwise it will return undef and return a descriptive message in Ace-&gt;<b>error()</b>. Certain programming errors, such as a failure to provide required arguments, cause a fatal error.</p> <h3>Reference Sequences and the Coordinate System</h3>
<p>When retrieving information from an <i>Ace::Sequence</i>, the coordinate system is based on the sequence segment selected at object creation time. That is, the &quot;+1&quot; strand is the natural direction of the <i>Ace::Sequence</i> object, and base pair 1 is its first base pair. This behavior can be overridden by providing a reference sequence to the <b>new()</b> method, in which case the orientation and position of the reference sequence establishes the coordinate system for the object.</p>
<p>In addition to the reference sequence, there are two other sequences used by <i>Ace::Sequence</i> for internal bookeeping. The &quot;source&quot; sequence corresponds to the smallest ACeDB sequence object that completely encloses the selected sequence segment. The &quot;parent&quot; sequence is the smallest ACeDB sequence object that contains the &quot;source&quot;. The parent is used to derive the length and orientation of source sequences that are not directly associated with DNA objects.</p>
<p>In many cases, the source sequence will be identical to the sequence initially passed to the <b>new()</b> method. However, there are exceptions to this rule. One common exception occurs when the offset and/or length cross the boundaries of the passed-in sequence. In this case, the ACeDB database is searched for the smallest sequence that contains both endpoints of the <i>Ace::Sequence</i> object.</p>
<p>The other common exception occurs in Ace 4.8, where there is support for &quot;sequence-like&quot; objects that contain the &quot;SMap&quot; (&quot;Sequence Map&quot;) tag. The &quot;SMap&quot; tag provides genomic location information for arbitrary object -- not just those descended from the Sequence class. This allows ACeDB to perform genome map operations on objects that are not directly related to sequences, such as genetic loci that have been interpolated onto the physical map. When an &quot;SMap&quot;-containing object is passed to the <i>Ace::Sequence</i> <b>new()</b> method, the module will again choose the smallest ACeDB Sequence object that contains both end-points of the desired region.</p>
<p>If an <i>Ace::Sequence</i> object is used to create a new <i>Ace::Sequence</i> object, then the original object's source is inherited.</p> <h2>Object Methods</h2>
<p>Once an <i>Ace::Sequence</i> object is created, you can query it using the following methods:</p> <h3><b>asString()</b></h3>
<pre>  $name = $seq-&gt;asString;
</pre>
<p>Returns a human-readable identifier for the sequence in the form <i>Source/start-end</i>, where &quot;Source&quot; is the name of the source sequence, and &quot;start&quot; and &quot;end&quot; are the endpoints of the sequence relative to the source (using 1-based indexing). This method is called automatically when the <i>Ace::Sequence</i> is used in a string context.</p> <h3><b>source_seq()</b></h3>
<pre>  $source = $seq-&gt;source_seq;
</pre>
<p>Return the source of the <i>Ace::Sequence</i>.</p> <h3><b>parent_seq()</b></h3>
<pre>  $parent = $seq-&gt;parent_seq;
</pre>
<p>Return the immediate ancestor of the sequence. The parent of the top-most sequence (such as the CHROMOSOME link) is itself. This method is used internally to ascertain the length of source sequences which are not associated with a DNA object.</p>
<p>NOTE: this procedure is a trifle funky and cannot reliably be used to traverse upwards to the top-most sequence. The reason for this is that it will return an <i>Ace::Sequence</i> in some cases, and an <i>Ace::Object</i> in others. Use <b>get_parent()</b> to traverse upwards through a uniform series of <i>Ace::Sequence</i> objects upwards.</p> <h3>refseq([$seq])</h3>
<pre>  $refseq = $seq-&gt;refseq;
</pre>
<p>Returns the reference sequence, if one is defined.</p>

<pre>  $seq-&gt;refseq($new_ref);
</pre>
<p>Set the reference sequence. The reference sequence must share the same ancestor with $seq.</p> <h3><b>start()</b></h3>
<pre>  $start = $seq-&gt;start;
</pre>
<p>Start of this sequence, relative to the source sequence, using 1-based indexing.</p> <h3><b>end()</b></h3>
<pre>  $end = $seq-&gt;end;
</pre>
<p>End of this sequence, relative to the source sequence, using 1-based indexing.</p> <h3><b>offset()</b></h3>
<pre>  $offset = $seq-&gt;offset;
</pre>
<p>Offset of the beginning of this sequence relative to the source sequence, using 0-based indexing. The offset may be negative if the beginning of the sequence is to the left of the beginning of the source sequence.</p> <h3><b>length()</b></h3>
<pre>  $length = $seq-&gt;length;
</pre>
<p>The length of this sequence, in base pairs. The length may be negative if the sequence's orientation is reversed relative to the source sequence. Use <b>abslength()</b> to obtain the absolute value of the sequence length.</p> <h3><b>abslength()</b></h3>
<pre>  $length = $seq-&gt;abslength;
</pre>
<p>Return the absolute value of the length of the sequence.</p> <h3><b>strand()</b></h3>
<pre>  $strand = $seq-&gt;strand;
</pre>
<p>Returns +1 for a sequence oriented in the natural direction of the genomic reference sequence, or -1 otherwise.</p> <h3><b>reversed()</b></h3>
<p>Returns true if the segment is reversed relative to the canonical genomic direction. This is the same as $seq-&gt;strand &lt; 0.</p> <h3><b>dna()</b></h3>
<pre>  $dna = $seq-&gt;dna;
</pre>
<p>Return the DNA corresponding to this sequence. If the sequence length is negative, the reverse complement of the appropriate segment will be returned.</p>
<p>ACeDB allows Sequences to exist without an associated DNA object (which typically happens during intermediate stages of a sequencing project. In such a case, the returned sequence will contain the correct number of &quot;-&quot; characters.</p> <h3><b>name()</b></h3>
<pre>  $name = $seq-&gt;name;
</pre>
<p>Return the name of the source sequence as a string.</p> <h3><b>get_parent()</b></h3>
<pre>  $parent = $seq-&gt;parent;
</pre>
<p>Return the immediate ancestor of this <i>Ace::Sequence</i> (i.e., the sequence that contains this one). The return value is a new <i>Ace::Sequence</i> or undef, if no parent sequence exists.</p> <h3><b>get_children()</b></h3>
<pre>  @children = $seq-&gt;get_children();
</pre>
<p>Returns all subsequences that exist as independent objects in the ACeDB database. What exactly is returned is dependent on the data model. In older ACeDB databases, the only subsequences are those under the catchall Subsequence tag. In newer ACeDB databases, the objects returned correspond to objects to the right of the S_Child subtag using a tag[2] syntax, and may include Predicted_genes, Sequences, Links, or other objects. The return value is a list of <i>Ace::Sequence</i> objects.</p> <h3><b>features()</b></h3>
<pre>  @features = $seq-&gt;features;
  @features = $seq-&gt;features('exon','intron','Predicted_gene');
  @features = $seq-&gt;features('exon:GeneFinder','Predicted_gene:hand.*');
</pre>
<p><b>features()</b> returns an array of <i>Sequence::Feature</i> objects. If called without arguments, <b>features()</b> returns all features that cross the sequence region. You may also provide a filter list to select a set of features by type and subtype. The format of the filter list is:</p>

<pre>  type:subtype
</pre>
<p>Where <i>type</i> is the class of the feature (the &quot;feature&quot; field of the GFF format), and <i>subtype</i> is a description of how the feature was derived (the &quot;source&quot; field of the GFF format). Either of these fields can be absent, and either can be a regular expression. More advanced filtering is not supported, but is provided by the Sanger Centre's GFF module.</p>
<p>The order of the features in the returned list is not specified. To obtain features sorted by position, use this idiom:</p>

<pre>  @features = sort { $a-&gt;start &lt;=&gt; $b-&gt;start } $seq-&gt;features;
</pre> <h3><b>feature_list()</b></h3>
<pre>  my $list = $seq-&gt;feature_list();
</pre>
<p>This method returns a summary list of the features that cross the sequence in the form of a Ace::Feature::List object. From the Ace::Feature::List object you can obtain the list of feature names and the number of each type. The feature list is obtained from the ACeDB server with a single short transaction, and therefore has much less overhead than <b>features()</b>.</p>
<p>See Ace::Feature::List for more details.</p> <h3><b>transcripts()</b></h3>
<p>This returns a list of Ace::Sequence::Transcript objects, which are specializations of Ace::Sequence::Feature. See Ace::Sequence::Transcript for details.</p> <h3><b>clones()</b></h3>
<p>This returns a list of Ace::Sequence::Feature objects containing reconstructed clones. This is a nasty hack, because ACEDB currently records clone ends, but not the clones themselves, meaning that we will not always know both ends of the clone. In this case the missing end has a synthetic position of -99,999,999 or +99,999,999. Sorry.</p> <h3><b>gff()</b></h3>
<pre>  $gff = $seq-&gt;gff();
  $gff = $seq-&gt;gff(-abs      =&gt; 1,
                   -features =&gt; ['exon','intron:GeneFinder']);
</pre>
<p>This method returns a GFF file as a scalar. The following arguments are optional:</p>
<dl> 
<dt>-abs</dt> 
<dd>Ordinarily the feature entries in the GFF file will be returned in coordinates relative to the start of the <i>Ace::Sequence</i> object. Position 1 will be the start of the sequence object, and the &quot;+&quot; strand will be the sequence object's natural orientation. However if a true value is provided to <b>-abs</b>, the coordinate system used will be relative to the start of the source sequence, i.e. the native ACeDB Sequence object (usually a cosmid sequence or a link). <p>If a reference sequence was provided when the <i>Ace::Sequence</i> was created, it will be used by default to set the coordinate system. Relative coordinates can be re-enabled by providing a false value to <b>-abs</b>.</p> <p>Ordinarily the coordinate system manipulations automatically &quot;do what you want&quot; and you will not need to adjust them. See also the <b>abs()</b> method described below.</p> </dd> 
<dt>-features</dt> 
<dd>The <b>-features</b> argument filters the features according to a list of types and subtypes. The format is identical to the one described for the <b>features()</b> method. A single filter may be provided as a scalar string. Multiple filters may be passed as an array reference.</dd>
</dl>
<p>See also the <b>GFF()</b> method described next.</p> <h3><b>GFF()</b></h3>
<pre>  $gff_object = $seq-&gt;gff;
  $gff_object = $seq-&gt;gff(-abs      =&gt; 1,
                   -features =&gt; ['exon','intron:GeneFinder']);
</pre>
<p>The <b>GFF()</b> method takes the same arguments as <b>gff()</b> described above, but it returns a <i>GFF::GeneFeatureSet</i> object from the GFF.pm module. If the GFF module is not installed, this method will generate a fatal error.</p> <h3><b>absolute()</b></h3>
<pre> $abs = $seq-&gt;absolute;
 $abs = $seq-&gt;absolute(1);
</pre>
<p>This method controls whether the coordinates of features are returned in absolute or relative coordinates. &quot;Absolute&quot; coordinates are relative to the underlying source or reference sequence. &quot;Relative&quot; coordinates are relative to the <i>Ace::Sequence</i> object. By default, coordinates are relative unless <b>new()</b> was provided with a reference sequence. This default can be examined and changed using <b>absolute()</b>.</p> <h3><b>automerge()</b></h3>
<pre>  $merge = $seq-&gt;automerge;
  $seq-&gt;automerge(0);
</pre>
<p>This method controls whether groups of features will automatically be merged together by the <b>features()</b> call. If true (the default), then the left and right end of clones will be merged into &quot;clone&quot; features, introns, exons and CDS entries will be merged into Ace::Sequence::Transcript objects, and similarity entries will be merged into Ace::Sequence::GappedAlignment objects.</p> <h3><b>db()</b></h3>
<pre>  $db = $seq-&gt;db;
</pre>
<p>Returns the Ace database accessor associated with this sequence.</p> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence::Feature, Ace::Sequence::FeatureList, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Many thanks to David Block &lt;dblock@gene.pbi.nrc.ca&gt; for finding and fixing the nasty off-by-one errors.</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
