---
title: "Ace::Sequence::GappedAlignment(3)"
name: "ace-sequence-gappedalignment"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence-gappedalignment/"
description: "Ace::Sequence::GappedAlignment – Gapped alignment object"
---

<p>Ace::Sequence::GappedAlignment – Gapped alignment object</p> <h2>SYNOPSIS</h2>
<pre><code>    # open database connection and get an Ace::Sequence object
    use Ace::Sequence;
    # get a megabase from the middle of chromosome I
    $seq = Ace::Sequence-&gt;new(-name   =&gt; 'CHROMOSOME_I,
                              -db     =&gt; $db,
                              -offset =&gt; 3_000_000,
                              -length =&gt; 1_000_000);
    # get all the gapped alignments
    @alignments = $seq-&gt;alignments('EST_GENOME');
    # get the aligned segments from the first one
    @segs = $alignments[0]-&gt;segments;
    # get the position of the first aligned segment on the
    # source sequence:
    ($s_start,$s_end) = ($segs[0]-&gt;start,$segs[0]-&gt;end);
    # get the target position for the first aligned segment
    ($t_start,$t_end) = ($segs[0]-&gt;target-&gt;start,$segs[0]-&gt;target-&gt;end);</code></pre><h2>DESCRIPTION</h2>
<p>Ace::Sequence::GappedAlignment is a subclass of Ace::Sequence::Feature. It inherits all the methods of Ace::Sequence::Feature, but adds the ability to retrieve the positions of the aligned segments. Each segment is an Ace::Sequence::Feature, from which you can retrieve the source and target coordinates.</p> <h2>OBJECT CREATION</h2>
<p>You will not ordinarily create an <i>Ace::Sequence::GappedAlignment</i> object directly. Instead, objects will be created in response to a <b>alignments()</b> call to an <i>Ace::Sequence</i> object.</p> <h2>OBJECT METHODS</h2>
<p>Most methods are inherited from <i>Ace::Sequence::Feature</i>. The following methods are also supported:</p>
<dl> 
<dt><b>segments()</b></dt> 
<dd> <pre>  @segments = $gene-&gt;segments;
    </pre> <p>Return a list of Ace::Sequence::Feature objects corresponding to similar segments.</p> </dd> 
<dt><b>relative()</b></dt> 
<dd> <pre>  $relative = $gene-&gt;relative;
  $gene-&gt;relative(1);
    </pre> <p>This turns on and off relative coordinates. By default, the exons and intron features will be returned in the coordinate system used by the gene. If <b>relative()</b> is set to a true value, then coordinates will be expressed as relative to the start of the gene. The first exon will (usually) be 1.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence,Ace::Sequence::Homol, Ace::Sequence::Feature, Ace::Sequence::FeatureList, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
