---
title: "Bio::FeatureIO::gff(3)"
name: "bio-featureio-gff"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureio-gff/"
description: "Bio::FeatureIO::gff – read/write GFF feature files"
---

<p>Bio::FeatureIO::gff – read/write GFF feature files</p> <h2>SYNOPSIS</h2>
<pre><code>  my $feature; #get a Bio::SeqFeature::Annotated somehow
  my $featureOut = Bio::FeatureIO-&gt;new(
    -format =&gt; 'gff',
    -version =&gt; 3,
    -fh =&gt; \*STDOUT,
    -validate_terms =&gt; 1, #boolean. validate ontology terms online?  default 0 (false).
  );
  $featureOut-&gt;write_feature($feature);</code></pre><h2>DESCRIPTION</h2>
<pre> Currently implemented:
 version         read?   write?
 ------------------------------
 GFF 1             N       N
 GFF 2             N       N
 GFF 2.5 (GTF)     N       Y
 GFF 3             Y       Y
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                 - General discussion
  http://bioperl.org/wiki/Mailing_list  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR</h2>
<pre> Allen Day, &lt;allenday@ucla.edu&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre> Steffen Grossmann, &lt;grossman@molgen.mpg.de&gt;
 Scott Cain, &lt;cain@cshl.edu&gt;
 Rob Edwards &lt;rob@salmonella.org&gt;
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>next_feature()</b></h3>
<pre> Usage   : my $feature = $featureio-&gt;next_feature();
 Function: reads a feature record from a GFF stream and returns it as an object.
 Returns : a Bio::SeqFeature::Annotated object
 Args    : N/A
</pre> <h3>next_feature_group</h3>
<pre> Title   : next_feature_group
 Usage   : @feature_group = $stream-&gt;next_feature_group
 Function: Reads the next feature_group from $stream and returns it.
           Feature groups in GFF3 files are separated by '###' directives. The
           features in a group might form a hierarchical structure. The
           complete hierarchy of features is returned, i.e. the returned array
           represents only the top-level features.  Lower-level features can
           be accessed using the 'get_SeqFeatures' method recursively.
 Example : # getting the complete hierarchy of features in a GFF3 file
           my @toplevel_features;
           while (my @fg = $stream-&gt;next_feature_group) {
               push(@toplevel_features, @fg);
           }
 Returns : an array of Bio::SeqFeature::Annotated objects
 Args    : none
</pre> <h3><b>next_seq()</b></h3>
<p>access the FASTA section (if any) at the end of the GFF stream. note that this method will return undef if not all features in the stream have been handled</p> <h3><b>write_feature()</b></h3>
<pre> Usage   : $featureio-&gt;write_feature( Bio::SeqFeature::Annotated-&gt;new(...) );
 Function: writes a feature in GFF format.  the GFF version used is governed by the
           '-version' argument passed to Bio::FeatureIO-&gt;new(), and defaults to GFF
           version 3.
 Returns : ###FIXME
 Args    : a Bio::SeqFeature::Annotated object.
</pre> <h2>ACCESSORS</h2> <h3><b>fasta_mode()</b></h3>
<pre> Usage   : $obj-&gt;fasta_mode($newval)
 Function: 
 Example : 
 Returns : value of fasta_mode (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
<p>Side effect when setting: rewind the file handle a little bit to get the last carriage return that was swallowed when the previous line was processed.</p> <h3><b>seqio()</b></h3>
<pre> Usage   : $obj-&gt;seqio($newval)
 Function: holds a Bio::SeqIO instance for handling the GFF3 ##FASTA section.
 Returns : value of seqio (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>sequence_region()</b></h3>
<pre> Usage   :
 Function: ###FIXME
 Returns : 
 Args    :
</pre> <h3><b>so()</b></h3>
<pre> Usage   : $obj-&gt;so($newval)
 Function: holds a Sequence Ontology instance
 Returns : value of so (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>validate()</b></h3>
<pre> Usage   : $obj-&gt;validate($newval)
 Function: true if encountered ontology terms in next_feature()
           mode should be validated.
 Returns : value of validate (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>version()</b></h3>
<pre> Usage   : $obj-&gt;version($newval)
 Function: version of GFF to read/write.  valid values are 1, 2, 2.5, and 3.
 Returns : value of version (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h2>INTERNAL METHODS</h2> <h3><b>_buffer_feature()</b></h3>
<pre> Usage   :
 Function: ###FIXME
 Returns : 
 Args    :
</pre> <h2><b>_handle_directive()</b></h2>
<p>this method is called for lines beginning with '##'.</p> <h2><b>_handle_feature()</b></h2>
<p>this method is called for each line not beginning with '#'. it parses the line and returns a Bio::SeqFeature::Annotated object.</p> <h3><b>_handle_non_reserved_tag()</b></h3>
<pre> Usage   : $self-&gt;_handle_non_reserved_tag($feature,$tag,$value)
 Function: Deal with non-reserved word tags in the ninth column
 Returns : An updated Bio::SeqFeature::Annotated object
 Args    : A Bio::SeqFeature::Annotated and a tag/value pair
</pre>
<p>Note that this method can be overridden in a subclass to provide special handling of non-reserved word tags.</p> <h3>organism</h3>
<p>Gets/sets the organims from the organism directive</p> <h2><b>_write_feature_1()</b></h2>
<p>write a feature in GFF v1 format. currently not implemented.</p> <h2><b>_write_feature_2()</b></h2>
<p>write a feature in GFF v2 format. currently not implemented.</p> <h2><b>_write_feature_25()</b></h2>
<p>write a feature in GFF v2.5 (aka GTF) format.</p> <h2><b>_write_feature_3()</b></h2>
<p>write a feature in GFF v3 format.</p>
