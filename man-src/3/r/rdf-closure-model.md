---
title: "RDF::Closure::Model(3)"
name: "rdf-closure-model"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-closure-model/"
description: "RDF::Closure::Model – RDF::Trine::Model-compatible inferface"
---

<p>RDF::Closure::Model – RDF::Trine::Model-compatible inferface</p> <h2>DESCRIPTION</h2>
<p>This module provides a subclass of RDF::Trine::Model allowing you to dollop some reasoning into existing RDF::Trine code very easily. While RDF::Closure::Engine allows you to infer lots of new statements from an existing model, this class also allows you to add and remove statements from the reasoned model with new inferences calculated on-the-fly.</p>
<p>Removing a statement is much slower than adding one, though adding a statement isn't what you'd call fast. Juditious use of &quot;begin_bulk_ops&quot; and &quot;end_bulk_ops&quot; is recomnmended.</p>
<p>If a lot of statements have been added and removed from a model since it was created, then it's theoretically possible for the inferred data to contain statements which are no longer entailed by the explicit data, or for the inferred data to be missing some inferences. A &quot;recalculate&quot; method is provided which allows you to re-run the inference from scratch.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;new($input, [, engine =&gt; $engine ] [, store =&gt; $store ])&quot; <p>Instantiates a module. $input may be undef, an existing RDF::Trine::Model or an RDF::Trine::Store. The input will not be modified.</p> <p>$engine is the inference engine to use; a string suitable for passing to &quot;RDF::Closure::Engine-&gt;new&quot;; defaults to 'RDFS'.</p> <p>$store is an RDF::Trine::Store to use to build the inferred model in; defaults to a new, temporary store.</p> </dd>
</dl> <h3>Methods</h3>
<p>This package inherits from RDF::Trine::Model and provides all the methods it does. It additionally provides:</p>
<ul> <li>&quot;entailment_regime&quot; <p>Returns a URI string identifying the type of inference in use.</p> </li> <li>&quot;recalculate&quot; <p>Drops and re-infers all inferred data.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>RDF::Closure, RDF::Closure::Engine, RDF::Trine::Model.</p>
<p>Take careful note of the &quot;begin_bulk_ops&quot; and &quot;end_bulk_ops&quot; methods present in RDF::Trine::Model. Judicious use of them can seriously speed up this module.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under any of the following licences:</p>
<ul> <li>The Artistic License 1.0 &lt;http://www.perlfoundation.org/artistic_license_1_0&gt;.</li> <li>The GNU General Public License Version 1 &lt;http://www.gnu.org/licenses/old-licenses/gpl-1.0.txt&gt;, or (at your option) any later version.</li> <li>The W3C Software Notice and License &lt;http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231&gt;.</li> <li>The Clarified Artistic License &lt;http://www.ncftp.com/ncftp/doc/LICENSE.txt&gt;.</li>
</ul> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
