---
title: "Bio::Tools::QRNA(3)"
name: "bio-tools-qrna"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-qrna/"
description: "Bio::Tools::QRNA – A Parser for qrna output"
---

<p>Bio::Tools::QRNA – A Parser for qrna output</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::QRNA;
  my $parser = Bio::Tools::QRNA-&gt;new(-file =&gt; $qrnaoutput);
  while( my $feature = $parser-&gt;next_feature ) {
    # do something here
  }</code></pre><h2>DESCRIPTION</h2>
<p>Parses QRNA output (E.Rivas: http://selab.janelia.org/software.html ftp://selab.janelia.org/pub/software/qrna/).</p>
<p>This module is not complete, but currently it packs information from each QRNA alignment into a single Bio::SeqFeature::Generic object.</p>
<p>Not all options for QRNA output have been tested or tried. It has been tested on sliding window output (-w -x) and shuffled output (-b or -B).</p>
<p>See t/QRNA.t for example usage.</p>
<p>At some point we may have more complicated feature object which will support this data rather than forcing most of the information into tag/value pairs in a SeqFeature::Generic.</p>
<p>Running with -verbose =&gt; 1 will store extra data in the feature. The entire unparsed entry for a particular feature will be stored as a string in the tag 'entry' it is accessible via:</p>

<pre>  my ($entry) = $f-&gt;each_tag_value('entry');
</pre>
<p>The winning model for any given alignment test will be the name stored in the primary_tag field of feature. The bit score will stored in the score field. The logoddpost is available via the a tag/value pair. This example code will show how to print out the score and log odds post for each model.</p>

<pre>  # assuming you got a feature already
  print &quot;model score logoddspost\n&quot;;
  foreach my $model ( qw(OTH COD RNA) ) {
    my ($score)       = $f-&gt;get_tag_values(&quot;$model\_score&quot;);
    my ($logoddspost) = $f-&gt;get_tag_values(&quot;$model\_logoddspost&quot;);
    print &quot;$model $score $logoddspost\n&quot;;
  }
</pre>
<p>The start and end of the alignment for both the query and hit sequence are available through the Bio::SeqFeature::FeaturePair interface, specifically Bio::SeqFeature::FeaturePair::feature1 and Bio::SeqFeature::FeaturePair::feature2. Additionally if you have run QRNA with an input file which has the location of the alignment stored in the FASTA filename as in (ID/START-END) which is the default output format from Bio::AlignIO::fasta produced alignment output, this module will re-number start/end for the two sequences so they are in the actual coordinates of the sequence rather than the relative coordinates of the alignment. You may find the bioperl utillity script search2alnblocks useful in creating your input files for QRNA.</p>
<p>Some other words of warning, QRNA uses a 0 based numbering system for sequence locations, Bioperl uses a 1 based system. You'll notice that locations will be +1 they are reported in the raw QRNA output.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::QRNA-&gt;new();
 Function: Builds a new Bio::Tools::QRNA object 
 Returns : an instance of Bio::Tools::QRNA
 Args    : -fh/-file filehandle/filename standard input for 
                     Bio::Root:IO objects
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : my $feature = $parser-&gt;next_feature
 Function: Get the next QRNA feature
 Returns : 
 Args    :
</pre> <h3>PAM_model</h3>
<pre> Title   : PAM_model
 Usage   : $obj-&gt;PAM_model($newval)
 Function: 
 Example : 
 Returns : value of PAM_model (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>RNA_model</h3>
<pre> Title   : RNA_model
 Usage   : $obj-&gt;RNA_model($newval)
 Function: 
 Example : 
 Returns : value of RNA_model (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>seq_file</h3>
<pre> Title   : seq_file
 Usage   : $obj-&gt;seq_file($newval)
 Function: 
 Example : 
 Returns : value of seq_file (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>program_name</h3>
<pre> Title   : program_name
 Usage   : $obj-&gt;program_name($newval)
 Function: 
 Example : 
 Returns : value of program_name (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>program_version</h3>
<pre> Title   : program_version
 Usage   : $obj-&gt;program_version($newval)
 Function: 
 Example : 
 Returns : value of program_version (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>program_date</h3>
<pre> Title   : program_date
 Usage   : $obj-&gt;program_date($newval)
 Function: 
 Example : 
 Returns : value of program_date (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
