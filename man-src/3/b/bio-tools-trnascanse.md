---
title: "Bio::Tools::tRNAscanSE(3)"
name: "bio-tools-trnascanse"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-trnascanse/"
description: "Bio::Tools::tRNAscanSE – A parser for tRNAscan-SE output"
---

<p>Bio::Tools::tRNAscanSE – A parser for tRNAscan-SE output</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Tools::tRNAscanSE;
   my $parser = Bio::Tools::tRNAscanSE-&gt;new(-file =&gt; 'result.tRNAscanSE');
   # parse the results
   while( my $gene = $parser-&gt;next_prediction ) {
       @exon_arr = $gene-&gt;get_SeqFeatures();
   }</code></pre><h2>DESCRIPTION</h2>
<p>This script will parse tRNAscan-SE output. Just the tabular output of the tRNA locations in the genome for now.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::tRNAscanSE-&gt;new();
 Function: Builds a new Bio::Tools::tRNAscanSE object 
 Returns : an instance of Bio::Tools::tRNAscanSE
 Args    : -fh/-file for input filename
           -genetag =&gt; primary tag used in gene features (default 'tRNA_gene')
           -exontag =&gt; primary tag used in exon features (default 'tRNA_exon')
           -srctag  =&gt; source tag used in all features (default 'tRNAscan-SE')
</pre> <h3>gene_tag</h3>
<pre> Title   : gene_tag
 Usage   : $obj-&gt;gene_tag($newval)
 Function: Get/Set the value used for the 'gene_tag' of genes
           Default is 'tRNA_gene' as set by the global $GeneTag
 Returns : value of gene_tag (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>source_tag</h3>
<pre> Title   : source_tag
 Usage   : $obj-&gt;source_tag($newval)
 Function: Get/Set the value used for the 'source_tag' of exons and genes
           Default is 'tRNAscan-SE' as set by the global $SrcTag
 Returns : value of source_tag (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>exon_tag</h3>
<pre> Title   : exon_tag
 Usage   : $obj-&gt;exon_tag($newval)
 Function: Get/Set the value used for the 'primary_tag' of exons
           Default is 'tRNA_exon' as set by the global $ExonTag
 Returns : value of exon_tag (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>analysis_method</h3>
<pre> Usage     : $genscan-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /tRNAscan-SE/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : while($gene = $genscan-&gt;next_feature()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Genscan result
           file. Call this method repeatedly until FALSE is returned.
           The returned object is actually a SeqFeatureI implementing object.
           This method is required for classes implementing the
           SeqAnalysisParserI interface, and is merely an alias for 
           next_prediction() at present.
 Example :
 Returns : A Bio::SeqFeature::Generic object.
 Args    :
See also : L&lt;Bio::SeqFeature::Generic&gt;
</pre> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $genscan-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Genscan result
           file. Call this method repeatedly until FALSE is returned.
 Example :
 Returns : A Bio::SeqFeature::Generic object.
 Args    :
See also : L&lt;Bio::SeqFeature::Generic&gt;
</pre>
