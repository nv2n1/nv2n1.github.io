---
title: "Bio::Tools::Glimmer(3)"
name: "bio-tools-glimmer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-glimmer/"
description: "Bio::Tools::Glimmer – parser for Glimmer 2.X/3.X prokaryotic and GlimmerM/GlimmerHMM eukaryotic gene predictions"
---

<p>Bio::Tools::Glimmer – parser for Glimmer 2.X/3.X prokaryotic and GlimmerM/GlimmerHMM eukaryotic gene predictions</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Tools::Glimmer;
   # file
   my $parser = Bio::Tools::Glimmer-&gt;new(-file =&gt; $file);
   # filehandle:
   $parser = Bio::Tools::Glimmer-&gt;new( -fh  =&gt; \*INPUT );
   # provide a sequence identifier (Glimmer 2.X)
   my $parser = Bio::Tools::Glimmer-&gt;new(-file =&gt; $file, -seqname =&gt; seqname);
   # force format (override automatic detection)
   my $parser = Bio::Tools::Glimmer-&gt;new(-file =&gt; $file, -format =&gt; 'GlimmerM');
   # parse the results
   # note: this class is-a Bio::Tools::AnalysisResult which implements
   # Bio::SeqAnalysisParserI, i.e., $glimmer-&gt;next_feature() is the same
   while(my $gene = $parser-&gt;next_prediction()) {
       # For eukaryotic input (GlimmerM/GlimmerHMM), $gene will be an instance
       # of Bio::Tools::Prediction::Gene, which inherits off
       # Bio::SeqFeature::Gene::Transcript, and $gene-&gt;exons() will return an
       # array of Bio::Tools::Prediction::Exon objects.
       # For prokaryotic input (Glimmer2.X/Glimmer3.X), $gene will be an
       # instance of Bio::SeqFeature::Generic
       # all exons (eukaryotic only):
       @exon_arr = $gene-&gt;exons();
       # initial exons only
       @init_exons = $gene-&gt;exons('Initial');
       # internal exons only
       @intrl_exons = $gene-&gt;exons('Internal');
       # terminal exons only
       @term_exons = $gene-&gt;exons('Terminal');
   }</code></pre><h2>DESCRIPTION</h2>
<p>This is a module for parsing Glimmer, GlimmerM and GlimmerHMM predictions. It will create gene objects from the prediction report which can be attached to a sequence using Bioperl objects, or output as GFF suitable for loading into Bio::DB::GFF for use with Gbrowse.</p>
<p>Glimmer is open source and available at &lt;http://www.cbcb.umd.edu/software/glimmer/&gt;.</p>
<p>GlimmerM is open source and available at &lt;http://www.tigr.org/software/glimmerm/&gt;.</p>
<p>GlimmerHMM is open source and available at &lt;http://www.cbcb.umd.edu/software/GlimmerHMM/&gt;.</p>
<p>Note that Glimmer 2.X will only process the first sequence in a fasta file, and the prediction report does not contain any sort of sequence identifier</p>
<p>Note that Glimmer 3.X produces two output files. This module only parses the .predict file.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Torsten Seemann</p>
<p>Mark Johnson</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Glimmer-&gt;new();
 Function: Builds a new Bio::Tools::Glimmer object 
 Returns : an instance of Bio::Tools::Glimmer
 Args    : format ('Glimmer', 'GlimmerM', 'GlimmerHMM'), seqname
</pre> <h3>analysis_method</h3>
<pre> Usage     : $glimmer-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /glimmer/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : while($gene = $glimmer-&gt;next_feature()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Glimmer result
           file. Call this method repeatedly until FALSE is returned.
           The returned object is actually a SeqFeatureI implementing object.
           This method is required for classes implementing the
           SeqAnalysisParserI interface, and is merely an alias for 
           next_prediction() at present.
 Example :
 Returns : A Bio::Tools::Prediction::Gene object.
 Args    :
</pre> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $glimmer-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Glimmer result
           file. Call this method repeatedly until FALSE is returned.
 Example :
 Returns : A Bio::Tools::Prediction::Gene object.
 Args    :
</pre> <h3>_parse_predictions</h3>
<pre> Title   : _parse_predictions()
 Usage   : $obj-&gt;_parse_predictions()
 Function: Parses the prediction section. Automatically called by
           next_prediction() if not yet done.
 Example :
 Returns :
</pre> <h3>_parse_eukaryotic</h3>
<pre> Title   : _parse_eukaryotic()
 Usage   : $obj-&gt;_parse_eukaryotic()
 Function: Parses the prediction section. Automatically called by
           next_prediction() if not yet done.
 Example :
 Returns :
</pre> <h3>_parse_prokaryotic</h3>
<pre> Title   : _parse_prokaryotic()
 Usage   : $obj-&gt;_parse_prokaryotic()
 Function: Parses the prediction section. Automatically called by
           next_prediction() if not yet done.
 Example :
 Returns :
</pre> <h3>_prediction</h3>
<pre> Title   : _prediction()
 Usage   : $gene = $obj-&gt;_prediction()
 Function: internal
 Example :
 Returns :
</pre> <h3>_add_prediction</h3>
<pre> Title   : _add_prediction()
 Usage   : $obj-&gt;_add_prediction($gene)
 Function: internal
 Example :
 Returns :
</pre> <h3>_predictions_parsed</h3>
<pre> Title   : _predictions_parsed
 Usage   : $obj-&gt;_predictions_parsed
 Function: internal
 Example :
 Returns : TRUE or FALSE
</pre> <h3>_seqname</h3>
<pre> Title   : _seqname
 Usage   : $obj-&gt;_seqname($seqname)
 Function: internal (for Glimmer 2.X)
 Example :
 Returns : String
</pre> <h3>_seqlength</h3>
<pre> Title   : _seqlength
 Usage   : $obj-&gt;_seqlength($seqlength)
 Function: internal (for Glimmer 2.X)
 Example :
 Returns : String
</pre> <h3>_format</h3>
<pre> Title   : _format
 Usage   : $obj-&gt;_format($format)
 Function: internal
 Example :
 Returns : String
</pre> <h3>_detail_file</h3>
<pre> Title   : _detail_file
 Usage   : $obj-&gt;_detail_file($filename)
 Function: internal (for Glimmer 3.X)
 Example :
 Returns : String
</pre>
