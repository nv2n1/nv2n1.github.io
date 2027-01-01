---
title: "Bio::SeqFeature::Tools::Unflattener(3)"
name: "bio-seqfeature-tools-unflattener"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-tools-unflattener/"
description: "Bio::SeqFeature::Tools::Unflattener – turns flat list of genbank-sourced features into a nested SeqFeatureI hierarchy"
---

<p>Bio::SeqFeature::Tools::Unflattener – turns flat list of genbank-sourced features into a nested SeqFeatureI hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  # standard / generic use - unflatten a genbank record
  use Bio::SeqIO;
  use Bio::SeqFeature::Tools::Unflattener;
  # generate an Unflattener object
  $unflattener = Bio::SeqFeature::Tools::Unflattener-&gt;new;
  # first fetch a genbank SeqI object
  $seqio =
    Bio::SeqIO-&gt;new(-file=&gt;'AE003644.gbk',
                    -format=&gt;'GenBank');
  my $out =
    Bio::SeqIO-&gt;new(-format=&gt;'asciitree');
  while ($seq = $seqio-&gt;next_seq()) {
    # get top level unflattended SeqFeatureI objects
    $unflattener-&gt;unflatten_seq(-seq=&gt;$seq,
                                -use_magic=&gt;1);
    $out-&gt;write_seq($seq);
    @top_sfs = $seq-&gt;get_SeqFeatures;
    foreach my $sf (@top_sfs) {
        # do something with top-level features (eg genes)
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Most GenBank entries for annotated genomic DNA contain a <b>flat</b> list of features. These features can be parsed into an equivalent flat list of Bio::SeqFeatureI objects using the standard Bio::SeqIO classes. However, it is often desirable to <b>unflatten</b> this list into something resembling actual <b>gene models</b>, in which genes, mRNAs and CDSs are <b>nested</b> according to the nature of the gene model.</p>
<p>The BioPerl object model allows us to store these kind of associations between SeqFeatures in <b>containment hierarchies</b> -- any SeqFeatureI object can contain nested SeqFeatureI objects. The Bio::SeqFeature::Tools::Unflattener object facilitates construction of these hierarchies from the underlying GenBank flat-feature-list representation.</p>
<p>For example, if you were to look at a typical GenBank DNA entry, say, <b>AE003644</b>, you would see a flat list of features:</p>

<pre>  source
  gene CG4491
  mRNA CG4491-RA
  CDS CG4491-PA
  gene tRNA-Pro
  tRNA tRNA-Pro
  gene CG32954
  mRNA CG32954-RA
  mRNA CG32954-RC
  mRNA CG32954-RB
  CDS CG32954-PA
  CDS CG32954-PB
  CDS CG32954-PC
</pre>
<p>These features have sequence locations, but it is not immediately clear how to write code such that each mRNA is linked to the appropriate CDS (other than relying on IDs which is very bad)</p>
<p>We would like to convert the above list into the <b>containment</b> <b>hierarchy</b>, shown below:</p>

<pre>  source
  gene
    mRNA CG4491-RA
      CDS CG4491-PA
      exon
      exon
  gene
    tRNA tRNA-Pro
      exon
  gene
    mRNA CG32954-RA
      CDS CG32954-PA
      exon
      exon
    mRNA CG32954-RC
      CDS CG32954-PC
      exon
      exon
    mRNA CG32954-RB
      CDS CG32954-PB
      exon
      exon
</pre>
<p>Where each feature is nested underneath its container. Note that exons have been automatically inferred (even for tRNA genes).</p>
<p>We do this using a call on a Bio::SeqFeature::Tools::Unflattener object</p>

<pre>  @sfs = $unflattener-&gt;unflatten_seq(-seq=&gt;$seq);
</pre>
<p>This would return a list of the <b>top level</b> (i.e. container) SeqFeatureI objects - in this case, genes. Other top level features are possible; for instance, the <b>source</b> feature which is always present, and other features such as <b>variation</b> or <b>misc_feature</b> types.</p>
<p>The containment hierarchy can be accessed using the <b>get_SeqFeature()</b> call on any feature object - see Bio::SeqFeature::FeatureHolderI. The following code will traverse the containment hierarchy for a feature:</p>

<pre>  sub traverse {
    $sf = shift;   #  $sf isa Bio::SeqfeatureI
    # ...do something with $sf!
    # depth first traversal of containment tree
    @contained_sfs = $sf-&gt;get_SeqFeatures;
    traverse($_) foreach @contained_sfs;
  }
</pre>
<p>Once you have built the hierarchy, you can do neat stuff like turn the features into 'rich' feature objects (eg Bio::SeqFeature::Gene::GeneStructure) or convert to a suitable format such as GFF3 or chadoxml (after mapping to the Sequence Ontology); this step is not described here.</p> <h2>USING MAGIC</h2>
<p>Due to the quixotic nature of how features are stored in GenBank/EMBL/DDBJ, there is no guarantee that the default behaviour of this module will produce perfect results. Sometimes it is hard or impossible to build a correct containment hierarchy if the information provided is simply too lossy, as is often the case. If you care deeply about your data, you should always manually inspect the resulting containment hierarchy; you may have to customise the algorithm for building the hierarchy, or even manually tweak the resulting hierarchy. This is explained in more detail further on in the document.</p>
<p>However, if you are satisfied with the default behaviour, then you do not need to read any further. Just make sure you set the parameter <b>use_magic</b> - this will invoke incantations which will magically produce good results no matter what the idiosyncracies of the particular GenBank record in question.</p>
<p>For example</p>

<pre>  $unflattener-&gt;unflatten_seq(-seq=&gt;$seq,
                              -use_magic=&gt;1);
</pre>
<p>The success of this depends on the phase of the moon at the time the entry was submitted to GenBank. Note that the magical recipe is being constantly improved, so the results of invoking magic may vary depending on the bioperl release.</p>
<p>If you are skeptical of magic, or you wish to exact fine grained control over how the entry is unflattened, or you simply wish to understand more about how this crazy stuff works, then read on!</p> <h2>PROBLEMATIC DATA AND INCONSISTENCIES</h2>
<p>Occasionally the Unflattener will have problems with certain records. For example, the record may contain inconsistent data - maybe there is an <b>exon</b> entry that has no corresponding <b>mRNA</b> location.</p>
<p>The default behaviour is to throw an exception reporting the problem, if the problem is relatively serious - for example, inconsistent data.</p>
<p>You can exert more fine grained control over this - perhaps you want the Unflattener to do the best it can, and report any problems. This can be done - refer to the methods.</p>

<pre>  error_threshold()
  get_problems()
  report_problems()
  ignore_problems()
</pre> <h2>ALGORITHM</h2>
<p>This is the default algorithm; you should be able to override any part of it to customise.</p>
<p>The core of the algorithm is in two parts</p>
<dl> 
<dt>Partitioning the flat feature list into groups</dt> 
 
<dt>Resolving the feature containment hierarchy for each group</dt> 

</dl>
<p>There are other optional steps after the completion of these two steps, such as <b>inferring exons</b>; we now describe in more detail what is going on.</p> <h3>Partitioning into groups</h3>
<p>First of all the flat feature list is partitioned into <b>group</b>s.</p>
<p>The default way of doing this is to use the <b>gene</b> attribute; if we look at two features from GenBank accession AE003644.3:</p>

<pre>     gene            20111..23268
                     /gene=&quot;noc&quot;
                     /locus_tag=&quot;CG4491&quot;
                     /note=&quot;last curated on Thu Dec 13 16:51:32 PST 2001&quot;
                     /map=&quot;35B2-35B2&quot;
                     /db_xref=&quot;FLYBASE:FBgn0005771&quot;
     mRNA            join(20111..20584,20887..23268)
                     /gene=&quot;noc&quot;
                     /locus_tag=&quot;CG4491&quot;
                     /product=&quot;CG4491-RA&quot;
                     /db_xref=&quot;FLYBASE:FBgn0005771&quot;
</pre>
<p>Both these features share the same /gene tag which is &quot;noc&quot;, so they correspond to the same gene model (the CDS feature is not shown, but this also has a tag-value /gene=&quot;noc&quot;).</p>
<p>Not all groups need to correspond to gene models, but this is the most common use case; later on we shall describe how to customise the grouping.</p>
<p>Sometimes other tags have to be used; for instance, if you look at the entire record for AE003644.3 you will see you actually need the use the /locus_tag attribute. This attribute is actually <b>not present</b> in most records!</p>
<p>You can override this:</p>

<pre>  $collection-&gt;unflatten_seq(-seq=&gt;$seq, -group_tag=&gt;'locus_tag');
</pre>
<p>Alternatively, if you <b>-use_magic</b>, the object will try and make a guess as to what the correct group_tag should be.</p>
<p>At the end of this step, we should have a list of groups - there is no structure within a group; the group just serves to partition the flat features. For the example data above, we would have the following groups.</p>

<pre>  [ source ]
  [ gene mRNA CDS ]
  [ gene mRNA CDS ]
  [ gene mRNA CDS ]
  [ gene mRNA mRNA mRNA CDS CDS CDS ]
</pre>
<p><i>Multicopy Genes</i></p>
<p>Multicopy genes are usually rRNAs or tRNAs that are duplicated across the genome. Because they are functionally equivalent, and usually have the same sequence, they usually have the same group_tag (ie gene symbol); they often have a /note tag giving copy number. This means they will end up in the same group. This is undesirable, because they are spatially disconnected.</p>
<p>There is another step, which involves splitting spatially disconnected groups into distinct groups</p>
<p>this would turn this</p>

<pre> [gene-rrn3 rRNA-rrn3 gene-rrn3 rRNA-rrn3]
</pre>
<p>into this</p>

<pre> [gene-rrn3 rRNA-rrn3] [gene-rrn3 rRNA-rrn3]
</pre>
<p>based on the coordinates</p>
<p><i>What next?</i></p>
<p>The next step is to add some structure to each group, by making <b>containment hierarchies</b>, trees that represent how the features interrelate</p> <h3>Resolving the containment hierarchy</h3>
<p>After the grouping is done, we end up with a list of groups which probably contain features of type 'gene', 'mRNA', 'CDS' and so on.</p>
<p>Singleton groups (eg the 'source' feature) are ignored at this stage.</p>
<p>Each group is itself flat; we need to add an extra level of organisation. Usually this is because different spliceforms (represented by the 'mRNA' feature) can give rise to different protein products (indicated by the 'CDS' feature). We want to correctly associate mRNAs to CDSs.</p>
<p>We want to go from a group like this:</p>

<pre>  [ gene mRNA mRNA mRNA CDS CDS CDS ]
</pre>
<p>to a containment hierarchy like this:</p>

<pre>  gene
    mRNA
      CDS
    mRNA
      CDS
    mRNA
      CDS
</pre>
<p>In which each CDS is nested underneath the correct corresponding mRNA.</p>
<p>For entries that contain no alternate splicing, this is simple; we know that the group</p>

<pre>  [ gene mRNA CDS ]
</pre>
<p>Must resolve to the tree</p>

<pre>  gene
    mRNA
      CDS
</pre>
<p>How can we do this in entries with alternate splicing? The bad news is that there is no guaranteed way of doing this correctly for any GenBank entry. Occasionally the submission will have been done in such a way as to reconstruct the containment hierarchy. However, this is not consistent across databank entries, so no generic solution can be provided by this object. This module does provide the framework within which you can customise a solution for the particular dataset you are interested in - see later.</p>
<p>The good news is that there is an inference we can do that should produce pretty good results the vast majority of the time. It uses splice coordinate data - this is the default behaviour of this module, and is described in detail below.</p> <h3>Using splice site coordinates to infer containment</h3>
<p>If an mRNA is to be the container for a CDS, then the splice site coordinates (or intron coordinates, depending on how you look at it) of the CDS must fit inside the splice site coordinates of the mRNA.</p>
<p>Ambiguities can still arise, but the results produced should still be reasonable and consistent at the sequence level. Look at this fake example:</p>

<pre>  mRNA    XXX---XX--XXXXXX--XXXX         join(1..3,7..8,11..16,19..23)
  mRNA    XXX-------XXXXXX--XXXX         join(1..3,11..16,19..23)
  CDS                 XXXX--XX           join(13..16,19..20)
  CDS                 XXXX--XX           join(13..16,19..20)
</pre>
<p>[obviously the positions have been scaled down]</p>
<p>We cannot unambiguously match mRNA with CDS based on splice sites, since both CDS share the splice site locations 16^17 and 18^19. However, the consequences of making a wrong match are probably not very severe. Any annotation data attached to the first CDS is probably identical to the seconds CDS, other than identifiers.</p>
<p>The default behaviour of this module is to make an arbitrary call where it is ambiguous (the mapping will always be bijective; i.e. one mRNA -&gt; one CDS).</p>
<p>[TODO: NOTE: not tested on EMBL data, which may not be bijective; ie two mRNAs can share the same CDS??]</p>
<p>This completes the building of the containment hierarchy; other optional step follow</p> <h2>POST-GROUPING STEPS</h2> <h3>Inferring exons from mRNAs</h3>
<p>This step always occurs if <b>-use_magic</b> is invoked.</p>
<p>In a typical GenBank entry, the exons are <b>implicit</b>. That is they can be inferred from the mRNA location.</p>
<p>For example:</p>

<pre>     mRNA            join(20111..20584,20887..23268)
</pre>
<p>This tells us that this particular transcript has two exons. In bioperl, the mRNA feature will have a 'split location'.</p>
<p>If we call</p>

<pre>  $unflattener-&gt;feature_from_splitloc(-seq=&gt;$seq);
</pre>
<p>This will generate the necessary exon features, and nest them under the appropriate mRNAs. Note that the mRNAs will no longer have split locations - they will have simple locations spanning the extent of the exons. This is intentional, to avoid redundancy.</p>
<p>Occasionally a GenBank entry will have both implicit exons (from the mRNA location) <b>and</b> explicit exon features.</p>
<p>In this case, exons will still be transferred. Tag-value data from the explicit exon will be transferred to the implicit exon. If exons are shared between mRNAs these will be represented by different objects. Any inconsistencies between implicit and explicit will be reported.</p>
<p><i>tRNAs and other noncoding RNAs</i></p>
<p>exons will also be generated from these features</p> <h3>Inferring mRNAs from CDS</h3>
<p>Some GenBank entries represent gene models using features of type gene, mRNA and CDS; some entries just use gene and CDS.</p>
<p>If we only have gene and CDS, then the containment hierarchies will look like this:</p>

<pre>  gene
    CDS
</pre>
<p>If we want the containment hierarchies to be uniform, like this</p>

<pre>  gene
    mRNA
      CDS
</pre>
<p>Then we must create an mRNA feature. This will have identical coordinates to the CDS. The assumption is that there is either no untranslated region, or it is unknown.</p>
<p>To do this, we can call</p>

<pre>   $unflattener-&gt;infer_mRNA_from_CDS(-seq=&gt;$seq);
</pre>
<p>This is taken care of automatically, if <b>-use_magic</b> is invoked.</p> <h2>ADVANCED</h2> <h3>Customising the grouping of features</h3>
<p>The default behaviour is suited mostly to building models of protein coding genes and noncoding genes from genbank genomic DNA submissions.</p>
<p>You can change the tag used to partition the feature by passing in a different group_tag argument - see the <b>unflatten_seq()</b> method</p>
<p>Other behaviour may be desirable. For example, even though SNPs (features of type 'variation' in GenBank) are not actually part of the gene model, it may be desirable to group SNPs that overlap or are nearby gene models.</p>
<p>It should certainly be possible to extend this module to do this. However, I have yet to code this part!!! If anyone would find this useful let me know.</p>
<p>In the meantime, you could write your own grouping subroutine, and feed the results into <b>unflatten_groups()</b> [see the method documentation below]</p> <h3>Customising the resolution of the containment hierarchy</h3>
<p>Once the flat list of features has been partitioned into groups, the method <b>unflatten_group()</b> is called on each group to build a tree.</p>
<p>The algorithm for doing this is described above; ambiguities are resolved by using splice coordinates. As discussed, this can be ambiguous.</p>
<p>Some submissions may contain information in tags/attributes that hint as to the mapping that needs to be made between the features.</p>
<p>For example, with the Drosophila Melanogaster release 3 submission, we see that CDS features in alternately spliced mRNAs have a form like this:</p>

<pre>     CDS             join(145588..145686,145752..146156,146227..146493)
                     /locus_tag=&quot;CG32954&quot;
                     /note=&quot;CG32954 gene product from transcript CG32954-RA&quot;
                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^
                     /codon_start=1
                     /product=&quot;CG32954-PA&quot;
                     /protein_id=&quot;AAF53403.1&quot;
                     /db_xref=&quot;GI:7298167&quot;
                     /db_xref=&quot;FLYBASE:FBgn0052954&quot;
                     /translation=&quot;MSFTLTNKNVIFVAGLGGIGLDTSKELLKRDLKNLVILDRIENP...&quot;
</pre>
<p>Here the /note tag provides the clue we need to link CDS to mRNA (highlighted with ^^^^). We just need to find the mRNA with the tag</p>

<pre>  /product=&quot;CG32954-RA&quot;
</pre>
<p>I have no idea how consistent this practice is across submissions; it is consistent for the fruitfly genome submission.</p>
<p>We can customise the behaviour of <b>unflatten_group()</b> by providing our own resolver method. This obviously requires a bit of extra programming, but there is no way to get around this.</p>
<p>Here is an example of how to pass in your own resolver; this example basically checks the parent (container) /product tag to see if it matches the required string in the child (contained) /note tag.</p>

<pre>       $unflattener-&gt;unflatten_seq(-seq=&gt;$seq,
                                 -group_tag=&gt;'locus_tag',
                                 -resolver_method=&gt;sub {
                                     my $self = shift;
                                     my ($sf, @candidate_container_sfs) = @_;
                                     if ($sf-&gt;has_tag('note')) {
                                         my @notes = $sf-&gt;get_tag_values('note');
                                         my @trnames = map {/from transcript\s+(.*)/;
                                                            $1} @notes;
                                         @trnames = grep {$_} @trnames;
                                         my $trname;
                                         if (@trnames == 0) {
                                             $self-&gt;throw(&quot;UNRESOLVABLE&quot;);
                                         }
                                         elsif (@trnames == 1) {
                                             $trname = $trnames[0];
                                         }
                                         else {
                                             $self-&gt;throw(&quot;AMBIGUOUS: @trnames&quot;);
                                         }
                                         my @container_sfs =
                                           grep {
                                               my ($product) =
                                                 $_-&gt;has_tag('product') ?
                                                   $_-&gt;get_tag_values('product') :
                                                     ('');
                                               $product eq $trname;
                                           } @candidate_container_sfs;
                                         if (@container_sfs == 0) {
                                             $self-&gt;throw(&quot;UNRESOLVABLE&quot;);
                                         }
                                         elsif (@container_sfs == 1) {
                                             # we got it!
                                             return $container_sfs[0];
                                         }
                                         else {
                                             $self-&gt;throw(&quot;AMBIGUOUS&quot;);
                                         }
                                     }
                                 });
</pre>
<p>the resolver method is only called when there is more than one spliceform.</p> <h3>Parsing mRNA records</h3>
<p>Some of the entries in sequence databanks are for mRNA sequences as well as genomic DNA. We may want to build models from these too.</p>
<p>NOT YET DONE - IN PROGRESS!!!</p>
<p>Open question - what would these look like?</p>
<p>Ideally we would like a way of combining a mRNA record with the corresponding SeFeature entry from the appropriate genomic DNA record. This could be problemmatic in some cases - for example, the mRNA sequences may not match 100% (due to differences in strain, assembly problems, sequencing problems, etc). What then...?</p> <h2>SEE ALSO</h2>
<p>Feature table description</p>

<pre>  http://www.ebi.ac.uk/embl/Documentation/FT_definitions/feature_table.html
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : $unflattener = Bio::SeqFeature::Tools::Unflattener-&gt;new();
           $unflattener-&gt;unflatten_seq(-seq=&gt;$seq);
 Function: constructor
 Example : 
 Returns : a new Bio::SeqFeature::Tools::Unflattener
 Args    : see below
</pre>
<p>Arguments</p>

<pre>  -seq       : A L&lt;Bio::SeqI&gt; object (optional)
               the sequence to unflatten; this can also be passed in
               when we call unflatten_seq()
  -group_tag : a string representing the /tag used to partition flat features
               (see discussion above)
</pre> <h3>seq</h3>
<pre> Title   : seq
 Usage   : $unflattener-&gt;seq($newval)
 Function: 
 Example : 
 Returns : value of seq (a Bio::SeqI)
 Args    : on set, new value (a Bio::SeqI, optional)
</pre>
<p>The Bio::SeqI object should hold a flat list of Bio::SeqFeatureI objects; this is the list that will be unflattened.</p>
<p>The sequence object can also be set when we call <b>unflatten_seq()</b></p> <h3>group_tag</h3>
<pre> Title   : group_tag
 Usage   : $unflattener-&gt;group_tag($newval)
 Function: 
 Example : 
 Returns : value of group_tag (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
<p>This is the tag that will be used to collect elements from the flat feature list into groups; for instance, if we look at two typical GenBank features:</p>

<pre>     gene            20111..23268
                     /gene=&quot;noc&quot;
                     /locus_tag=&quot;CG4491&quot;
                     /note=&quot;last curated on Thu Dec 13 16:51:32 PST 2001&quot;
                     /map=&quot;35B2-35B2&quot;
                     /db_xref=&quot;FLYBASE:FBgn0005771&quot;
     mRNA            join(20111..20584,20887..23268)
                     /gene=&quot;noc&quot;
                     /locus_tag=&quot;CG4491&quot;
                     /product=&quot;CG4491-RA&quot;
                     /db_xref=&quot;FLYBASE:FBgn0005771&quot;
</pre>
<p>We can see that these comprise the same gene model because they share the same /gene attribute; we want to collect these together in groups.</p>
<p>Setting group_tag is optional. The default is to use 'gene'. In the example above, we could also use /locus_tag</p> <h3>partonomy</h3>
<pre> Title   : partonomy
 Usage   : $unflattener-&gt;partonomy({mRNA=&gt;'gene', CDS=&gt;'mRNA')
 Function: 
 Example : 
 Returns : value of partonomy (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
<p>A hash representing the containment structure that the seq_feature nesting should conform to; each key represents the contained (child) type; each value represents the container (parent) type.</p> <h3>structure_type</h3>
<pre> Title   : structure_type
 Usage   : $unflattener-&gt;structure_type($newval)
 Function: 
 Example : 
 Returns : value of structure_type (a scalar)
 Args    : on set, new value (an int or undef, optional)
</pre>
<p>GenBank entries conform to different flavours, or <b>structure</b> <b>types</b>. Some have mRNAs, some do not.</p>
<p>Right now there are only two base structure types defined. If you set the structure type, then appropriate unflattening action will be taken. The presence or absence of explicit exons does not affect the structure type.</p>
<p>If you invoke <b>-use_magic</b> then this will be set automatically, based on the content of the record.</p>
<dl> 
<dt>Type 0 (DEFAULT)</dt> 
<dd>typically contains  <pre>  source
  gene
  mRNA
  CDS
    </pre> <p>with this structure type, we want the seq_features to be nested like this</p>  <pre>  gene
    mRNA
    CDS
      exon
    </pre> <p>exons and introns are implicit from the mRNA 'join' location</p> <p>to get exons from the mRNAs, you will need this call (see below)</p>  <pre>  $unflattener-&gt;feature_from_splitloc(-seq=&gt;$seq);
    </pre> </dd> 
<dt>Type 1</dt> 
<dd>typically contains  <pre>  source
  gene
  CDS
  exon [optional]
  intron [optional]
    </pre> <p>there are no mRNA features</p> <p>with this structure type, we want the seq_features to be nested like this</p>  <pre>  gene
    CDS
      exon
      intron
    </pre> <p>exon and intron may or may not be present; they may be implicit from the CDS 'join' location</p> </dd>
</dl> <h3>get_problems</h3>
<pre> Title   : get_problems
 Usage   : @probs = get_problems()
 Function: Get the list of problem(s) for this object.
 Example :
 Returns : An array of [severity, description] pairs
 Args    :
</pre>
<p>In the course of unflattening a record, problems may occur. Some of these problems are non-fatal, and can be ignored.</p>
<p>Problems are represented as arrayrefs containing a pair [severity, description]</p>
<p>severity is a number, the higher, the more severe the problem</p>
<p>the description is a text string</p> <h3>clear_problems</h3>
<pre> Title   : clear_problems
 Usage   :
 Function: resets the problem list to empty
 Example :
 Returns : 
 Args    :
</pre> <h3>report_problems</h3>
<pre> Title   : report_problems
 Usage   : $unflattener-&gt;report_problems(\*STDERR);
 Function:
 Example :
 Returns : 
 Args    : FileHandle (defaults to STDERR)
</pre> <h3>ignore_problems</h3>
<pre> Title   : ignore_problems
 Usage   : $obj-&gt;ignore_problems();
 Function:
 Example :
 Returns : 
 Args    :
</pre>
<p>Unflattener is very particular about problems it finds along the way. If you have set the error_threshold such that less severe problems do not cause exceptions, Unflattener still expects you to <b>report_problems()</b> at the end, so that the user of the module is aware of any inconsistencies or problems with the data. In fact, a warning will be produced if there are unreported problems. To silence, this warning, call the <b>ignore_problems()</b> method before the Unflattener object is destroyed.</p> <h3>error_threshold</h3>
<pre> Title   : error_threshold
 Usage   : $obj-&gt;error_threshold($severity)
 Function: 
 Example : 
 Returns : value of error_threshold (a scalar)
 Args    : on set, new value (an integer)
</pre>
<p>Sets the threshold above which errors cause this module to throw an exception. The default is 0; all problems with a severity &gt; 0 will cause an exception.</p>
<p>If you raise the threshold to 1, then the unflattening process will be more lax; problems of severity==1 are generally non-fatal, but may indicate that the results should be inspected, for example, to make sure there is no data loss.</p> <h3>unflatten_seq</h3>
<pre> Title   : unflatten_seq
 Usage   : @sfs = $unflattener-&gt;unflatten_seq($seq);
 Function: turns a flat list of features into a list of holder features
 Example :
 Returns : list of Bio::SeqFeatureI objects
 Args    : see below
</pre>
<p>partitions a list of features then arranges them in a nested tree; see above for full explanation.</p>
<p>note - the Bio::SeqI object passed in will be modified</p>
<p>Arguments</p>

<pre>  -seq   :          a Bio::SeqI object; must contain Bio::SeqFeatureI objects
                    (this is optional if seq has already been set)
  -use_magic:       if TRUE (ie non-zero) then magic will be invoked;
                    see discussion above.
  -resolver_method: a CODE reference
                    see the documentation above for an example of
                    a subroutine that can be used to resolve hierarchies
                    within groups.
                    this is optional - if nothing is supplied, a default
                    subroutine will be used (see below)
  -group_tag:       a string
                    [ see the group_tag() method ]
                    this overrides the default group_tag which is 'gene'
</pre> <h3>unflatten_groups</h3>
<pre> Title   : unflatten_groups
 Usage   :
 Function: iterates over groups, calling unflatten_group() [see below]
 Example :
 Returns : list of Bio::SeqFeatureI objects that are holders
 Args    : see below
</pre>
<p>Arguments</p>

<pre>  -groups:          list of list references; inner list is of Bio::SeqFeatureI objects
                    e.g.  ( [$sf1], [$sf2, $sf3, $sf4], [$sf5, ...], ...)
  -resolver_method: a CODE reference
                    see the documentation above for an example of
                    a subroutine that can be used to resolve hierarchies
                    within groups.
                    this is optional - a default subroutine will be used
</pre>
<p>NOTE: You should not need to call this method, unless you want fine grained control over how the unflattening process.</p> <h3>unflatten_group</h3>
<pre> Title   : unflatten_group
 Usage   :
 Function: nests a group of features into a feature containment hierarchy
 Example :
 Returns : Bio::SeqFeatureI objects that holds other features
 Args    : see below
</pre>
<p>Arguments</p>

<pre>  -group:           reference to list of Bio::SeqFeatureI objects
  -resolver_method: a CODE reference
                    see the documentation above for an example of
                    a subroutine that can be used to resolve hierarchies
                    within groups
                    this is optional - a default subroutine will be used
</pre>
<p>NOTE: You should not need to call this method, unless you want fine grained control over how the unflattening process.</p> <h3>feature_from_splitloc</h3>
<pre> Title   : feature_from_splitloc
 Usage   : $unflattener-&gt;feature_from_splitloc(-features=&gt;$sfs);
 Function:
 Example :
 Returns : 
 Args    : see below
</pre>
<p>At this time all this method does is generate exons for mRNA or other RNA features</p>
<p>Arguments:</p>

<pre>  -feature:    a Bio::SeqFeatureI object (that conforms to Bio::FeatureHolderI)
  -seq:        a Bio::SeqI object that contains Bio::SeqFeatureI objects
  -features:   an arrayref of Bio::SeqFeatureI object
</pre> <h3>infer_mRNA_from_CDS</h3>
<pre> Title   : infer_mRNA_from_CDS
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre>
<p>given a &quot;type 1&quot; containment hierarchy</p>

<pre>  gene
    CDS
      exon
</pre>
<p>this will infer the uniform &quot;type 0&quot; containment hierarchy</p>

<pre>  gene
    mRNA
      CDS
      exon
</pre>
<p>all the children of the CDS will be moved to the mRNA</p>
<p>a &quot;type 2&quot; containment hierarchy is mixed type &quot;0&quot; and &quot;1&quot; (for example, see ftp.ncbi.nih.gov/genomes/Schizosaccharomyces_pombe/)</p> <h3>remove_types</h3>
<pre> Title   : remove_types
 Usage   : $unf-&gt;remove_types(-seq=&gt;$seq, -types=&gt;[&quot;mRNA&quot;]);
 Function:
 Example :
 Returns : 
 Args    :
</pre>
<p>removes features of a set type</p>
<p>useful for pre-filtering a genbank record; eg to get rid of STSs</p>
<p>also, there is no way to unflatten ftp.ncbi.nih.gov/genomes/Schizosaccharomyces_pombe/ UNLESS the bogus mRNAs in these records are removed (or changed to a different type) - they just confuse things too much</p>
