---
title: "cod2rdf(1)"
name: "cod2rdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cod2rdf/"
description: "cod2rdf – describe (in RDF format) properties of COD structures."
---

<p>cod2rdf – describe (in RDF format) properties of COD structures.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cod2rdf --options 1000000 "[1-9][0-9]6"</code></pre><h2>DESCRIPTION</h2>
<p>Describe (in RDF format) properties of COD structures.</p>
 <h2>OPTIONS</h2>
<p>-d, --database cod <br/> Use database &quot;cod&quot; to query for structures.</p>

<p>-h, --host www.crystallography.net</p>
<p>-s, --server www.crystallography.net <br/> Query COD database on the host 'www.crystallography.net'.</p>

<p>-l, --localhost <br/> Use database server on the localhost to query the <br/> COD database.</p>

<p>-p, --port 3306 <br/> Use the specified port to query structures <br/> (default: 3306).</p>

<p>--platform mysql <br/> Use specified SQL platform (default: 'mysql').</p>

<p>-u, --user cod_reader <br/> Use user name &quot;cod_reader&quot; to access the COD database. <br/> This user should have at least the SELECT privilege, <br/> i.e. should be able to read the COD database, without <br/> supplying a password.</p>

<p>--password <br/> Use the specified password to connect (default: '').</p>

<p>--vocabulary-namespace cod <br/> Use vocabulary namespace &quot;cod&quot; to prefix properties <br/> native to the queried database.</p>

<p>--vocabulary-url-prefix http://www.crystallography.net/cod/doc/rdf/ <br/> Specify URL prefix for database's native namespace.</p>

<p>--prefix, --db-url-prefix http://www.crystallography.net/cod/ <br/> Specify URL prefix for all objects in the queried <br/> database.</p>

<p>--postfix, --db-url-postfix .html <br/> Specify URL postfix for all objects in the queried <br/> database.</p>

<p>--def-table, --definition-table databases <br/> Look &quot;databases&quot; table for descriptions of remote <br/> databases.</p>

<p>--db-name, --database-name cod <br/> Use &quot;cod&quot; as the abbreviation of queried databases. <br/> This abbreviation is used in construction of <br/> cross-referencing table names, i.e. &quot;pubchem_x_cod&quot;.</p>

<p>--from <br/> Generate RDFs for all database entries starting at <br/> specified entry and ending at either the entry <br/> specified using '--to' command line option or the <br/> last entry in the database.</p>

<p>--to <br/> Generate RDFs for all database entries from either the <br/> entry specified using '--from' command line option or <br/> the first entry in the database.</p>

<p>--range <br/> Generate RDFs for all database entries in the specified <br/> range. Range should be specified in the form 'X-Y', where <br/> X is the first and Y is the last entry.</p>

<p>--revision <br/> Generate RDFs for all database entries deposited in the <br/> specified or older Subversion revision of the database.</p>

<p>--split-author-names <br/> Split author names in internal database representation <br/> at semicolons (';') to produce RDF-parsable list of <br/> author names. Each author in such list is marked with <br/> &quot;author&quot; property instead of &quot;authors&quot;, which is used <br/> for non-split value (default).</p>

<p>--no-split-author-names, --dont-split-author-names <br/> Make no assumptions about internal database <br/> representation of author list.</p>

<p>--xml-output <br/> Output RDF in XML carrier format (default).</p>

<p>--n3-output <br/> Output RDF in N3 (Notation3) carrier format.</p>

<p>--turtle-output <br/> Output RDF in Turtle carrier format.</p>

<p>--ntriples-output, --n-triples-output <br/> Output RDF in N-Triples carrier format.</p>

<p>--replace-utf-codepoints-from <br/> Replace Unicode code points starting at specified point <br/> with carrier format-specific entities.</p>

<p>--no-replace-utf-codepoints, --dont-replace-utf-code-points <br/> Leave Unicode code points unescaped (default).</p>

<p>--html-utf-escapes <br/> Escape Unicode code points using HTML hexadecimal format <br/> corresponding to '&amp;#x%04X;' formatted string (default).</p>

<p>--internal-utf-escapes <br/> Escape Unicode code points using internal format <br/> corresponding to '\u%04X' formatted string.</p>

<p>--utf-escape-format <br/> Escape Unicode code points using format corresponding <br/> to the provided formatted string.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cod2rdf bugs using e-mail: cod-bugs@ibt.lt</p>
