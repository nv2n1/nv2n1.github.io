---
title: "Pandoc::Filter::HeaderIdentifiers(3)"
name: "pandoc-filter-headeridentifiers"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-filter-headeridentifiers/"
description: "Pandoc::Filter::HeaderIdentifiers – Add identifiers to headers"
---

<p>Pandoc::Filter::HeaderIdentifiers – Add identifiers to headers</p> <h2>SYNOPSIS</h2>
<pre><code>  my $id = header_identifier( $header-&gt;content );       # calculate identifier
  Pandoc::Filter::HeaderIdentifiers-&gt;new-&gt;apply($doc);  # add all identifiers</code></pre><h2>DESCRIPTION</h2>
<p>This Pandoc::Filter adds identifier attributes (id) to all Headers elements. It uses the same algorithm as internally used by pandoc. The module also exports function &quot;header_identifier&quot; to calculate an identifier from a list of elements.</p> <h2>FUNCTIONS</h2> <h3>header_identifier( $content [, $ids ] )</h3>
<p>Returns an identifier for a given list of inlines or string ($content). Optionally takes into account and updates existing ids, given as hash reference mapping identifier to usage count ($ids).</p> <h2>METHODS</h2> <h3>apply( $element [, $ids ] )</h3>
<p>Add identifiers to all Header elements found at a given element (typically a Document. A hash reference of existing identifier counts (or an empty hash to get the new counts) can be passed in addition.</p> <h2>CHARACTER PROPERTIES</h2> <h3>InPandocHeaderIdentifier</h3>
<p>Matches all Unicode lowercase letters, digits 0 to 9, underscore, hyphen, and period. In the unlikely event that you want to check whether a given string could have been generated as header identifier, use this:</p>

<pre>  $id =~ /^\p{InPandocHeaderIdentifier}+$/ and $id =~ /^\p{Letter}/
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://pandoc.org/MANUAL.html#header-identifiers&gt;</p>
