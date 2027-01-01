---
title: "ebook-meta(1)"
name: "ebook-meta"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebook-meta/"
description: "ebook-meta – ebook-meta"
---

<p>ebook-meta – ebook-meta</p> 
<pre>ebook-meta ebook_file [options]
</pre>
<p>Read/Write metadata from/to e-book files.</p>
<p>Supported formats for reading metadata: azw, azw1, azw3, azw4, cb7, cbc, cbr, cbz, chm, docx, epub, fb2, fbz, html, htmlz, imp, kepub, lit, lrf, lrx, mobi, odt, oebzip, opf, pdb, pdf, pml, pmlz, pobi, prc, rar, rb, rtf, snb, tpz, txt, txtz, updb, zip</p>
<p>Supported formats for writing metadata: azw, azw1, azw3, azw4, docx, epub, fb2, fbz, htmlz, kepub, lrf, mobi, odt, pdb, pdf, prc, rtf, tpz, txtz</p>
<p>Different file types support different kinds of metadata. If you try to set some metadata on a file type that does not support it, the metadata will be silently ignored.</p>
<p>Whenever you pass arguments to <b>ebook-meta</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--author-sort</b></dt> 
<dd>String to be used when sorting by author. If unspecified, and the author(s) are specified, it will be auto-generated from the author(s).</dd>
</dl><dl> 
<dt><b>--authors, -a</b></dt> 
<dd>Set the authors. Multiple authors should be separated by the &amp; character. Author names should be in the order Firstname Lastname.</dd>
</dl><dl> 
<dt><b>--book-producer, -k</b></dt> 
<dd>Set the book producer.</dd>
</dl><dl> 
<dt><b>--category</b></dt> 
<dd>Set the book category.</dd>
</dl><dl> 
<dt><b>--comments, -c</b></dt> 
<dd>Set the e-book description.</dd>
</dl><dl> 
<dt><b>--cover</b></dt> 
<dd>Set the cover to the specified file.</dd>
</dl><dl> 
<dt><b>--date, -d</b></dt> 
<dd>Set the published date.</dd>
</dl><dl> 
<dt><b>--disallow-rendered-cover</b></dt> 
<dd>For formats like EPUB that use a <b>&quot;</b>default cover<b>&quot;</b> of the first page rendered, disallow such default covers</dd>
</dl><dl> 
<dt><b>--from-opf</b></dt> 
<dd>Read metadata from the specified OPF file and use it to set metadata in the e-book. Metadata specified on the command line will override metadata read from the OPF file</dd>
</dl><dl> 
<dt><b>--get-cover</b></dt> 
<dd>Get the cover from the e-book and save it at as the specified file.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--identifier</b></dt> 
<dd>Set the identifiers for the book, can be specified multiple times. For example: <b>--identifier</b> uri:https://acme.com <b>--identifier</b> isbn:12345 To remove an identifier, specify no value, <b>--identifier</b> isbn: Note that for EPUB files, an identifier marked as the package identifier cannot be removed.</dd>
</dl><dl> 
<dt><b>--index, -i</b></dt> 
<dd>Set the index of the book in this series.</dd>
</dl><dl> 
<dt><b>--isbn</b></dt> 
<dd>Set the ISBN of the book.</dd>
</dl><dl> 
<dt><b>--language, -l</b></dt> 
<dd>Set the language.</dd>
</dl><dl> 
<dt><b>--lrf-bookid</b></dt> 
<dd>Set the BookID in LRF files</dd>
</dl><dl> 
<dt><b>--publisher, -p</b></dt> 
<dd>Set the e-book publisher.</dd>
</dl><dl> 
<dt><b>--rating, -r</b></dt> 
<dd>Set the rating. Should be a number between 1 and 5.</dd>
</dl><dl> 
<dt><b>--series, -s</b></dt> 
<dd>Set the series this e-book belongs to.</dd>
</dl><dl> 
<dt><b>--tags</b></dt> 
<dd>Set the tags for the book. Should be a comma separated list.</dd>
</dl><dl> 
<dt><b>--title, -t</b></dt> 
<dd>Set the title.</dd>
</dl><dl> 
<dt><b>--title-sort</b></dt> 
<dd>The version of the title to be used for sorting. If unspecified, and the title is specified, it will be auto-generated from the title.</dd>
</dl><dl> 
<dt><b>--to-opf</b></dt> 
<dd>Specify the name of an OPF file. The metadata will be written to the OPF file.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
