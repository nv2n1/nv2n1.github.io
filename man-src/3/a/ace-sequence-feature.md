---
title: "Ace::Sequence::Feature(3)"
name: "ace-sequence-feature"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence-feature/"
description: "Ace::Sequence::Feature – Examine Sequence Feature Tables"
---

<p>Ace::Sequence::Feature – Examine Sequence Feature Tables</p> <h2>SYNOPSIS</h2>
<pre><code>    # open database connection and get an Ace::Object sequence
    use Ace::Sequence;
    # get a megabase from the middle of chromosome I
    $seq = Ace::Sequence-&gt;new(-name   =&gt; 'CHROMOSOME_I,
                              -db     =&gt; $db,
                              -offset =&gt; 3_000_000,
                              -length =&gt; 1_000_000);
    # get all the homologies (a list of Ace::Sequence::Feature objs)
    @homol = $seq-&gt;features('Similarity');
    # Get information about the first one
    $feature = $homol[0];
    $type    = $feature-&gt;type;
    $subtype = $feature-&gt;subtype;
    $start   = $feature-&gt;start;
    $end     = $feature-&gt;end;
    $score   = $feature-&gt;score;
    # Follow the target
    $target  = $feature-&gt;info;
    # print the target's start and end positions
    print $target-&gt;start,'-',$target-&gt;end, "\n";</code></pre><h2>DESCRIPTION</h2>
<p><i>Ace::Sequence::Feature</i> is a subclass of Ace::Sequence::Feature specialized for returning information about particular features in a GFF format feature table.</p> <h2>OBJECT CREATION</h2>
<p>You will not ordinarily create an <i>Ace::Sequence::Feature</i> object directly. Instead, objects will be created in response to a <b>feature()</b> call to an <i>Ace::Sequence</i> object. If you wish to create an <i>Ace::Sequence::Feature</i> object directly, please consult the source code for the <b><i>new()</i></b><i></i> method.</p> <h2>OBJECT METHODS</h2>
<p>Most methods are inherited from <i>Ace::Sequence</i>. The following methods are also supported:</p>
<dl> 
<dt><b>seqname()</b></dt> 
<dd> <pre>  $object = $feature-&gt;seqname;
    </pre> <p>Return the ACeDB Sequence object that this feature is attached to. The return value is an <i>Ace::Object</i> of the Sequence class. This corresponds to the first field of the GFF format and does not necessarily correspond to the <i>Ace::Sequence</i> object from which the feature was obtained (use <b>source_seq()</b> for that).</p> </dd> 
<dt><b>source()</b></dt> 
 
<dt><b>method()</b></dt> 
 
<dt><b>subtype()</b></dt> 
<dd> <pre>  $source = $feature-&gt;source;
    </pre> <p>These three methods are all synonyms for the same thing. They return the second field of the GFF format, called &quot;source&quot; in the documentation. This is usually the method or algorithm used to predict the feature, such as &quot;GeneFinder&quot; or &quot;tRNA&quot; scan. To avoid ambiguity and enhance readability, the <b>method()</b> and <b>subtype()</b> synonyms are also recognized.</p> </dd> 
<dt><b>feature()</b></dt> 
 
<dt><b>type()</b></dt> 
<dd> <pre>  $type = $feature-&gt;type;
    </pre> <p>These two methods are also synonyms. They return the type of the feature, such as &quot;exon&quot;, &quot;similarity&quot; or &quot;Predicted_gene&quot;. In the GFF documentation this is called the &quot;feature&quot; field. For readability, you can also use <b>type()</b> to fetch the field.</p> </dd> 
<dt><b>abs_start()</b></dt> 
<dd> <pre>  $start = $feature-&gt;abs_start;
    </pre> <p>This method returns the absolute start of the feature within the sequence segment indicated by <b>seqname()</b>. As in the <i>Ace::Sequence</i> method, use <b>start()</b> to obtain the start of the feature relative to its source.</p> </dd> 
<dt><b>abs_start()</b></dt> 
<dd> <pre>  $start = $feature-&gt;abs_start;
    </pre> <p>This method returns the start of the feature relative to the sequence segment indicated by <b>seqname()</b>. As in the <i>Ace::Sequence</i> method, you will more usually use the inherited <b>start()</b> method to obtain the start of the feature relative to its source sequence (the <i>Ace::Sequence</i> from which it was originally derived).</p> </dd> 
<dt><b>abs_end()</b></dt> 
<dd> <pre>  $start = $feature-&gt;abs_end;
    </pre> <p>This method returns the end of the feature relative to the sequence segment indicated by <b>seqname()</b>. As in the <i>Ace::Sequence</i> method, you will more usually use the inherited <b>end()</b> method to obtain the end of the feature relative to the <i>Ace::Sequence</i> from which it was derived.</p> </dd> 
<dt><b>score()</b></dt> 
<dd> <pre>  $score = $feature-&gt;score;
    </pre> <p>For features that are associated with a numeric score, such as similarities, this returns that value. For other features, this method returns undef.</p> </dd> 
<dt><b>strand()</b></dt> 
<dd> <pre>  $strand = $feature-&gt;strand;
    </pre> <p>Returns the strandedness of this feature, either &quot;+1&quot; or &quot;-1&quot;. For features that are not stranded, returns 0.</p> </dd> 
<dt><b>reversed()</b></dt> 
<dd> <pre>  $reversed = $feature-&gt;reversed;
    </pre> <p>Returns true if the feature is reversed relative to its source sequence.</p> </dd> 
<dt><b>frame()</b></dt> 
<dd> <pre>  $frame = $feature-&gt;frame;
    </pre> <p>For features that have a frame, such as a predicted coding sequence, returns the frame, either 0, 1 or 2. For other features, returns undef.</p> </dd> 
<dt><b>group()</b></dt> 
 
<dt><b>info()</b></dt> 
 
<dt><b>target()</b></dt> 
<dd> <pre>  $info = $feature-&gt;info;
    </pre> <p>These methods (synonyms for one another) return an Ace::Object containing other information about the feature derived from the 8th field of the GFF format, the so-called &quot;group&quot; field. The type of the Ace::Object is dependent on the nature of the feature. The possibilities are shown in the table below:</p>  <pre>  Feature Type           Value of Group Field
  ------------            --------------------
  
  note                   A Text object containing the note.
  
  similarity             An Ace::Sequence::Homology object containing
                         the target and its start/stop positions.
  intron                 An Ace::Object containing the gene from 
  exon                   which the feature is derived.
  misc_feature
  other                  A Text object containing the group data.
    </pre> </dd> 
<dt><b>asString()</b></dt> 
<dd> <pre>  $label = $feature-&gt;asString;
    </pre> <p>Returns a human-readable identifier describing the nature of the feature. The format is:</p>  <pre> $type:$name/$start-$end
    </pre> <p>for example:</p>  <pre> exon:ZK154.3/1-67
    </pre> <p>This method is also called automatically when the object is treated in a string context.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence,Ace::Sequence::Homol, Ace::Sequence::FeatureList, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
