---
title: "LaTeXML::Pre::BibTeX(3)"
name: "latexml-pre-bibtex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-pre-bibtex/"
description: "\"LaTeXML::Pre::BibTeX\" – implements a BibTeX parser for LaTeXML."
---

<p>&quot;LaTeXML::Pre::BibTeX&quot; – implements a BibTeX parser for LaTeXML.</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::Pre::BibTeX&quot; serves as a low-level parser of BibTeX database files. It parses and stores a &quot;LaTeXML::Pre::BibTeX::Entry&quot; for each entry into the current STATE. BibTeX &quot;string&quot; macros are substituted into the field values, but no other processing of the data is done. See &quot;LaTeXML::Package::BibTeX.pool.ltxml&quot; for how further processing is carried out, and can be customized.</p> <h3>Creating a BibTeX</h3>
<dl> 
<dt>&quot;my $bib = LaTeXML::Pre::BibTeX-&gt;newFromFile($bibname);&quot;</dt> 
<dd>Creates a &quot;LaTeXML::Pre::BibTeX&quot; object representing a bibliography from a BibTeX database file.</dd> 
<dt>&quot;my $bib = LaTeXML::Pre::BibTeX-&gt;newFromString($string);&quot;</dt> 
<dd>Creates a &quot;LaTeXML::Pre::BibTeX&quot; object representing a bibliography from a string containing the BibTeX data.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;$string = $bib-&gt;toTeX;&quot;</dt> 
<dd>Returns a string containing the TeX code to be digested by a LaTeXML object to process the bibliography. The string contains all @PREAMBLE data and invocations of &quot;\\ProcessBibTeXEntry{$key}&quot; for each bibliographic entry. The $key can be used to lookup the data from $STATE as LookupValue('BIBITEM@'.$key). See &quot;BibTeX.pool&quot; for how the processing is carried out.</dd>
</dl> <h3>BibEntry objects</h3>
<p>The representation of a BibTeX entry.</p>
<dl> 
<dt>&quot;$type = $bibentry-&gt;getType;&quot;</dt> 
<dd>Returns a string naming the entry type of the entry (No aliasing is done here).</dd> 
<dt>&quot;$key = $bibentry-&gt;getKey;&quot;</dt> 
<dd>Returns the bibliographic key for the entry.</dd> 
<dt>&quot;@fields = $bibentry-&gt;getFields;&quot;</dt> 
<dd>Returns a list of pairs &quot;[$name,$value]&quot; representing all fields, in the order defined, for the entry. Both the $name and $value are strings. Field names may be repeated, if they are in the bibliography.</dd> 
<dt>&quot;$value = $bibentry-&gt;getField($name);&quot;</dt> 
<dd>Returns the value (or &quot;undef&quot;) associated with the the given field name. If the field was repeated in the bibliography, only the last one is returned.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
