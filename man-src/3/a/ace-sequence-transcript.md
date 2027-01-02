---
title: "Ace::Sequence::Transcript(3)"
name: "ace-sequence-transcript"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence-transcript/"
description: "Ace::Sequence::Transcript – Simple \"Gene\" Object"
---

<p>Ace::Sequence::Transcript – Simple &quot;Gene&quot; Object</p> <h2>SYNOPSIS</h2>
<pre><code>    # open database connection and get an Ace::Object sequence
    use Ace::Sequence;
    # get a megabase from the middle of chromosome I
    $seq = Ace::Sequence-&gt;new(-name   =&gt; 'CHROMOSOME_I,
                              -db     =&gt; $db,
                              -offset =&gt; 3_000_000,
                              -length =&gt; 1_000_000);
    # get all the transcripts
    @genes = $seq-&gt;transcripts;
    # get the exons from the first one
    @exons = $genes[0]-&gt;exons;
    # get the introns
    @introns = $genes[0]-&gt;introns
    # get the CDSs (NOT IMPLEMENTED YET!)
    @cds = $genes[0]-&gt;cds;</code></pre><h2>DESCRIPTION</h2>
<p>Ace::Sequence::Gene is a subclass of Ace::Sequence::Feature. It inherits all the methods of Ace::Sequence::Feature, but adds the ability to retrieve the annotated introns and exons of the gene.</p> <h2>OBJECT CREATION</h2>
<p>You will not ordinarily create an <i>Ace::Sequence::Gene</i> object directly. Instead, objects will be created in response to a <b>transcripts()</b> call to an <i>Ace::Sequence</i> object.</p> <h2>OBJECT METHODS</h2>
<p>Most methods are inherited from <i>Ace::Sequence::Feature</i>. The following methods are also supported:</p>
<dl> 
<dt><b>exons()</b></dt> 
<dd> <pre>  @exons = $gene-&gt;exons;
    </pre> <p>Return a list of Ace::Sequence::Feature objects corresponding to annotated exons.</p> </dd> 
<dt><b>introns()</b></dt> 
<dd> <pre>  @introns = $gene-&gt;introns;
    </pre> <p>Return a list of Ace::Sequence::Feature objects corresponding to annotated introns.</p> </dd> 
<dt><b>cds()</b></dt> 
<dd> <pre>  @cds = $gene-&gt;cds;
    </pre> <p>Return a list of Ace::Sequence::Feature objects corresponding to coding sequence. THIS IS NOT YET IMPLEMENTED.</p> </dd> 
<dt><b>relative()</b></dt> 
<dd> <pre>  $relative = $gene-&gt;relative;
  $gene-&gt;relative(1);
    </pre> <p>This turns on and off relative coordinates. By default, the exons and intron features will be returned in the coordinate system used by the gene. If <b>relative()</b> is set to a true value, then coordinates will be expressed as relative to the start of the gene. The first exon will (usually) be 1.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence,Ace::Sequence::Homol, Ace::Sequence::Feature, Ace::Sequence::FeatureList, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
