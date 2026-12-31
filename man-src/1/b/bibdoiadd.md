---

title: "bibdoiadd(1)"
name: "bibdoiadd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibdoiadd/"
description: "bibdoiadd.pl – add DOI numbers to papers in a given bib file"
---

<p>bibdoiadd.pl – add DOI numbers to papers in a given bib file</p> <h2>SYNOPSIS</h2>
<pre><code>bibdoiadd [-c config_file] [-C 1|0] [-d] [-e 1|0] [-f] [-o output] bib_file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>config_file</i></dt> 
<dd>Configuration file. If this file is absent, some defaults are used. See below for its format.</dd> 
<dt><b>-C</b> 1|0</dt> 
<dd>Whether to canonicalize names in the output (1) or not (0). By default, 1.</dd> 
<dt>B[-d]</dt> 
<dd>Debug mode on.</dd> 
<dt><b>-e</b></dt> 
<dd>If 1 (default), add empty doi if a doi cannot be found. This prevents repeated searches for the same entries if you add new entries to the file. Calling &quot;-e 0&quot; suppresses this behavior.</dd> 
<dt><b>-f</b></dt> 
<dd>Force checking doi number even if one is present</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>Output file. If this option is not used, the name for the output file is formed by adding &quot;_doi&quot; to the input file</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The script reads a BibTeX file. It checks whether the entries have DOIs. If not, it tries to contact http://www.crossref.org to get the corresponding DOI. The result is a BibTeX file with the fields &quot;doi=...&quot; added.</p>
<p>The name of the output file is either set by the <b>-o</b> option or is derived by adding the suffix &quot;_doi&quot; to the output file.</p>
<p>Every BibTeX record in the input is parsed, using BibTeX::Parser, but only the ones that do not have the &quot;doi&quot; field (or &quot;mrnumber&quot; or &quot;zblnumber&quot; for the sibling scripts) are processed. These entries without the requested field are written back, as described in BibTeX::Parser::Entry.</p>
<p>The bib records that are not processed (because they already have the requested field) are written back as-is, without any reformatting.</p>
<p>There are (were?) two options for making queries with Crossref: free account and paid membership. In the first case you still must register with Crossref and are limited to a small number of queries, see the agreement at &quot;http://www.crossref.org/01company/free_services_agreement.html&quot;. In the second case you have a username and password, and can use them for automatic queries. I am not sure whether the use of this script is allowed for the free account holders. At any rate, if you want to add DOIs to a large number of entries, you should register as a paid member.</p> <h2>CONFIGURATION FILE</h2>
<p>The configuration file relates to the Crossref queries, and is mostly self-explanatory: it has comments (starting with &quot;#&quot;) and assginments in the form</p>

<pre>   $field = value ;
</pre>
<p>The important parameters are $mode ('free' or 'paid'), $email (for free users) and $username &amp; $password for paid members.</p> <h2>EXAMPLES</h2>
<pre>   bibdoiadd -c bibdoiadd.cfg -o - citations.bib &gt; result.bib
   bibdoiadd -c bibdoiadd.cfg -o result.bib citations.bib
</pre> <h2>AUTHOR</h2>
<p>Boris Veytsman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2026 Boris Veytsman</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
