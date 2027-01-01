---
title: "Bio::SeqFeature::Gene::TranscriptI(3)"
name: "bio-seqfeature-gene-transcripti"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-transcripti/"
description: "Bio::SeqFeature::Gene::TranscriptI – Interface for a feature representing a transcript of exons, promoter(s), UTR, and a poly-adenylation site."
---

<p>Bio::SeqFeature::Gene::TranscriptI – Interface for a feature representing a <br/> transcript of exons, promoter(s), UTR, and a poly-adenylation site.</p> <h2>SYNOPSIS</h2>
<pre><code>  #documentation needed</code></pre><h2>DESCRIPTION</h2>
<p>A feature representing a transcript.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>promoters</h3>
<pre> Title   : promoters()
 Usage   : @proms = $transcript-&gt;promoters();
 Function: Get the promoter features of this transcript.
           Note that OO-modeling of regulatory elements is not stable yet.
           This means that this method might change or even disappear in a
           future release. Be aware of this if you use it.
 Returns : An array of Bio::SeqFeatureI implementing objects representing the
           promoter regions or sites.
 Args    :
</pre> <h3>exons</h3>
<pre> Title   : exons()
 Usage   : @exons = $transcript-&gt;exons();
           @inital = $transcript-&gt;exons('Initial');
 Function: Get the individual exons this transcript comprises of, or all exons
           of a specified type.
           Refer to the documentation of the class that produced this 
           transcript object for information about the possible types.
           See Bio::SeqFeature::Gene::ExonI for properties of the
           returned objects.
 Returns : An array of Bio::SeqFeature::Gene::ExonI implementing objects
 Args    : An optional string specifying the type of the exon.
</pre> <h3>introns</h3>
<pre> Title   : introns()
 Usage   : @introns = $transcript-&gt;introns();
 Function: Get all introns this transcript comprises of.
 Returns : An array of Bio::SeqFeatureI implementing objects representing the
           introns.
 Args    :
</pre> <h3>poly_A_site</h3>
<pre> Title   : poly_A_site()
 Usage   : $polyAsite = $transcript-&gt;poly_A_site();
 Function: Get the poly-adenylation site of this transcript.
 Returns : A Bio::SeqFeatureI implementing object.
 Args    :
</pre> <h3>utrs</h3>
<pre> Title   : utrs()
 Usage   : @utr_sites = $transcript-&gt;utrs();
 Function: Get the UTR regions this transcript comprises of.
           See Bio::SeqFeature::Gene::ExonI for properties of the
           returned objects.
 Returns : An array of Bio::SeqFeature::Gene::ExonI implementing objects
 Args    :
</pre> <h3>mrna</h3>
<pre> Title   : mrna()
 Usage   : $mrna = $transcript-&gt;mrna();
 Function: Get the mRNA of the transcript as a sequence object.
 Returns : A Bio::PrimarySeqI implementing object.
 Args    :
</pre> <h3>cds</h3>
<pre> Title   : cds()
 Usage   : $cds = $transcript-&gt;cds();
 Function: Get the CDS (coding sequence) of the transcript as a sequence
           object.
 Returns : A Bio::PrimarySeqI implementing object.
 Args    :
</pre> <h3>protein</h3>
<pre> Title   : protein()
 Usage   : $protein = $transcript-&gt;protein();
 Function: Get the protein encoded by the transcript as a sequence object.
 Returns : A Bio::PrimarySeqI implementing object.
 Args    :
</pre> <h3>parent</h3>
<pre> Title   : parent
 Usage   : $obj-&gt;parent($newval)
 Function: get the parent gene of the transcript
 Returns : value of parent - a Bio::SeqFeature::Gene::GeneStructureI-compliant object
 Args    : a Bio::SeqFeature::Gene::GeneStructureI-compliant object (optional)
</pre>
