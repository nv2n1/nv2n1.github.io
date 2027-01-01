---
title: "Bio::Tools::Genomewise(3)"
name: "bio-tools-genomewise"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-genomewise/"
description: "Bio::Tools::Genomewise – Results of one Genomewise run"
---

<p>Bio::Tools::Genomewise – Results of one Genomewise run</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Genomewise;
  my $gw = Bio::Tools::Genomewise(-file=&gt;"genomewise.out");
  while (my $gene = $gw-&gt;next_prediction){
      my @transcripts = $gene-&gt;transcripts;
      foreach my $t(@transcripts){
        my @exons =  $t-&gt;exons;
        foreach my $e(@exons){
            print $e-&gt;start." ".$e-&gt;end."\n";
        }
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the parser for the output of Genewise. It takes either a file handle or a file name and returns a Bio::SeqFeature::Gene::GeneStructure object. You will need to specify the proper target sequence id on the object with the $feature-&gt;seq_id($seqid).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Fugu Team, Jason Stajich</h2>
<pre> Email: fugui-at-worf.fugu-sg.org
        jason-at-bioperl-dot-org
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $obj-&gt;new(-file=&gt;&quot;genewise.out&quot;);
           $obj-&gt;new(-fh=&gt;\*GW);
 Function: Constructor for genomewise wrapper. Takes either a file or filehandle
 Example :
 Returns : L&lt;Bio::Tools::Genomewise&gt;
</pre> <h3>_get_strand</h3>
<pre> Title   : _get_strand
 Usage   : $obj-&gt;_get_strand
 Function: takes start and end values, swap them if start&gt;end and returns end
 Example :
 Returns :$start,$end,$strand
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $obj-&gt;score
 Function: get/set for score info
 Example :
 Returns : a score value
</pre> <h3>_prot_id</h3>
<pre> Title   : _prot_id
 Usage   : $obj-&gt;_prot_id
 Function: get/set for protein id 
 Example :
 Returns :a protein id
</pre> <h3>_target_id</h3>
<pre> Title   : _target_id
 Usage   : $obj-&gt;_target_id
 Function: get/set for genomic sequence id
 Example :
 Returns :a target id
</pre> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $genewise-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the gene structure prediction of the Genomewise result
           file. Call this method repeatedly until FALSE is returned.
 Example :
 Returns : a Bio::SeqFeature::Gene::GeneStructure object
 Args    :
</pre>
