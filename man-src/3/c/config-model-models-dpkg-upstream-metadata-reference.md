---
title: "Config::Model::models::Dpkg::Upstream::Metadata::Reference(3)"
name: "config-model-models-dpkg-upstream-metadata-reference"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-upstream-metadata-reference/"
description: "Config::Model::models::Dpkg::Upstream::Metadata::Reference – Configuration class Dpkg::Upstream::Metadata::Reference"
---

<p>Config::Model::models::Dpkg::Upstream::Metadata::Reference – Configuration class Dpkg::Upstream::Metadata::Reference</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>One or more bibliographic references, represented as a mapping or sequence of mappings containing the one or more of the following keys. The values for the keys are always scalars, and the keys that correspond to standard BibTeX entries must provide the same content.</p>
<p>For more details, see &lt;https://dep-team.pages.debian.net/deps/dep12/&gt;</p> <h2>Elements</h2> <h3>Author</h3>
<p>Author list in BibTeX friendly syntax (separating multiple authors by the keyword &quot;and&quot; and using as few as possible abbreviations in the names, as proposed in &lt;http://nwalsh.com/tex/texhelp/bibtx-23.html&gt;). <i> Optional. Type string. </i></p> <h3>Booktitle</h3>
<p>Title of the book the article is published in. <i> Optional. Type uniline. </i></p> <h3>DOI</h3>
<p>This is the digital object identifier of the academic publication describing the packaged work. <i> Optional. Type uniline. </i></p> <h3>Editor</h3>
<p>Editor of the book the article is published in. <i> Optional. Type uniline. </i></p> <h3>Eprint</h3>
<p>Hyperlink to the PDF file of the article. <i> Optional. Type uniline. </i></p> <h3>ISBN</h3>
<p>International Standard Book Number of the book if the article is part of the book or the reference is a book. <i> Optional. Type uniline. </i></p> <h3>ISSN</h3>
<p>International Standard Serial Number of the periodical publication if the article is part of a series. <i> Optional. Type uniline. </i></p> <h3>Journal</h3>
<p>Abbreviated journal name [To be discussed: which standard to recommend ?]. <i> Optional. Type uniline. </i></p> <h3>Number</h3>
<p>Issue number. <i> Optional. Type uniline. </i></p> <h3>Pages</h3>
<p>Article page number(s). [To be discussed] Page number separator must be a single ASCII hyphen. What do we do with condensed notations like 401-10 ? <i> Optional. Type uniline. </i></p> <h3>PMID</h3>
<p>ID number in the &lt;https://www.ncbi.nlm.nih.gov/pubmed/&gt; database. <i> Optional. Type uniline. </i></p> <h3>Publisher</h3>
<p>Publisher of the book containing the article. <i> Optional. Type uniline. </i></p> <h3>Title</h3>
<p>Article title. <i> Optional. Type uniline. </i></p> <h3>Type</h3>
<p>A &lt;http://www.bibtex.org/Format&gt; indicating what is cited. Typical values are &quot;article&quot;, &quot;book&quot;, or &quot;inproceedings&quot;. [To be discussed]. In case this field is not present, &quot;article&quot; is assumed. <i> Optional. Type uniline. </i></p> <h3>URL</h3>
<p>Hyperlink to the abstract of the article. This should not point to the full version because this is specified by Eprint. Please also do not drop links to pubmed here because this would be redundant to PMID. <i> Optional. Type uniline. </i></p> <h3>Volume</h3>
<p>Journal volume. <i> Optional. Type uniline. </i></p> <h3>Year</h3>
<p>Year of publication. <i> Optional. Type uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2025, Dominique Dumont</dt> 

</dl>
