---
title: "PPI::Normal(3)"
name: "ppi-normal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-normal/"
description: "PPI::Normal – Normalize Perl Documents"
---

<p>PPI::Normal – Normalize Perl Documents</p> <h3>DESCRIPTION</h3>
<p>Perl Documents, as created by PPI, are typically filled with all sorts of mess such as whitespace and comments and other things that don't effect the actual meaning of the code.</p>
<p>In addition, because there is more than one way to do most things, and the syntax of Perl itself is quite flexible, there are many ways in which the &quot;same&quot; code can look quite different.</p>
<p>PPI::Normal attempts to resolve this by providing a variety of mechanisms and algorithms to &quot;normalize&quot; Perl Documents, and determine a sort of base form for them (although this base form will be a memory structure, and not something that can be turned back into Perl source code).</p>
<p>The process itself is quite complex, and so for convenience and extensibility it has been separated into a number of layers. At a later point, it will be possible to write Plugin classes to insert additional normalization steps into the various different layers.</p>
<p>In addition, you can choose to do the normalization only as deep as a particular layer, depending on aggressively you want the normalization process to be.</p> <h2>METHODS</h2> <h3>register $function =&gt; $layer, ...</h3>
<p>The &quot;register&quot; method is used by normalization method providers to tell the normalization engines which functions need to be run, and in which layer they apply.</p>
<p>Provide a set of key/value pairs, where the key is the full name of the function (in string form), and the value is the layer (see description of the layers above) in which it should be run.</p>
<p>Returns true if all functions are registered, or &quot;undef&quot; on error.</p> <h3>new</h3>
<pre>  my $level_1 = PPI::Normal-&gt;new;
  my $level_2 = PPI::Normal-&gt;new(2);
</pre>
<p>Creates a new normalization object, to which Document objects can be passed to be normalized.</p>
<p>Of course, what you probably REALLY want is just to call PPI::Document's &quot;normalize&quot; method.</p>
<p>Takes an optional single parameter of the normalisation layer to use, which at this time can be either &quot;1&quot; or &quot;2&quot;.</p>
<p>Returns a new &quot;PPI::Normal&quot; object, or &quot;undef&quot; on error.</p> <h2>layer</h2>
<p>The &quot;layer&quot; accessor returns the normalisation layer of the object.</p> <h3>process</h3>
<p>The &quot;process&quot; method takes anything that can be converted to a PPI::Document (object, SCALAR ref, filename), loads it and applies the normalisation process to the document.</p>
<p>Returns a PPI::Document::Normalized object, or &quot;undef&quot; on error.</p> <h2>NOTES</h2>
<p>The following normalisation layers are implemented. When writing plugins, you should register each transformation function with the appropriate layer.</p> <h3>Layer 1 - Insignificant Data Removal</h3>
<p>The basic step common to all normalization, layer 1 scans through the Document and removes all whitespace, comments, POD, and anything else that returns false for its &quot;significant&quot; method.</p>
<p>It also checks each Element and removes known-useless sub-element metadata such as the Element's physical position in the file.</p> <h3>Layer 2 - Significant Element Removal</h3>
<p>After the removal of the insignificant data, Layer 2 removed larger, more complex, and superficially &quot;significant&quot; elements, that can be removed for the purposes of normalisation.</p>
<p>Examples from this layer include pragmas, now-useless statement separators (since the PDOM tree is holding statement elements), and several other minor bits and pieces.</p> <h3>Layer 3 - TO BE COMPLETED</h3>
<p>This version of the forward-port of the Perl::Compare functionality to the 0.900+ API of PPI only implements Layer 1 and 2 at this time.</p> <h2>TO DO</h2>
<p>- Write the other 4-5 layers :)</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
