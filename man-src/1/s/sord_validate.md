---

title: "sord_validate(1)"
name: "sord_validate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sord_validate/"
description: "sord_validate – validate RDF data"
---

<p><code>sord_validate</code> – validate RDF data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sord_validate</code></td> <td>[<code>-hlv</code>] <var>input ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sord_validate</code> is a simple validator which checks that all used properties are actually defined, and that the domain and range of properties is explicitly correct. Note that a validation &quot;error&quot; here doesn't necessarily mean that data is invalid, since it isn't, for example, required to explicitly list types in RDF. This validator implements a more strict and explicit set of rules, based on the realistic needs of simple real-world implementations. For example, missing explicit type information may be warned about, even though even a simple inference engine would be able to deduce it.</p>
<p><code>sord_validate</code> never retrieves data from the web or special places on the file system, it only processes the files passed directly on the command line. This means you must pass all used vocabularies to get a useful result.</p>
<p>If an appropriate schema is available, literals are checked against datatype definitions (both the explicit datatype of the literal itself, as well as any types implied by the corresponding property). Three XML Schema Datatypes (XSD) constraints are currently supported: regular expressions (xsd:pattern), and inclusive ranges (xsd:minimumInclusive and xsd:maximumInclusive). Given an appropriate schema, this is enough to validate against most of the standard XSD datatypes.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-h</code></dt> 
<dd>Print the command line options.  </dd> 
<dt><code>-l</code></dt> 
<dd>Print errors on a single line.  </dd> 
<dt><code>-v</code></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>sord_validate</code> exits with a status of 0 if the input data is valid, or non-zero if there are issues with the data or if an error occurred.</p> <h2>SEE ALSO</h2>
<ul> <li><a href="/docs/linux/man/1-sordi/">sordi</a>(1)</li> <li><a href="http://drobilla.net/software/sord/">http://drobilla.net/software/sord/</a></li> <li><a href="http://gitlab.com/drobilla/sord/">http://gitlab.com/drobilla/sord/</a></li>
</ul> <h2>STANDARDS</h2>
<ul> <li><cite>W3C, RDF 1.1 NQuads, February 2014.</cite> <a href="https://www.w3.org/TR/n-quads/">https://www.w3.org/TR/n-quads/</a></li> <li><cite>W3C, RDF 1.1 NTriples, February 2014.</cite> <a href="https://www.w3.org/TR/n-triples/">https://www.w3.org/TR/n-triples/</a></li> <li><cite>W3C, RDF 1.1 TriG, February 2014.</cite> <a href="https://www.w3.org/TR/trig/">https://www.w3.org/TR/trig/</a></li> <li><cite>W3C, RDF 1.1 Turtle, February 2014.</cite> <a href="https://www.w3.org/TR/turtle/">https://www.w3.org/TR/turtle/</a></li>
</ul> <h2>AUTHORS</h2>
<p><code>sord_validate</code> is a part of sord, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
