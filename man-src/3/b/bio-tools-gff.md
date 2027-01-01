---
title: "Bio::Tools::GFF(3)"
name: "bio-tools-gff"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-gff/"
description: "Bio::Tools::GFF – A Bio::SeqAnalysisParserI compliant GFF format parser"
---

<p>Bio::Tools::GFF – A Bio::SeqAnalysisParserI compliant GFF format parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::GFF;
    # specify input via -fh or -file
    my $gffio = Bio::Tools::GFF-&gt;new(-fh =&gt; \*STDIN, -gff_version =&gt; 2);
    my $feature;
    # loop over the input stream
    while($feature = $gffio-&gt;next_feature()) {
        # do something with feature
    }
    $gffio-&gt;close();
    # you can also obtain a GFF parser as a SeqAnalasisParserI in
    # HT analysis pipelines (see Bio::SeqAnalysisParserI and
    # Bio::Factory::SeqAnalysisParserFactory)
    my $factory = Bio::Factory::SeqAnalysisParserFactory-&gt;new();
    my $parser = $factory-&gt;get_parser(-input =&gt; \*STDIN, -method =&gt; "gff");
    while($feature = $parser-&gt;next_feature()) {
        # do something with feature
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a simple GFF parser and writer. In the sense of a SeqAnalysisParser, it parses an input file or stream into SeqFeatureI objects, but is not in any way specific to a particular analysis program and the output that program produces.</p>
<p>That is, if you can get your analysis program spit out GFF, here is your result parser.</p> <h2>GFF3 AND SEQUENCE DATA</h2>
<p>GFF3 supports sequence data; see</p>
<p>http://www.sequenceontology.org/gff3.shtml</p>
<p>There are a number of ways to deal with this -</p>
<p>If you call</p>

<pre>  $gffio-&gt;ignore_sequence(1)
</pre>
<p>prior to parsing the sequence data is ignored; this is useful if you just want the features. It avoids the memory overhead in building and caching sequences</p>
<p>Alternatively, you can call either</p>

<pre>  $gffio-&gt;get_seqs()
</pre>
<p>Or</p>

<pre>  $gffio-&gt;seq_id_by_h()
</pre>
<p>At the <b>end</b> of parsing to get either a list or hashref of Bio::Seq objects (see the documentation for each of these methods)</p>
<p>Note that these objects will not have the features attached - you have to do this yourself, OR call</p>

<pre>  $gffio-&gt;features_attached_to_seqs(1)
</pre>
<p>PRIOR to parsing; this will ensure that the Seqs have the features attached; ie you will then be able to call</p>

<pre>  $seq-&gt;get_SeqFeatures();
</pre>
<p>And use Bio::SeqIO methods</p>
<p>Note that auto-attaching the features to seqs will incur a higher memory overhead as the features must be cached until the sequence data is found</p> <h2>TODO</h2>
<p>Make a Bio::SeqIO class specifically for GFF3 with sequence data</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Matthew Pocock</h2>
<p>Email mrp-at-sanger.ac.uk</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason-at-biperl-dot-org Chris Mungall, cjm-at-fruitfly-dot-org Steffen Grossmann [SG], grossman at molgen.mpg.de Malcolm Cook, mec-at-stowers-institute.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $parser = Bio::Tools::GFF-&gt;new(-gff_version =&gt; 2,
                                             -file        =&gt; &quot;filename.gff&quot;);
           or
           my $writer = Bio::Tools::GFF-&gt;new(-gff_version =&gt; 3,
                                             -file        =&gt; &quot;&gt;filename.gff3&quot;);
 Function: Creates a new instance. Recognized named parameters are -file, -fh,
           and -gff_version.
 Returns : a new object
 Args    : named parameters
           -gff_version =&gt; [1,2,3]
</pre> <h3>_parse_header</h3>
<pre> Title   : _parse_header
 Usage   : $gffio-&gt;_parse_header()
 Function: used to turn parse GFF header lines.  currently
           produces Bio::LocatableSeq objects from ##sequence-region
           lines
 Returns : 1 on success
 Args    : none
</pre> <h3>next_segment</h3>
<pre> Title   : next_segment
 Usage   : my $seq = $gffio-&gt;next_segment;
 Function: Returns a Bio::LocatableSeq object corresponding to a
           GFF &quot;##sequence-region&quot; header line.
 Example :
 Returns : A Bio::LocatableSeq object, or undef if
           there are no more sequences.
 Args    : none
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : $seqfeature = $gffio-&gt;next_feature();
 Function: Returns the next feature available in the input file or stream, or
           undef if there are no more features.
 Example :
 Returns : A Bio::SeqFeatureI implementing object, or undef if there are no
           more features.
 Args    : none
</pre> <h3>from_gff_string</h3>
<pre> Title   : from_gff_string
 Usage   : $gff-&gt;from_gff_string($feature, $gff_string);
 Function: Sets properties of a SeqFeatureI object from a GFF-formatted
           string. Interpretation of the string depends on the version
           that has been specified at initialization.
           This method is used by next_feature(). It actually dispatches to
           one of the version-specific (private) methods.
 Example :
 Returns : void
 Args    : A Bio::SeqFeatureI implementing object to be initialized
           The GFF-formatted string to initialize it from
</pre> <h3>_from_gff1_string</h3>
<pre> Title   : _from_gff1_string
 Usage   :
 Function:
 Example :
 Returns : void
 Args    : A Bio::SeqFeatureI implementing object to be initialized
           The GFF-formatted string to initialize it from
</pre> <h3>_from_gff2_string</h3>
<pre> Title   : _from_gff2_string
 Usage   :
 Function:
 Example :
 Returns : void
 Args    : A Bio::SeqFeatureI implementing object to be initialized
           The GFF2-formatted string to initialize it from
</pre> <h3>write_feature</h3>
<pre> Title   : write_feature
 Usage   : $gffio-&gt;write_feature($feature);
 Function: Writes the specified SeqFeatureI object in GFF format to the stream
           associated with this instance.
 Returns : none
 Args    : An array of Bio::SeqFeatureI implementing objects to be serialized
</pre> <h3>gff_string</h3>
<pre> Title   : gff_string
 Usage   : $gffstr = $gffio-&gt;gff_string($feature);
 Function: Obtain the GFF-formatted representation of a SeqFeatureI object.
           The formatting depends on the version specified at initialization.
           This method is used by write_feature(). It actually dispatches to
           one of the version-specific (private) methods.
 Example :
 Returns : A GFF-formatted string representation of the SeqFeature
 Args    : A Bio::SeqFeatureI implementing object to be GFF-stringified
</pre> <h3>_gff1_string</h3>
<pre> Title   : _gff1_string
 Usage   : $gffstr = $gffio-&gt;_gff1_string
 Function:
 Example :
 Returns : A GFF1-formatted string representation of the SeqFeature
 Args    : A Bio::SeqFeatureI implementing object to be GFF-stringified
</pre> <h3>_gff2_string</h3>
<pre> Title   : _gff2_string
 Usage   : $gffstr = $gffio-&gt;_gff2_string
 Function:
 Example :
 Returns : A GFF2-formatted string representation of the SeqFeature
 Args    : A Bio::SeqFeatureI implementing object to be GFF2-stringified
</pre> <h3>_gff25_string</h3>
<pre> Title   : _gff25_string
 Usage   : $gffstr = $gffio-&gt;_gff2_string
 Function: To get a format of GFF that is peculiar to Gbrowse/Bio::DB::GFF
 Example :
 Returns : A GFF2.5-formatted string representation of the SeqFeature
 Args    : A Bio::SeqFeatureI implementing object to be GFF2.5-stringified
</pre> <h3>_gff3_string</h3>
<pre>  Title   : _gff3_string
  Usage   : $gffstr = $gffio-&gt;_gff3_string
  Function:
  Example :
  Returns : A GFF3-formatted string representation of the SeqFeature
  Args    : A Bio::SeqFeatureI implementing object to be GFF3-stringified
</pre> <h3>gff_version</h3>
<pre>  Title   : _gff_version
  Usage   : $gffversion = $gffio-&gt;gff_version
  Function:
  Example :
  Returns : The GFF version this parser will accept and emit.
  Args    : none
</pre> <h3>newFh</h3>
<pre> Title   : newFh
 Usage   : $fh = Bio::Tools::GFF-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
 Function: does a new() followed by an fh()
 Example : $fh = Bio::Tools::GFF-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
           $feature = &lt;$fh&gt;;            # read a feature object
           print $fh $feature;          # write a feature object
 Returns : filehandle tied to the Bio::Tools::GFF class
 Args    :
</pre> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function:
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $feature = &lt;$fh&gt;;    # read a feature object
           print $fh $feature;  # write a feature object
 Returns : filehandle tied to Bio::Tools::GFF class
 Args    : none
</pre> <h3>get_seqs</h3>
<pre> Title   : get_seqs
 Usage   :
 Function: Returns all Bio::Seq objects populated by GFF3 file
 Example :
 Returns :
 Args    :
</pre> <h3>features_attached_to_seqs</h3>
<pre> Title   : features_attached_to_seqs
 Usage   : $obj-&gt;features_attached_to_seqs(1);
 Function: For use with GFF3 containing sequence only
    Setting this B&lt;before&gt; parsing ensures that all Bio::Seq object
    created will have the appropriate features added to them
    defaults to false (off)
    Note that this mode will incur higher memory usage because features
    will have to be cached until the relevant feature comes along
 Example :
 Returns : value of features_attached_to_seqs (a boolean)
 Args    : on set, new value (a boolean, optional)
</pre> <h3>ignore_sequence</h3>
<pre> Title   : ignore_sequence
 Usage   : $obj-&gt;ignore_sequence(1);
 Function: For use with GFF3 containing sequence only
    Setting this B&lt;before&gt; parsing means that all sequence data will be
    ignored
 Example :
 Returns : value of ignore_sequence (a boolean)
 Args    : on set, new value (a boolean, optional)
</pre>
