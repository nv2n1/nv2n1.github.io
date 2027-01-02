---
title: "bibtexconv-odt(1)"
name: "bibtexconv-odt"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtexconv-odt/"
description: "bibtexconv-odt – ODT Helper Script for BibTeX Converter"
---

<p><code>bibtexconv-odt</code> – ODT Helper Script for BibTeX Converter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bibtexconv-odt</code></td> <td>Template_ODT Output_ODT BibTeX_File Export_Script</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bibtexconv-odt</code> runs bibtexconv to generate an Open Document Text (ODT) content.xml file, which is then joined with an existing template ODT file into an output ODT file.</p> <h2>OPTIONS</h2>
<p>The following arguments have to be provided:</p>
<dl> 
<dt>Template_ODT</dt> 
<dd>The template ODT file.</dd> 
<dt>Output_ODT</dt> 
<dd>The output ODT file.</dd> 
<dt>BibTeX_File</dt> 
<dd>The input BibTeX file for BibTeXConv.</dd> 
<dt>Export_Script</dt> 
<dd>The input export script for BibTeXConv.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>bibtexconv-odt \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ODT-Template.odt \ <br/> MyPublications.odt \ <br/> /usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> /usr/share/doc/bibtexconv/examples/odt-example.export <br/> Uses export script /usr/share/doc/bibtexconv/examples/odt-example.export to export references from /usr/share/doc/bibtexconv/examples/ExampleReferences.bib to MyPublications.odt as OpenDocument Text (ODT), according to the template ODT file /usr/share/doc/bibtexconv/examples/ODT-Template.odt.</dd>
</dl>
