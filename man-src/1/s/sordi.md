---

title: "sordi(1)"
name: "sordi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sordi/"
description: "sordi – load and rewrite RDF data"
---

<p><code>sordi</code> – load and rewrite RDF data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sordi</code></td> <td>[<code>-hv</code>] [<code>-i</code> <var>syntax</var>] [<code>-o</code> <var>syntax</var>] [<code>-s</code> <var>string</var>] <var>input</var> [<var>base_uri</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sordi</code> is a command-line utility for loading RDF data into a model, and writing it out again.</p>
<p><code>sordi</code> is mainly useful for things like removing duplicate statements, merging data files, or aggressive pretty-printing with statement reordering.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print the command line options.  </dd> 
<dt><code>-i</code> <var>syntax</var></dt> 
<dd>Read input as <var>syntax</var>. Case is ignored, valid values are: “NQuads”, “NTriples”, “TriG”, “Turtle”.  </dd> 
<dt><code>-o</code> <var>syntax</var></dt> 
<dd>Write output as <var>syntax</var>. Case is ignored, valid values are: “NQuads”, “NTriples”, “TriG”, “Turtle”.  </dd> 
<dt><code>-s</code> <var>string</var></dt> 
<dd>Parse <var>string</var> input instead of a file (terminates options).  </dd> 
<dt><code>-v</code></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>sordi</code> exits with a status of 0, or non-zero if an error occurred.</p> <h2>SEE ALSO</h2>
<ul> <li><a href="/docs/linux/man/1-serdi/">serdi</a>(1)</li> <li><a href="/docs/linux/man/1-sord_validate/">sord_validate</a>(1)</li> <li><a href="http://drobilla.net/software/sord/">http://drobilla.net/software/sord/</a></li> <li><a href="http://gitlab.com/drobilla/sord/">http://gitlab.com/drobilla/sord/</a></li>
</ul> <h2>STANDARDS</h2>
<ul> <li><cite>W3C, RDF 1.1 NQuads, February 2014.</cite> <a href="https://www.w3.org/TR/n-quads/">https://www.w3.org/TR/n-quads/</a></li> <li><cite>W3C, RDF 1.1 NTriples, February 2014.</cite> <a href="https://www.w3.org/TR/n-triples/">https://www.w3.org/TR/n-triples/</a></li> <li><cite>W3C, RDF 1.1 TriG, February 2014.</cite> <a href="https://www.w3.org/TR/trig/">https://www.w3.org/TR/trig/</a></li> <li><cite>W3C, RDF 1.1 Turtle, February 2014.</cite> <a href="https://www.w3.org/TR/turtle/">https://www.w3.org/TR/turtle/</a></li>
</ul> <h2>AUTHORS</h2>
<p><code>sordi</code> is a part of sord, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
