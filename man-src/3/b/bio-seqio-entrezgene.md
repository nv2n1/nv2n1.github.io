---
title: "Bio::SeqIO::entrezgene(3)"
name: "bio-seqio-entrezgene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-entrezgene/"
description: "Bio::SeqIO::entrezgene – Entrez Gene ASN1 parser"
---

<p>Bio::SeqIO::entrezgene – Entrez Gene ASN1 parser</p> <h2>VERSION</h2>
<p>version 1.73</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::SeqIO;
   # don't instantiate directly - instead do
   my $seqio = Bio::SeqIO-&gt;new(-format =&gt; 'entrezgene',
                               -file =&gt; $file);
   my $gene = $seqio-&gt;next_seq;</code></pre><h2>DESCRIPTION</h2>
<p>This is EntrezGene ASN bioperl parser. It is built on top of Bio::ASN1::EntrezGene, a low level ASN parser built by Mingyi Liu (&lt;http://sourceforge.net/projects/egparser&gt;). The easiest way to use it is shown above.</p>
<p>You will get most of the Entrez Gene annotation such as gene symbol, gene name and description, accession numbers associated with the gene, etc. Almost all of these are given as Bio::AnnotationI objects.</p>
<p>If you need all the data do:</p>

<pre>   my $seqio = Bio::SeqIO-&gt;new(-format =&gt; 'entrezgene',
                               -file =&gt; $file,
                               -debug =&gt; 'on' );
   my ($gene,$genestructure,$uncaptured) = $seqio-&gt;next_seq;
</pre>
<p>The second variable returned, $genestructure, is a Bio::Cluster::SequenceFamily object. It contains all Refseqs and the genomic contigs that are associated with the particular gene. The third variable, $uncaptured, is a reference to a plain array.</p>
<p>You can also modify the output to allow back compatibility with the old LocusLink parser:</p>

<pre>   my $seqio = Bio::SeqIO-&gt;new(-format =&gt; 'entrezgene',
                               -file =&gt; $file,
                               -locuslink =&gt; 'convert');
</pre>
<p>The &quot;-debug&quot; and &quot;-locuslink&quot; options slow down the parser.</p>
<p>Example code which looks for ontology terms:</p>

<pre>  my $eio = new Bio::SeqIO(-file =&gt; $file,
                           -format =&gt; 'entrezgene',
                           -service_record =&gt; 'yes');
  while (my $seq = $eio-&gt;next_seq) {
    my $gid = $seq-&gt;accession_number;
    foreach my $ot ($ann-&gt;get_Annotations('OntologyTerm')) {
      next if ($ot-&gt;term-&gt;authority eq 'STS marker'); # No STS markers
      my $evid = $ot-&gt;comment;
      $evid =~ s/evidence: //i;
      my @ref = $ot-&gt;term-&gt;get_references;
      my $id = $ot-&gt;identifier;
      my $fid = 'GO:' . sprintf(&quot;%07u&quot;,$id);
      print join(&quot;\t&quot;,$gid, $ot-&gt;ontology-&gt;name, $ot-&gt;name, $evid,
        $fid, @ref?$ref[0]-&gt;medline:''), &quot;\n&quot;;
    }
  }
</pre> <h2>_process_products_coordinates</h2>
<p>To do:</p> <h2>_process_prop</h2>
<p>To do: process GO</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org              - General discussion
  http://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-asn1-entrezgene/issues
</pre> <h2>AUTHOR</h2>
<p>Stefan Kirov &lt;skirov@utk.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) by Stefan Kirov &lt;skirov@utk.edu&gt;.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
