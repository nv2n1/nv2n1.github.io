---
title: "Ace::Sequence::FeatureList(3)"
name: "ace-sequence-featurelist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-sequence-featurelist/"
description: "Ace::Sequence::FeatureList – Lightweight Access to Features"
---

<p>Ace::Sequence::FeatureList – Lightweight Access to Features</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a megabase from the middle of chromosome I
    $seq = Ace::Sequence-&gt;new(-name   =&gt; 'CHROMOSOME_I,
                              -db     =&gt; $db,
                              -offset =&gt; 3_000_000,
                              -length =&gt; 1_000_000);
    # find out what's there
    $list = $seq-&gt;feature_list;
    # Scalar context: count all the features
    $feature_count = $list-&gt;types;
    # Array context: list all the feature types
    @feature_types = $list-&gt;types;
    # Scalar context, 1 argument.  Count this type
    $gene_cnt = $list-&gt;types('Predicted_gene');
    print "There are $gene_cnt genes here.\n";
    # Array context, 1 argument.  Get list of subtypes
    @subtypes = $list-&gt;types('Predicted_gene');
    # Two arguments. Count type &amp; subtype
    $genefinder_cnt = $list-&gt;types('Predicted_gene','genefinder');</code></pre><h2>DESCRIPTION</h2>
<p><i>Ace::Sequence::FeatureList</i> is a small class that provides statistical information about sequence features. From it you can obtain summary counts of the features and their types within a selected region.</p> <h2>OBJECT CREATION</h2>
<p>You will not ordinarily create an <i>Ace::Sequence::FeatureList</i> object directly. Instead, objects will be created by calling a <i>Ace::Sequence</i> object's <b>feature_list()</b> method. If you wish to create an <i>Ace::Sequence::FeatureList</i> object directly, please consult the source code for the <b><i>new()</i></b><i></i> method.</p> <h2>OBJECT METHODS</h2>
<p>There are only two methods in <i>Ace::Sequence::FeatureList</i>.</p>
<dl> 
<dt><b>type()</b></dt> 
<dd>This method has five distinct behaviors, depending on its context and the number of parameters. Usage should be intuitive  <pre> Context       Arguments       Behavior
 -------       ---------       --------
 scalar         -none-         total count of features in list
 array          -none-         list feature types (e.g. &quot;exon&quot;)
 scalar          type          count features of this type
 array           type          list subtypes of this type
 -any-       type,subtype      count features of this type &amp; subtype
    </pre> <p>For example, this code fragment will count the number of exons present on the list:</p>  <pre>  $exon_count = $list-&gt;type('exon');
    </pre> <p>This code fragment will count the number of exons found by &quot;genefinder&quot;:</p>  <pre>  $predicted_exon_count = $list-&gt;type('exon','genefinder');
    </pre> <p>This code fragment will print out all subtypes of &quot;exon&quot; and their counts:</p>  <pre>  for my $subtype ($list-&gt;type('exon')) {
      print $subtype,&quot;\t&quot;,$list-&gt;type('exon',$subtype),&quot;\n&quot;;
  }
    </pre> </dd> 
<dt><b>asString()</b></dt> 
<dd> <pre>  print $list-&gt;asString;
    </pre> <p>This dumps the list out in tab-delimited format. The order of columns is type, subtype, count.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Sequence, Ace::Sequence::Feature, GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@w3.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1999, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
