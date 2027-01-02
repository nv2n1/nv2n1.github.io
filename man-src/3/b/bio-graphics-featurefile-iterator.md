---
title: "Bio::Graphics::FeatureFile::Iterator(3)"
name: "bio-graphics-featurefile-iterator"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-featurefile-iterator/"
description: "Bio::Graphics::FeatureFile::Iterator – Iterator across a Bio::Graphics::FeatureFile"
---

<p>Bio::Graphics::FeatureFile::Iterator -- Iterator across a Bio::Graphics::FeatureFile</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Graphics::FeatureFile;
 my $data  = Bio::Graphics::FeatureFile-&gt;new(-file =&gt; 'features.txt');
 my $iterator = $data-&gt;get_seq_stream;
 while (my $feature = $iterator-&gt;next_seq) {
   print $feature-&gt;display_id,"\t",$feature-&gt;start,"\t",$feature-&gt;end,"\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is a Bio::SeqIO-like object that recognizes the <b>next_seq()</b> and <b>next_feature()</b> methods. The two methods are synonymous.</p>
<p>There is also a <b>rewind()</b> method which will start iterating from the beginning again.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Feature, Bio::Graphics::FeatureFile</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
