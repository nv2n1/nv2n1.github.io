---
title: "RDF::Closure::DatatypeHandling(3)"
name: "rdf-closure-datatypehandling"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-closure-datatypehandling/"
description: "RDF::Closure::DatatypeHandling – validate and canonicalise typed literals"
---

<p>RDF::Closure::DatatypeHandling – validate and canonicalise typed literals</p> <h2>ANALOGOUS PYTHON</h2>
<p>RDFClosure/DatatypeHandling.py</p> <h2>DESCRIPTION</h2>
<p>Provides datatype handling functions for OWL 2 RL and RDFS datatypes.</p> <h3>Functional Interface</h3>
<p>This module can export four functions:</p>
<ul> <li>&quot;literal_canonical($lit)&quot; <p>Given an RDF::Trine::Node::Literal, returns a literal with the canonical lexical value for its given datatype. If the literal is not a valid lexical form for its datatype throws an Error.</p> <p>If the literal is a plain literal, returns an rdf:PlainLiteral typed literal; if the literal is of an unrecognised datatype, simply returns the original literal.</p> <p>Note that as per OWL 2 RL rules, xsd:dateTime literals are <i>not</i> shifted to UTC, even though XSD says that UTC is the canonical form. By setting the &quot;force_utc&quot; to true, you can force XSD-style canonicalisation. (See the object-oriented interface.)</p> </li> <li>&quot;literal_canonical_safe($lit)&quot; <p>As per &quot;literal_canonical&quot;, but in the case where a literal is not a valid lexical form, simply returns the original literal.</p> </li> <li>&quot;literal_valid($lit)&quot; <p>Returns true iff the literal is a valid lexical form for its datatype. An example of an invalid literal might be:</p>  <pre>  &quot;2011-02-29&quot;^^xsd:date
    </pre> </li> <li>&quot;literals_identical($lit1, $lit2)&quot; <p>Returns true iff the two literals are identical according to OWL 2 RL. Here are some example pairs that are identical:</p>  <pre>  # integers and decimals are drawn from the same pool of values
  &quot;1.000&quot;^^xsd:decimal
  &quot;1&quot;^^xsd:integer
  
  # different ways of writing the same datetime
  &quot;2010-01-01T12:00:00.000Z&quot;^^xsd:dateTime
  &quot;2010-01-01T12:00:00+00:00&quot;^^xsd:dateTime
    </pre> <p>Here are some example literals that are not identical:</p>  <pre>  # floats and decimals are drawn from different pools of values
  &quot;1.000&quot;^^xsd:float
  &quot;1&quot;^^xsd:integer
  
  # according to OWL 2 these are &quot;equal but not identical&quot;.
  &quot;2010-01-01T12:00:00+00:00&quot;^^xsd:dateTime
  &quot;2010-01-01T11:00:00-01:00&quot;^^xsd:dateTime
    </pre> <p>This latter example is affected by &quot;force_utc&quot;.</p> </li> <li>&quot;literal_to_perl($lit)&quot; <p>Returns a scalar value for the literal, or an appropriate object with overloaded operators (e.g. DateTime, Math::BigInt).</p> </li>
</ul>
<p>Variables $RDF, $RDFS, $OWL and $XSD may also be exported as a convenience. These are RDF::Trine::Namespace objects. Don't modify them.</p> <h3>Object-Oriented Interface</h3>
<pre>  use RDF::Trine;
  use RDF::Closure::DatatypeHandling qw[$XSD];
  
  my $lit     = RDF::Trine::Node::Literal-&gt;new(
    &quot;2010-01-01T11:00:00-01:00&quot;, undef, $XSD-&gt;dateTime);
  my $handler = RDF::Closure::DatatypeHandling-&gt;new(force_utc =&gt; 1);
  print $handler-&gt;literal_canonical($lit)-&gt;as_ntriples;
</pre> <h2>SEE ALSO</h2>
<p>RDF::Closure.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2011 Ivan Herman</p>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under any of the following licences:</p>
<ul> <li>The Artistic License 1.0 &lt;http://www.perlfoundation.org/artistic_license_1_0&gt;.</li> <li>The GNU General Public License Version 1 &lt;http://www.gnu.org/licenses/old-licenses/gpl-1.0.txt&gt;, or (at your option) any later version.</li> <li>The W3C Software Notice and License &lt;http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231&gt;.</li> <li>The Clarified Artistic License &lt;http://www.ncftp.com/ncftp/doc/LICENSE.txt&gt;.</li>
</ul> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
