---
title: "RDF::Closure::Engine(3)"
name: "rdf-closure-engine"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-closure-engine/"
description: "RDF::Closure::Engine – an engine for inferring triples"
---

<p>RDF::Closure::Engine – an engine for inferring triples</p> <h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;new($regime, $model, @arguments)&quot; <p>Instantiates an inference engine. This:</p>  <pre>  RDF::Closure::Engine-&gt;new('RDFS', $model, @args);
    </pre> <p>is just a shortcut for:</p>  <pre>  RDF::Closure::Engine::RDFS-&gt;new($model, @args);
    </pre> <p>Though in the former, 'RDFS' is treated case-insensitively.</p> <p>$model must be an RDF::Trine::Model which the engine will read its input from and write its output to.</p> </dd>
</dl> <h3>Methods</h3>
<ul> <li>&quot;entailment_regime&quot; <p>Returns a URI string identifying the type of inference implemented by the engine, or undef.</p> </li> <li>&quot;graph&quot; <p>Returns the RDF::Trine::Model the engine is operating on.</p> </li> <li>&quot;closure( [ $is_subsequent ] )&quot; <p>Adds any new triples to the graph that can be inferred.</p> <p>If $is_subsequent is true, then skips axioms.</p> </li> <li>&quot;errors&quot; <p>Returns a list of consistency violations found so far.</p> </li> <li>&quot;reset&quot; <p>Removes all inferred triples from the graph.</p> </li>
</ul> <h3>Class Method</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;engines&quot; <p>Return a list of engines installed, e.g. 'RDF::Closure::Engine::RDFS'.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Closure, RDF::Closure::Engine::RDFS, RDF::Closure::Engine::OWL2RL, RDF::Closure::Engine::OWL2Plus.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under any of the following licences:</p>
<ul> <li>The Artistic License 1.0 &lt;http://www.perlfoundation.org/artistic_license_1_0&gt;.</li> <li>The GNU General Public License Version 1 &lt;http://www.gnu.org/licenses/old-licenses/gpl-1.0.txt&gt;, or (at your option) any later version.</li> <li>The W3C Software Notice and License &lt;http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231&gt;.</li> <li>The Clarified Artistic License &lt;http://www.ncftp.com/ncftp/doc/LICENSE.txt&gt;.</li>
</ul> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
