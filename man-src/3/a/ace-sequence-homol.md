---
title: "Ace::Sequence::Homol(3)"
name: "ace-sequence-homol"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence-homol/"
description: "Ace::Sequence::Homol – Temporary Sequence Homology Class"
---

<p>Ace::Sequence::Homol – Temporary Sequence Homology Class</p> <h2>SYNOPSIS</h2>
<pre><code>    # Get all similarity features from an Ace::Sequence
    @homol = $seq-&gt;features('Similarity');
    # sort by score
    @sorted = sort { $a-&gt;score &lt;=&gt; $b-&gt;score } @homol;
    # the last one has the highest score
    $best = $sorted[$#sorted];
    # fetch its associated Ace::Sequence::Homol
    $homol = $best-&gt;target;
    # print out the sequence name, DNA, start and end
    print $homol-&gt;name,' ',$homol-&gt;start,'-',$homol-&gt;end,"\n";
    print $homol-&gt;asDNA;</code></pre><h2>DESCRIPTION</h2>
<p><i>Ace::Sequence::Homol</i> is a subclass of Ace::Object (<b>not</b> Ace::Sequence) which is specialized for returning information about a DNA or protein homology. This is a temporary placeholder for a more sophisticated homology class which will include support for alignments.</p> <h2>OBJECT CREATION</h2>
<p>You will not ordinarily create an <i>Ace::Sequence::Homol</i> object directly. Instead, objects will be created in response to an <b>info()</b> or <b>group()</b> method call on a similarity feature in an <i>Ace::Sequence::Feature</i> object. If you wish to create an <i>Ace::Sequence::Homol</i> object directly, please consult the source code for the <b><i>new()</i></b><i></i> method.</p> <h2>OBJECT METHODS</h2>
<p>Most methods are inherited from <i>Ace::Object</i>. The following methods are also supported:</p>
<dl> 
<dt><b>start()</b></dt> 
<dd> <pre>  $start = $homol-&gt;start;
    </pre> <p>Returns the start of the area that is similar to the <i>Ace::Sequence::Feature</i> from which his homology was derived. Coordinates are relative to the target homology.</p> </dd> 
<dt><b>end()</b></dt> 
<dd> <pre>  $end = $homol-&gt;end;
    </pre> <p>Returns the end of the area that is similar to the <i>Ace::Sequence::Feature</i> from which his homology was derived. Coordinates are relative to the target homology.</p> </dd> 
<dt><b>asString()</b></dt> 
<dd> <pre>  $label = $homol-&gt;asString;
    </pre> <p>Returns a human-readable identifier describing the nature of the feature. The format is:</p>  <pre> $name/$start-$end
    </pre> <p>for example:</p>  <pre> HUMGEN13/1-67
    </pre> <p>This method is also called automatically when the object is treated in a string context.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence,Ace::Sequence::FeatureList, Ace::Sequence::Feature, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@w3.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
