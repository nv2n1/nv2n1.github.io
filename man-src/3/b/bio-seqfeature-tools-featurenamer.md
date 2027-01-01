---
title: "Bio::SeqFeature::Tools::FeatureNamer(3)"
name: "bio-seqfeature-tools-featurenamer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-tools-featurenamer/"
description: "Bio::SeqFeature::Tools::FeatureNamer – generates unique persistent names for features"
---

<p>Bio::SeqFeature::Tools::FeatureNamer – generates unique persistent names for features</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqIO;
  use Bio::SeqFeature::Tools::FeatureNamer;
  # first fetch a genbank SeqI object
  $seqio =
    Bio::SeqIO-&gt;new(-file=&gt;'AE003644.gbk',
                    -format=&gt;'GenBank');
  $seq = $seqio-&gt;next_seq();
  $namer = Bio::SeqFeature::Tools::FeatureNamer-&gt;new;
  my @features = $seq-&gt;get_SeqFeatures;
  foreach my $feature (@features) {
    $namer-&gt;name_feature($feature) unless $feature-&gt;display_name;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper class for providing names for SeqFeatures</p>
<p>The Bio::SeqFeatureI class provides a display_name method. Typically the display_name is not set when parsing formats such as genbank - instead properties such as <b>label</b>, <b>product</b> or <b>gene</b> are set in a somewhat inconsistent manner.</p>
<p>In addition, when generating subfeatures (for example, exons that are subfeatures of a transcript feature), it is often desirable to name these subfeatures before either exporting to another format or reporting to the user.</p>
<p>This module is intended to help given uniform display_names to features and their subfeatures.</p> <h2>TODO</h2>
<p>Currently the naming policy is hardcoded. It may be desirable to allow plugging in variations on naming policies; this could be done either by subclassing, anonymous subroutines (closures) or parameterization. Contact the author if you feel you have need for a different naming policy</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Mungall</h2>
<p>Email: cjm AT fruitfly DOT org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $unflattener = Bio::SeqFeature::Tools::FeatureNamer-&gt;new();
 Function: constructor
 Example : 
 Returns : a new Bio::SeqFeature::Tools::FeatureNamer
 Args    : see below
</pre> <h3>name_feature</h3>
<pre> Title   : name_feature
 Usage   : $namer-&gt;name_feature($sf);
 Function: sets display_name
 Example :
 Returns : 
 Args    : L&lt;Bio::SeqFeatureI&gt;
</pre>
<p>This method calls <b>generate_feature_name()</b> and uses the returned value to set the display_name of the feature</p> <h3>name_contained_features</h3>
<pre> Title   : name_contained_features
 Usage   : $namer-&gt;name_contained_features($sf);
 Function: sets display_name for all features contained by sf
 Example :
 Returns : 
 Args    : L&lt;Bio::SeqFeatureI&gt;
</pre>
<p>iterates through all subfeatures of a certain feature (using get_all_SeqFeatures) and names each subfeatures, based on the generated name for the holder feature</p>
<p>A subfeature is named by concatenating the generated name of the container feature with the type and a number.</p>
<p>For example, if the containing feature is a gene with display name <b>dpp</b>, subfeatures will be named dpp-mRNA-1 dpp-mRNA2 dpp-exon1 dpp-exon2 etc</p> <h3>generate_feature_name</h3>
<pre> Title   : generate_feature_name
 Usage   : $name = $namer-&gt;generate_feature_name($sf);
 Function: derives a sensible human readable name for a $sf
 Example :
 Returns : str
 Args    : L&lt;Bio::SeqFeatureI&gt;
</pre>
<p>returns a generated name (but does not actually set display_name).</p>
<p>If display_name is already set, the method will return this</p>
<p>Otherwise, the name will depend on the property:</p>
<dl> 
<dt>label</dt> 
 
<dt>product</dt> 
 
<dt>gene</dt> 
 
<dt>locus_tag</dt> 

</dl>
<p>(in order of priority)</p>
