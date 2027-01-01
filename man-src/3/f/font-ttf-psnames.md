---
title: "Font::TTF::PSNames(3)"
name: "font-ttf-psnames"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-psnames/"
description: "Font::TTF::PSNames – Utilities for Postscript glyph name processing"
---

<p>Font::TTF::PSNames – Utilities for Postscript glyph name processing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Font::TTF::PSNames qw(parse lookup);
  $name = lookup($uni);
  $uni = parse($name);</code></pre><h2>METHODS</h2> <h3>lookup ( $usv [, $noAlt [, $noUni] ])</h3>
<p>return the Adobe-recommended glyph name for a specific Unicode codepoint (integer). By default returns &quot;uniXXXX&quot; names rather than &quot;afiiNNNNN&quot; or &quot;SFnnnnnn&quot; names</p>
<p>If $noAlt is true, &quot;afii&quot; and &quot;SF&quot; names are returned rather than &quot;uniXXXX&quot;.</p>
<p>if $noUni is true, returns undef if it would have to resort to &quot;uniXXXX&quot; or &quot;uXXXXXX&quot; style names. Essentially this represents a straight lookup in the Adobe-recommended list.</p> <h3>parse ( $glyphname )</h3>
<p>Parse an Adobe-conformant glyph name, generating a Unicode codepoint sequence equivalent to the glyph (or glyph components, should the name represent a ligature). In scalar context, returns a reference to an array of Unicodes (decimal). Array is empty if the glyph name is non-conformant. In list context, the first item returned is the same array reference as above. The second item is a reference to an array containing the extensions (if any) present on the glyph name. The '.' that precedes each extension is not included.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
