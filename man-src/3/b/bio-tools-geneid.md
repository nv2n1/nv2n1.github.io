---
title: "Bio::Tools::Geneid(3)"
name: "bio-tools-geneid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-geneid/"
description: "Bio::Tools::Geneid – Results of one geneid run"
---

<p>Bio::Tools::Geneid – Results of one geneid run</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Geneid;
  my $gid = Bio::Tools::Geneid(-file =&gt; "geneid.out");
  while (my $gene = $gid-&gt;next_prediction)
  {
    my @transcripts = $gene-&gt;transcripts;
      foreach my $t (@transcripts)
      {
        my @exons = $t-&gt;exons;
        foreach my $e (@exons)
        {
          printf("Exon %d..%d\n", $e-&gt;start, $e-&gt;end);
        }
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the parser for the output of geneid by Enrique Blanco and Roderic Guigó (IMIM-UPF). See http://www1.imim.es/software/geneid. It relies on native geneid output format internally and will work with geneid versions 1.0 and 1.1. Currently this module supports only the default mode of operation which is to predict exons and assemble an optimal gene prediction.</p>
<p>It takes either a file handle or a file name and returns a Bio::SeqFeature::Gene::GeneStructure object.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Keith James</h2>
<pre> Email: kdj@sanger.ac.uk
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $obj-&gt;new(-file = &quot;&lt;geneid.out&quot;);
           $obj-&gt;new(-fh =&gt; \*GI);
 Function: Constructor for geneid wrapper. Takes either a file
         : or filehandle
 Returns : L&lt;Bio::Tools::Geneid&gt;
</pre> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $geneid-&gt;next_prediction)
           {
               # do something
           }
 Function: Returns the gene structure prediction of the geneid result
           file. Call this method repeatedly until FALSE is returned.
 Returns : A Bio::SeqFeature::Gene::GeneStructure object
 Args    : None
</pre> <h3>_add_exon</h3>
<pre> Title   : _add_exon
 Usage   : $obj-&gt;_add_exon($gene, $transcript, ... exon data ...)
 Function: Adds a new exon to both gene and transcript from the data
         : supplied as args
 Example :
 Returns : Nothing
</pre> <h3>_set_strand</h3>
<pre> Title   : _set_strand
 Usage   : $obj-&gt;_set_strand($gene)
 Function: Sets the overall gene strand to the same strand as all
         : the exons if they are all on the same strand, or to strand 0
         : if the exons are on different strands.
 Example :
 Returns : Nothing
</pre> <h3>_target_id</h3>
<pre> Title   : _target_id
 Usage   : $obj-&gt;_target_id
 Function: get/set for genomic sequence id
 Example :
 Returns : A target ID
</pre>
