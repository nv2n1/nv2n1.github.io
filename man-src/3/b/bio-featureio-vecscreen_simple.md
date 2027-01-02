---
title: "Bio::FeatureIO::vecscreen_simple(3)"
name: "bio-featureio-vecscreen_simple"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureio-vecscreen_simple/"
description: "Bio::FeatureIO::vecscreen_simple – read/write features from NCBI vecscreen -f 3 output"
---

<p>Bio::FeatureIO::vecscreen_simple – read/write features from NCBI vecscreen -f 3 output</p> <h2>SYNOPSIS</h2>
<pre><code>    # read features 
    my $fin = Bio::FeatureIO-&gt;new(-file=&gt;'vecscreen.out',
                                  -format=&gt;'vecscreen_simple');
    my @vec_regions;
    while (my $f = $fin-&gt;next_feature) {
      push @vec_regions, $f;
    }
    
    # write features NOT IMPLEMENTED</code></pre><h2>DESCRIPTION</h2>
<p>vecscreen is a system for quickly identifying segments of a nucleic acid sequence that may be of vector origin. NCBI developed vecscreen to minimize the incidence and impact of vector contamination in public sequence databases. GenBank Annotation Staff use vecscreen to verify that sequences submitted for inclusion in the database are free from contaminating vector sequence. Any sequence can be screened for vector contamination using vecscreen.</p>
<p>This module provides parsing for vecscreen '-f 3' output, described in the vecscreen documentation as 'Text list, no alignments'</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre> bioperl-l@bioperl.org                  - General discussion
 http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre> http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Robert Buels</h2>
<p>Email rmb32 AT cornell.edu</p> <h2>CONTRIBUTORS</h2>
<p>Based on ptt.pm by Torsten Seeman</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_initialize</h3>
<p>Title : _initialize Function: Reading? parses the header of the input <br/> Writing?</p> <h3>next_feature</h3>
<pre>  Title   : next_feature
  Usage   : $io-&gt;next_feature()
  Function: read the next feature from the vecscreen output file
  Args    : none
  Returns : Bio::SeqFeatureI object
</pre> <h3>write_feature (NOT IMPLEMENTED)</h3>
<pre>  Title   : write_feature
  Usage   : $io-&gt;write_feature($feature)
  Function: write a Bio::SeqFeatureI object in vecscreen -f 3 format
  Example :
  Args    : Bio::SeqFeatureI object
  Returns :
</pre>
