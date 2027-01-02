---
title: "HTML::HTML5::Outline::RDF(3)"
name: "html-html5-outline-rdf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-outline-rdf/"
description: "HTML::HTML5::Outline::RDF – RDF-related methods"
---

<p>HTML::HTML5::Outline::RDF – RDF-related methods</p> <h2>DESCRIPTION</h2>
<p>Some of the RDF-related functionality of &quot;HTML::HTML5::Outline&quot; is split out into this module so that the basic outline functionality can still be used if &quot;RDF::Trine&quot; is not installed.</p>
<p>RDF support can be disabled using:</p>

<pre>        use HTML::HTML5::Outline rdf =&gt; 0;
</pre>
<p>No user-servicable parts within.</p> <h2>SEE ALSO</h2>
<p>HTML::HTML5::Outline.</p>
<p>RDF::Trine, RDF::RDFa::Parser, &lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2008-2011 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
