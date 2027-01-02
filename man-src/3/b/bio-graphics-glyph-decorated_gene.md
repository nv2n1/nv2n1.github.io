---
title: "Bio::Graphics::Glyph::decorated_gene(3)"
name: "bio-graphics-glyph-decorated_gene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-decorated_gene/"
description: "Bio::Graphics::Glyph::decorated_gene – A GFF3-compatible gene glyph with protein decorations"
---

<p>Bio::Graphics::Glyph::decorated_gene – A GFF3-compatible gene glyph with protein decorations</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph has the same functionality as the Bio::Graphics::Glyph::gene glyph, but uses the Bio::Graphics::Glyph::decorated_transcript glyph instead of the Bio::Graphics::Glyph::processed_transcript glyph to draw transcripts.</p>
<p>One usecase for the 'decorated_gene' glyph is to highlight protein features of different splice forms of the same gene to see how splice forms differ in terms of protein features, for example the presence of predicted signal peptides or protein domains.</p>
<p>See Bio::Graphics::Glyph::decorated_transcript for a description of how to provide protein decorations for transcripts.</p>  <h2>SEE ALSO</h2>
<p>Bio::Graphics::Glyph::gene, Bio::Graphics::Glyph::decorated_transcript</p> <h2>AUTHOR</h2>
<p>Christian Frech &lt;cfa24@sfu.ca&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
