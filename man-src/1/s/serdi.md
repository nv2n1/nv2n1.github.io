---

title: "serdi(1)"
name: "serdi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-serdi/"
description: "serdi – read and write RDF syntax"
---

<p><code>serdi</code> – read and write RDF syntax</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>serdi</code></td> <td>[<code>-abefhlqv</code>] [<code>-c</code> <var>prefix</var>] [<code>-i</code> <var>syntax</var>] [<code>-o</code> <var>syntax</var>] [<code>-p</code> <var>prefix</var>] [<code>-r</code> <var>root</var>] [<code>-s</code> <var>string</var>] <var>input</var> [<var>base_uri</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>serdi</code> is a fast command-line utility for streaming and processing RDF data. It reads an RDF document and writes the data to stdout, possibly transformed and/or in a different syntax. By default, the input syntax is guessed from the file extension, and output is written in NTriples or NQuads.</p>
<p><code>serdi</code> can be used to check for syntax errors, convert from one syntax to another, pretty-print documents, or transform URIs and blank node IDs.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Write ASCII output. If this is enabled, all non-ASCII characters will be escaped, even if the output syntax allows them to be written in UTF-8.</dd> 
<dt><code>-b</code></dt> 
<dd>Bulk output writing. If this is enabled, output will be written a page at a time, rather than a byte at a time.</dd> 
<dt><code>-c</code> <var>prefix</var></dt> 
<dd>Chop <var>prefix</var> from matching blank node IDs. This is typically used to revert the effects of <code>-p</code>. For example, with <var>prefix</var> “doc01”, the blank node <code>_:doc01b42</code> will be emitted as <code>_:b42</code>.</dd> 
<dt><code>-e</code></dt> 
<dd>Eat input one character at a time, rather than a page at a time which is the default. This is useful when reading from a pipe since output will be generated immediately as input arrives, rather than waiting until an entire page of input has arrived. With this option serdi uses one page less memory, but will likely be significantly slower.</dd> 
<dt><code>-f</code></dt> 
<dd>Fast and loose URI mode: preserve full URIs (without qualifying or making relative), and pass prefixed names through as-is.</dd> 
<dt><code>-h</code></dt> 
<dd>Print the command line options.</dd> 
<dt><code>-i</code> <var>syntax</var></dt> 
<dd>Read input as <var>syntax</var>. Case is ignored, valid values are: “NQuads”, “NTriples”, “TriG”, “Turtle”.</dd> 
<dt><code>-l</code></dt> 
<dd>Lax (non-strict) parsing. If this is enabled, recoverable syntax errors will print a warning, but parsing will proceed starting at the next statement if possible. Note that data may be lost when using this option.</dd> 
<dt><code>-o</code> <var>syntax</var></dt> 
<dd>Write output as <var>syntax</var>. Case is ignored, valid values are: “NQuads”, “NTriples”, “TriG”, “Turtle”.</dd> 
<dt><code>-p</code> <var>prefix</var></dt> 
<dd>Add <var>prefix</var> to blank node IDs. This can be used to avoid clashes between blank node IDs in input documents. The effects can be reversed in a later run with <code>-c</code>. For example, with <var>prefix</var> “doc01”, the blank node <code>_:b42</code> will be emitted as <code>_:doc01b42</code>.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress all output except data.</dd> 
<dt><code>-r</code> <var>root</var></dt> 
<dd>Keep relative URIs within a <var>root</var> URI. This will avoid creating any relative URI references with leading path segments like ../ that enter a parent of <var>root</var>. <p>For example, if /home/you/file.ttl is written to the file /home/me/output.ttl using the destination's base URI, then it could be written as <code>&lt;../you/file.ttl&gt;</code>. Setting <code>-r</code> <code>file:///home/me/</code> would prevent references from “escaping” like this, so the above would instead be written as <code>&lt;file:///home/you/file.ttl&gt;</code>, since it can't be expressed relative to the root URI.</p> <p>This is useful for keeping relative references within some directory.</p> </dd> 
<dt><code>-s</code> <var>string</var></dt> 
<dd>Parse <var>string</var> input instead of a file (terminates options).</dd> 
<dt><code>-v</code></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>serdi</code> exits with a status of 0, or non-zero if an error occurred.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Pretty-print a document:</dt> 
<dd><code>serdi</code> <code>-o</code> <var>turtle</var> file.ttl &gt; out.ttl</dd> 
<dt>Print any errors:</dt> 
<dd><code>serdi</code> file.ttl &gt; /dev/null</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><a href="http://drobilla.net/software/serd/">http://drobilla.net/software/serd/</a></li> <li><a href="http://gitlab.com/drobilla/serd/">http://gitlab.com/drobilla/serd/</a></li>
</ul> <h2>STANDARDS</h2>
<ul> <li><cite>W3C, RDF 1.1 NQuads, February 2014.</cite> <a href="https://www.w3.org/TR/n-quads/">https://www.w3.org/TR/n-quads/</a></li> <li><cite>W3C, RDF 1.1 NTriples, February 2014.</cite> <a href="https://www.w3.org/TR/n-triples/">https://www.w3.org/TR/n-triples/</a></li> <li><cite>W3C, RDF 1.1 TriG, February 2014.</cite> <a href="https://www.w3.org/TR/trig/">https://www.w3.org/TR/trig/</a></li> <li><cite>W3C, RDF 1.1 Turtle, February 2014.</cite> <a href="https://www.w3.org/TR/turtle/">https://www.w3.org/TR/turtle/</a></li>
</ul> <h2>AUTHORS</h2>
<p><code>serdi</code> is a part of serd, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
