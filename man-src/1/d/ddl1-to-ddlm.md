---
title: "ddl1-to-ddlm(1)"
name: "ddl1-to-ddlm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddl1-to-ddlm/"
description: "ddl1-to-ddlm – convert DDL1 dictionaries to DDLm."
---

<p>ddl1-to-ddlm – convert DDL1 dictionaries to DDLm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ddl1-to-ddlm --options dictionary1.dic dictionary*.dic</code></pre><h2>DESCRIPTION</h2>
<p>Convert DDL1 dictionaries to DDLm.</p>
 <h2>OPTIONS</h2>
<p>--new-version 1.23.45 <br/> Set the version of converted dictionary.</p>

<p>--use-current-date <br/> Set dictionary modification date to today. Default.</p>
<p>--keep-original-date <br/> Retain original dictionary modification date.</p>

<p>--imports 'cif_core.dic,cif_cod.dic' <br/> A list of CIF dictionary files (compliant with DDLm) <br/> that are used in the converted dictionary's definitions <br/> and have to be included in the converted dictionary. <br/> List elements are separated either by ',' or ' '.</p>
<p>--add-import 'cif new dictionary.dic' <br/> Add additional CIF dictionary to the import list.</p>
<p>--clear-imports <br/> Remove all CIF dictionaries from the import list.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report ddl1-to-ddlm bugs using e-mail: cod-bugs@ibt.lt</p>
