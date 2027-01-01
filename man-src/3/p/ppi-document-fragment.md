---
title: "PPI::Document::Fragment(3)"
name: "ppi-document-fragment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-document-fragment/"
description: "PPI::Document::Fragment – A fragment of a Perl Document"
---

<p>PPI::Document::Fragment – A fragment of a Perl Document</p> <h2>DESCRIPTION</h2>
<p>In some situations you might want to work with a fragment of a larger document. &quot;PPI::Document::Fragment&quot; is a class intended for this purpose. It is functionally almost identical to a normal PPI::Document, except that it is not possible to get line/column positions for the elements within it, and it does not represent a scope.</p> <h2>METHODS</h2> <h3>index_locations</h3>
<p>Unlike when called on a PPI::Document object, you should not be attempting to find locations of things within a PPI::Document::Fragment, and thus any call to the &quot;index_locations&quot; will print a warning and return &quot;undef&quot; instead of attempting to index the locations of the Elements.</p> <h2>TO DO</h2>
<p>Integrate this into the rest of PPI so it has actual practical uses. The most obvious would be to implement arbitrary cut/copy/paste more easily.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
