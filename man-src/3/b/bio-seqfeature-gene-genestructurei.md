---
title: "Bio::SeqFeature::Gene::GeneStructureI(3)"
name: "bio-seqfeature-gene-genestructurei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-genestructurei/"
description: "Bio::SeqFeature::Gene::GeneStructureI – A feature representing an arbitrarily complex structure of a gene"
---

<p>Bio::SeqFeature::Gene::GeneStructureI – A feature representing an arbitrarily <br/> complex structure of a gene</p> <h2>SYNOPSIS</h2>
<pre><code>  #documentation needed</code></pre><h2>DESCRIPTION</h2>
<p>A feature representing a gene structure.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp@gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>transcripts</h3>
<pre> Title   : transcripts()
 Usage   : @transcripts = $gene-&gt;transcripts();
 Function: Get the transcript features/sites of this gene structure.
           See Bio::SeqFeature::Gene::TranscriptI for properties of the
           returned objects.
 Returns : An array of Bio::SeqFeature::Gene::TranscriptI implementing objects
           representing the promoter regions or sites.
 Args    :
</pre> <h3>promoters</h3>
<pre> Title   : promoters()
 Usage   : @prom_sites = $gene-&gt;promoters();
 Function: Get the promoter features/sites of this gene structure.
           Note that OO-modeling of regulatory elements is not stable yet.
           This means that this method might change or even disappear in a
           future release. Be aware of this if you use it.
 Returns : An array of Bio::SeqFeatureI implementing objects representing the
           promoter regions or sites.
 Args    :
</pre> <h3>exons</h3>
<pre> Title   : exons()
 Usage   : @exons = $gene-&gt;exons();
           @inital = $gene-&gt;exons('Initial');
 Function: Get all exon features or all exons of specified type of this gene
           structure.
           Refer to the documentation of the class that produced this gene
           structure object for information about the possible types.
           See Bio::SeqFeature::Gene::ExonI for properties of the
           returned objects.
 Returns : An array of Bio::SeqFeature::Gene::ExonI implementing objects
           representing the exon regions.
 Args    : An optional string specifying the type of the exon.
</pre> <h3>introns</h3>
<pre> Title   : introns()
 Usage   : @introns = $gene-&gt;introns();
 Function: Get all introns of this gene structure.
 Returns : An array of Bio::SeqFeatureI implementing objects representing the
           introns.
 Args    :
</pre> <h3>poly_A_sites</h3>
<pre> Title   : poly_A_sites()
 Usage   : @polyAsites = $gene-&gt;poly_A_sites();
 Function: Get the poly-adenylation features/sites of this gene structure.
 Returns : An array of Bio::SeqFeatureI implementing objects representing the
           poly-adenylation regions or sites.
 Args    :
</pre> <h3>utrs</h3>
<pre> Title   : utrs()
 Usage   : @utr_sites = $gene-&gt;utrs();
 Function: Get the UTR features/sites of this gene structure.
           See Bio::SeqFeature::Gene::ExonI for properties of the
           returned objects.
 Returns : An array of Bio::SeqFeature::Gene::ExonI implementing objects
           representing the UTR regions or sites.
 Args    :
</pre>
