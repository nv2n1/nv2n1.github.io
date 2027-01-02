---
title: "cod_manage_related(1)"
name: "cod_manage_related"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cod_manage_related/"
description: "cod_manage_related – embed provided relationships between databases into a CIF file using the COD notation described in the 'cod_cif.dic' dictionary."
---

<p>cod_manage_related – embed provided relationships between databases into a CIF file using the COD notation described in the 'cod_cif.dic' dictionary.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cod_manage_related --options input1.cif</code></pre><h2>DESCRIPTION</h2>
<p>Embed provided relationships between databases into a CIF file using the COD notation described in the 'cod_cif.dic' dictionary.</p>
 <h2>OPTIONS</h2>
<p>--related-entry-code <br/> Identifier of the related entry in the external database.</p>
<p>--related-entry-database <br/> Name of the database that the related entry belongs to.</p>
<p>--related-entry-description <br/> Description of the related entry.</p>
<p>--related-entry-uri <br/> The URI pointing to the related entry.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cod_manage_related bugs using e-mail: cod-bugs@ibt.lt</p>
