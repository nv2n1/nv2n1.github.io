---

title: "ctanbib(1)"
name: "ctanbib"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctanbib/"
description: "ctanbib – retrieve bibliographic information for packages hosted on CTAN"
---

<p>ctanbib – retrieve bibliographic information for packages hosted on CTAN</p> <h2>SYNOPSIS</h2>
<pre><code>ctanbib [options] package-name ...</code></pre><h2>DESCRIPTION</h2>
<p>This command can retrieve bibliographic information for TeX packages hosted on CTAN in the BibTeX format.</p>
<p>Look up the Catalogue entry for each <i>package-name</i> on CTAN (at https://ctan.org/xml/2.0/pkg/<i>package-name</i>), and convert relevant information to a BibTeX entry.</p>
<p>By default, the url field in the output entry is the package's home field value if that is specified in the Catalogue entry; if it isn't, or if the --ctan option is given, https://ctan.org/pkg/<i>package-name</i> is used. Or, if the --CTAN option is given, the url field is the package's directory on CTAN (e.g., /macros/latex/contrib/hyperref).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c,--ctan</dt> 
<dd>Always use CTAN /pkg/ url instead of the package homepage</dd> 
<dt>-C,--CTAN</dt> 
<dd>Use the package's CTAN path as url (e.g.: /support/ctanbib)</dd> 
<dt>-e,--entrytype</dt> 
<dd>(default manual) Change entry type</dd> 
<dt>-h,--help</dt> 
<dd>print the help message.</dd> 
<dt>-p,--pkgname</dt> 
<dd>Wrap the package name in a \ctanbibpkgname command. This command can be redefined in the document for the desired formatting.</dd> 
<dt>-v,--version</dt> 
<dd>print the version info.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>ctanbib latex
</pre>
<p>This minimal invocation will print data using conventional BibLaTeX fields to standard output:</p>
<pre>@manual{latex,
  title = {The latex package},
  subtitle = {A TeX macro package that defines LaTeX},
  author = {Lamport, Leslie and {The LaTeX Project Team}},
  url = {http://www.latex-project.org/},
  urldate = {2026-05-18}, 
  date = {2025-11-01},
  version = {},
}
</pre>
<p>Note that the output does not use TeX control sequences or have completely correct capitalization. <b>ctanbib</b> works only from the (plain text) data available from CTAN; any typesetting niceties are up to you.</p>

<p>With the --entrytype option:</p>
<pre>ctanbib -e ctan hyperref
</pre>
<p>This produces a bib record with the @ctan type:</p>
<pre>@ctan{hyperref,
  title = {The hyperref package},
  subtitle = {Extensive support for hypertext in LaTeX},
  author = {Oberdiek, Heiko and Rahtz, Sebastian
    and {Oberdiek Package Support Group}
    and {The LaTeX Project Team}},
  url = {https://github.com/latex3/hyperref},
  urldate = {2026-05-18}, 
  date = {2026-04-24},
  version = {7.01q},
}
</pre>
 <h2>SEE ALSO</h2>
<p>See ctanbib-doc.pdf (run: texdoc ctanbib) for more details.</p>
 <h2>AUTHOR</h2>
<p>Michal Hoftich <br/> https://github.com/michal-h21/ctanbib</p>
 <h2>LICENSE</h2>
<p>Permission is granted to copy, distribute and/or modify this software under the terms of the LaTeX Project Public License, either version 1.3 of this license or (at your option) any later version.</p>
