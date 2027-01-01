---
title: "Bio::SeqFeature::Gene::GeneStructure(3)"
name: "bio-seqfeature-gene-genestructure"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-genestructure/"
description: "Bio::SeqFeature::Gene::GeneStructure – A feature representing an arbitrarily complex structure of a gene"
---

<p>Bio::SeqFeature::Gene::GeneStructure – A feature representing an arbitrarily complex structure of a gene</p> <h2>SYNOPSIS</h2>
<pre><code>  # See documentation of methods.</code></pre><h2>DESCRIPTION</h2>
<p>A feature representing a gene structure. As of now, a gene structure really is only a collection of transcripts. See Bio::SeqFeature::Gene::TranscriptI (interface) and Bio::SeqFeature::Gene::Transcript (implementation) for the features of such objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track <br/> the bugs and their resolution. Bug reports can be submitted via the <br/> web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp-at-gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>transcripts</h3>
<pre> Title   : transcripts
 Usage   : @transcripts = $gene-&gt;transcripts();
 Function: Get the transcripts of this gene structure. Many gene structures
           will have only one transcript.
 Returns : An array of Bio::SeqFeature::Gene::TranscriptI implementing objects.
 Args    :
</pre> <h3>add_transcript</h3>
<pre> Title   : add_transcript()
 Usage   : $gene-&gt;add_transcript($transcript);
 Function: Add a transcript to this gene structure.
 Returns : 
 Args    : A Bio::SeqFeature::Gene::TranscriptI implementing object.
</pre> <h3>flush_transcripts</h3>
<pre> Title   : flush_transcripts()
 Usage   : $gene-&gt;flush_transcripts();
 Function: Remove all transcripts from this gene structure.
 Returns : 
 Args    :
</pre> <h3>add_transcript_as_features</h3>
<pre> Title   : add_transcript_as_features
 Usage   : $gene-&gt;add_transcript_as_features(@featurelist);
 Function: take a list of Bio::SeqFeatureI objects and turn them into a
           Bio::SeqFeature::Gene::Transcript object.  Add that transcript to the gene.
 Returns : nothing
 Args    : a list of Bio::SeqFeatureI compliant objects
</pre> <h3>promoters</h3>
<pre> Title   : promoters
 Usage   : @prom_sites = $gene-&gt;promoters();
 Function: Get the promoter features of this gene structure.
           This method basically merges the promoters returned by transcripts.
           Note that OO-modeling of regulatory elements is not stable yet.
           This means that this method might change or even disappear in a
           future release. Be aware of this if you use it.
 Returns : An array of Bio::SeqFeatureI implementing objects.
 Args    :
</pre> <h3>exons</h3>
<pre> Title   : exons()
 Usage   : @exons = $gene-&gt;exons();
           @inital_exons = $gene-&gt;exons('Initial');
 Function: Get all exon features or all exons of a specified type of this gene
           structure.
           Exon type is treated as a case-insensitive regular expression and 
           optional. For consistency, use only the following types: 
           initial, internal, terminal, utr, utr5prime, and utr3prime. 
           A special and virtual type is 'coding', which refers to all types
           except utr.
           This method basically merges the exons returned by transcripts.
 Returns : An array of Bio::SeqFeature::Gene::ExonI implementing objects.
 Args    : An optional string specifying the type of exon.
</pre> <h3>introns</h3>
<pre> Title   : introns()
 Usage   : @introns = $gene-&gt;introns();
 Function: Get all introns of this gene structure.
           Note that this class currently generates these features on-the-fly,
           that is, it simply treats all regions between exons as introns.
           It assumes that the exons in the transcripts do not overlap.
           This method basically merges the introns returned by transcripts.
 Returns : An array of Bio::SeqFeatureI implementing objects.
 Args    :
</pre> <h3>poly_A_sites</h3>
<pre> Title   : poly_A_sites()
 Usage   : @polyAsites = $gene-&gt;poly_A_sites();
 Function: Get the poly-adenylation sites of this gene structure.
           This method basically merges the poly-adenylation sites returned by
           transcripts.
 Returns : An array of Bio::SeqFeatureI implementing objects.
 Args    :
</pre> <h3>utrs</h3>
<pre> Title   : utrs()
 Usage   : @utr_sites = $gene-&gt;utrs('3prime');
           @utr_sites = $gene-&gt;utrs('5prime');
           @utr_sites = $gene-&gt;utrs();
 Function: Get the features representing untranslated regions (UTR) of this
           gene structure.
           You may provide an argument specifying the type of UTR. Currently
           the following types are recognized: 5prime 3prime for UTR on the
           5' and 3' end of the CDS, respectively.
           This method basically merges the UTRs returned by transcripts.
 Returns : An array of Bio::SeqFeature::Gene::ExonI implementing objects
           representing the UTR regions or sites.
 Args    : Optionally, either 3prime, or 5prime for the the type of UTR
           feature.
</pre> <h3>sub_SeqFeature</h3>
<pre> Title   : sub_SeqFeature
 Usage   : @feats = $gene-&gt;sub_SeqFeature();
 Function: Returns an array of all subfeatures.
           This method is defined in Bio::SeqFeatureI. We override this here
           to include the transcripts.
 Returns : An array Bio::SeqFeatureI implementing objects.
 Args    : none
</pre> <h3>flush_sub_SeqFeature</h3>
<pre> Title   : flush_sub_SeqFeature
 Usage   : $gene-&gt;flush_sub_SeqFeature();
           $gene-&gt;flush_sub_SeqFeature(1);
 Function: Removes all subfeatures.
           This method is overridden from Bio::SeqFeature::Generic to flush
           all additional subfeatures, i.e., transcripts, which is
           almost certainly not what you want. To remove only features added
           through $gene-&gt;add_sub_SeqFeature($feature) pass any
           argument evaluating to TRUE.
 Example :
 Returns : none
 Args    : Optionally, an argument evaluating to TRUE will suppress flushing
           of all gene structure-specific subfeatures (transcripts).
</pre>
