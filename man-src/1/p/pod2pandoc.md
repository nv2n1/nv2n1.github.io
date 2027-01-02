---
title: "pod2pandoc(1)"
name: "pod2pandoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2pandoc/"
description: "pod2pandoc – convert Pod to Pandoc document model"
---

<p>pod2pandoc – convert Pod to Pandoc document model</p> <h2>SYNOPSIS</h2>
<pre><code>  pod2pandoc [OPTIONS] {INPUT} [ [ -- ] PANDOC_ARGUMENTS ]
  pod2pandoc Module.pm -o Module.pdf
  pod2pandoc script.pl -t markdown
  pod2pandoc Module::Name -o Module-Name.html
  pod2pandoc lib/ wiki/ --ext .md --wiki --index Home -t markdown_github
  pod2pandoc lib/ docs/ --standalone</code></pre><h2>DESCRIPTION</h2>
<p>pod2pandoc converts &quot;Plain Old Documentation&quot; format (aka Pod, see perlpod) to the Pandoc &lt;http://pandoc.org/&gt; document model for further processing to other document formats (HTML, Markdown, LaTeX, PDF, EPUB, docx, ODT, man...).</p>
<p>By default or with input &quot;-&quot; a document is read from STDIN. Multiple input files are combined to one document and listed in document metadata field &quot;file&quot;. The result is printed in JSON format or passed to Pandoc if additional options such as &quot;-t&quot; or &quot;-o&quot; are given.</p>
<p>To process a whole directory of &quot;.pm&quot; and/or &quot;.pod&quot; files, specify an input directory as first input and an optional output directory as second.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help|-h|-?</dt> 
<dd>Print out usage information and exit.</dd> 
<dt>--parse FORMATS</dt> 
<dd>Parse and include data sections. Use &quot;*&quot; for all.</dd> 
<dt>--podurl URL</dt> 
<dd>Base URL to Perl modules. Default: &quot;https://metacpan.org/pod/&quot;. A false value such as 0 or &quot;&quot; will disable linking to external modules.</dd> 
<dt>--ext EXT</dt> 
<dd>Output file extension when processing a directory. Default: &quot;html&quot;.</dd> 
<dt>--index NAME</dt> 
<dd>Index file (e.g. &quot;index.html&quot;) name when processing a directory. Can be disabled with 0.</dd> 
<dt>--name</dt> 
<dd>Include &quot;NAME&quot; section which is removed by default.</dd> 
<dt>--wiki</dt> 
<dd>Create wikilinks when processing a directory.</dd> 
<dt>--update</dt> 
<dd>Only process when input file is newer then output file.</dd> 
<dt>--default-meta FILE</dt> 
<dd>Read default metadata from given file.</dd> 
<dt>--quiet</dt> 
<dd>Don't emit warnings and status information.</dd> 
<dt>...</dt> 
<dd>Additional options are passed through to pandoc executable.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This script is part of Pod::Pandoc and implemented in App::pod2pandoc. Together with Pandoc document converter it can be used as customizable replacement for specialized Pod converter scripts such as pod2html, pod2projdocs, pod2man, pod2readme, pod2usage, pod2latex, pod2markdown, pod2text, and pod2projdocs.</p>
