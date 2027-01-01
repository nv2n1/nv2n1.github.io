---
title: "Bio::SeqFeature::Tools::TypeMapper(3)"
name: "bio-seqfeature-tools-typemapper"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-tools-typemapper/"
description: "Bio::SeqFeature::Tools::TypeMapper – maps $seq_feature->primary_tag"
---

<p>Bio::SeqFeature::Tools::TypeMapper – maps $seq_feature-&gt;primary_tag</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqIO;
  use Bio::SeqFeature::Tools::TypeMapper;
  # first fetch a genbank SeqI object
  $seqio =
    Bio::SeqIO-&gt;new(-file=&gt;'AE003644.gbk',
                    -format=&gt;'GenBank');
  $seq = $seqio-&gt;next_seq();
  $tm = Bio::SeqFeature::Tools::TypeMapper-&gt;new;
  # map all the types in the sequence
  $tm-&gt;map_types(-seq=&gt;$seq,
                 {CDS=&gt;'ORF',
                  variation=&gt;sub {
                      my $f = shift;
                      $f-&gt;length &gt; 1 ?
                        'variation' : 'SNP'
                  },
                 });
   # alternatively, use the hardcoded SO mapping
   $tm-&gt;map_types_to_SO(-seq=&gt;$seq);</code></pre><h2>DESCRIPTION</h2>
<p>This class implements an object for mapping between types; for example, the types in a genbank feature table, and the types specified in the Sequence Ontology.</p>
<p>You can specify your own mapping, either as a simple hash index, or by providing your own subroutines.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                         - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Mungall</h2>
<p>Email: cjm@fruitfly.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $unflattener = Bio::SeqFeature::Tools::TypeMapper-&gt;new();
 Function: constructor
 Example : 
 Returns : a new Bio::SeqFeature::Tools::TypeMapper
 Args    : see below
</pre> <h3>typemap</h3>
<pre> Title   : typemap
 Usage   : $obj-&gt;typemap($newval)
 Function: 
 Example : 
 Returns : value of typemap (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>map_types</h3>
<pre> Title   : map_types
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
 dgg: added -undefined =&gt; &quot;region&quot; option to produce all valid SO mappings.
</pre> <h3>map_types_to_SO</h3>
<pre> Title   : map_types_to_SO
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre>
<p>hardcodes the genbank to SO mapping</p>
<p>Based on revision 1.22 of SO</p>
<p>Please see the actual code for the mappings</p>
<p>Taken from</p>
<p>&lt;http://sequenceontology.org/resources/mapping/FT_SO.txt&gt;</p>
<p>dgg: separated out FT_SO_map for caller changes. Update with:</p>

<pre>  open(FTSO,&quot;curl -s http://sequenceontology.org/resources/mapping/FT_SO.txt|&quot;);
  while(&lt;FTSO&gt;){
    chomp; ($ft,$so,$sid,$ftdef,$sodef)= split&quot;\t&quot;;
    print &quot;     '$ft' =&gt; '$so',\n&quot; if($ft &amp;&amp; $so &amp;&amp; $ftdef);             
  }
</pre> <h3>get_relationship_type_by_parent_child</h3>
<pre> Title   : get_relationship_type_by_parent_child
 Usage   : $type = $tm-&gt;get_relationship_type_by_parent_child($parent_sf, $child_sf);
 Usage   : $type = $tm-&gt;get_relationship_type_by_parent_child('mRNA', 'protein');
 Function: given two features where the parent contains the child,
           will determine what the relationship between them in
 Example :
 Returns : 
 Args    : parent SeqFeature, child SeqFeature OR
           parent type string, child type string OR
</pre>
<p>bioperl Seq::FeatureHolderI hierarchies are equivalent to unlabeled graphs (where parent nodes are the containers, and child nodes are the features being contained). For example, a feature of type mRNA can contain features of type exon.</p>
<p>Some external representations (eg chadoxml or chaosxml) require that the edges in the feature relationship graph are labeled. For example, the type between mRNA and exon would be <b>part_of</b>. Although it stretches the bioperl notion of containment, we could have a CDS contained by an mRNA (for example, the Bio::SeqFeature::Tools::Unflattener module takes genbank records and makes these kind of links. The relationship here would be <b>produced_by</b></p>
<p>In chado speak, the child is the <b>subject</b> feature and the parent is the <b>object</b> feature</p>
