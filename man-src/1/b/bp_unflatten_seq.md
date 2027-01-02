---
title: "bp_unflatten_seq(1)"
name: "bp_unflatten_seq"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_unflatten_seq/"
description: "bp_unflatten_seq – unflatten a genbank or genbank-style feature file into a nested SeqFeature hierarchy"
---

<p>bp_unflatten_seq – unflatten a genbank or genbank-style feature file into a nested SeqFeature hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_unflatten_seq.PLS -e 3 -gff ~/cvs/bioperl-live/t/data/AE003644_Adh-genomic.gb
  bp_unflatten_seq.PLS --detail ~/cvs/bioperl-live/t/data/AE003644_Adh-genomic.gb
  bp_unflatten_seq.PLS -i foo.embl --from embl --to chadoxml -o out.chado.xml
  bp_unflatten_seq.PLS --notypemap --detail --to asciitree -ethresh 2 AE003644_Adh-genomic.gb</code></pre><h2>DESCRIPTION</h2>
<p>This script will <b>unflatten</b> a genbank or genbank-style file of SeqFeatures into a nested hierarchy.</p>
<p>See Bio::SeqFeature::Tools::Unflattener</p>
<p>In a GenBank/EMBL representation, features are 'flat' - for example, there is no link between an mRNA and a CDS, other than implicit links (eg via tags or via splice site coordinates) which may be hard to code for.</p>
<p>This is most easily illustrated with the default output format, <b>asciitree</b></p>
<p>An unflattened genbank feature set may look like this (AB077698)</p>

<pre>  Seq: AB077698
    databank_entry                                   1..2701[+]
    gene                                             
      mRNA                                           
        CDS hCHCR-G                                  80..1144[+]
        exon                                         80..1144[+]
      five_prime_UTR                                 1..79[+]
      located_sequence_feature                       137..196[+]
      located_sequence_feature                       239..292[+]
      located_sequence_feature                       617..676[+]
      located_sequence_feature                       725..778[+]
      three_prime_UTR                                1145..2659[+]
      polyA_site                                     1606..1606[+]
      polyA_site                                     2660..2660[+]
</pre>
<p>Or like this (portion of AE003734)</p>

<pre>  gene                                             
    mRNA CG3320-RA                                 
      CDS CG3320-PA                                53126..54971[-]
      exon                                         52204..53323[-]
      exon                                         53404..53631[-]
      exon                                         53688..53735[-]
      exon                                         53798..53918[-]
      exon                                         54949..55287[-]
    mRNA CG3320-RB                                 
      CDS CG3320-PB                                53383..54971[-]
      exon                                         52204..53631[-]
      exon                                         53688..53735[-]
      exon                                         53798..53918[-]
      exon                                         54949..55287[-]
</pre>
<p>The unflattening will also 'normalize' the containment hierarchy (in the sense of standardising it - e.g. making sure there is always a transcript record, even if genbank just specifies CDS and gene)</p>
<p>By default, the GenBank types will be mapped to SO types</p>
<p>See Bio::SeqFeature::Tools::TypeMapper</p> <h2>COMMAND LINE ARGUMENTS</h2>
<dl> 
<dt>-i|input FILE</dt> 
<dd>input file (can also be specified as last argument)</dd> 
<dt>-from FORMAT</dt> 
<dd>input format (defaults to genbank) <p>probably doesn't make so much sense to use this for non-flat formats; ie other than embl/genbank</p> </dd> 
<dt>-to FORMAT</dt> 
<dd>output format (defaults to asciitree) <p>should really be a format that is nested SeqFeature aware; I think this is only asciitree, chadoxml and gff3</p> </dd> 
<dt>-gff</dt> 
<dd>with export to GFF3 format (pre-3 GFFs make no sense with unflattened sequences, as they have no set way of representing feature graphs)</dd> 
<dt>-o|output FILE</dt> 
<dd>outfile defaults to STDOUT</dd> 
<dt>-detail</dt> 
<dd>show extra detail on features (asciitree mode only)</dd> 
<dt>-e|ethresh INT</dt> 
<dd>sets the error threshold on unflattening <p>by default this script will throw a wobbly if it encounters weird stuff in the genbank file - raise the error threshold to signal these to be ignored (and reported on STDERR)</p> </dd> 
<dt>-nomagic</dt> 
<dd>suppress use_magic in unflattening (see Bio::SeqFeature::Tools::Unflattener</dd> 
<dt>-notypemap</dt> 
<dd>suppress type mapping (see Bio::SeqFeature::Tools::TypeMapper</dd>
</dl> <h2>TODO</h2>
<p>Bio::SeqFeature::Tools::Unflattener allows fine-grained control over the unflattening process - need to add more options to allow this control at the command line</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<pre> Chris Mungall E&lt;lt&gt;cjm-at-bioperl.orgE&lt;gt&gt;
</pre>
