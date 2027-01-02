---
title: "Pod::Simple::Pandoc(3)"
name: "pod-simple-pandoc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-pandoc/"
description: "Pod::Simple::Pandoc – convert Pod to Pandoc document model"
---

<p>Pod::Simple::Pandoc – convert Pod to Pandoc document model</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Simple::Pandoc;
  my $parser = Pod::Simple::Pandoc-&gt;new( %options );
  my $doc    = $parser-&gt;parse_file( $filename );
  # result is a Pandoc::Document object
  my $json = $doc-&gt;to_json;
  my $markdown = $doc-&gt;to_pandoc( -t =&gt; 'markdown' );
  $doc-&gt;to_pandoc(qw( -o doc.html --standalone ));</code></pre><h2>DESCRIPTION</h2>
<p>This module converts Pod format (perlpod) to the document model used by Pandoc &lt;http://pandoc.org/&gt;. The result can be accessed with methods of Pandoc::Elements and further processed with Pandoc to convert it to other document formats (HTML, Markdown, LaTeX, PDF, EPUB, docx, ODT, man...).</p>
<p>See pod2pandoc and App::pod2pandoc for a command line script and a simplified API to this module.</p> <h2>OPTIONS</h2>
<dl> 
<dt>parse</dt> 
<dd>Parse Pod data sections with Pandoc and merge them into the document instead of passing them as &quot;RawBlock&quot;. Use &quot;*&quot; to parse all formats supported by pandoc as input format. Expects an array reference otherwise.</dd> 
<dt>podurl</dt> 
<dd>Base URL to link Perl module names to. Set to &lt;https://metacpan.org/pod/&gt; by default. A false value disables linking external modules and wraps module names in &quot;Span&quot; elements instead. All module names are marked up with class &quot;perl-module&quot;.</dd>
</dl> <h2>METHODS</h2> <h3>parse_file( $filename | *INPUT )</h3>
<p>Reads Pod from file or filehandle and convert it to a Pandoc::Document. The filename is put into document metadata field &quot;file&quot; and the module name. The NAME section, if given, is additionally split into metadata fields &quot;title&quot; and &quot;subtitle&quot;.</p> <h3>parse_module( $module )</h3>
<p>Reads Pod from a module given by name such as &quot;Pod::Pandoc&quot; or by URL.</p> <h3>parse_string( $string )</h3>
<p>Reads Pod from string and convert it to a Pandoc::Document. Also sets metadata fields &quot;title&quot; and &quot;subtitle&quot;.</p> <h3>parse_dir( $directory )</h3>
<p>Recursively looks for &quot;.pm&quot; and &quot;.pod&quot; files in a given directory and parses them. Returns a hash reference with filenames mapped to Pandoc::Document objects. Each document is enriched with metadata fields &quot;base&quot; (relative path from each file to the base directory) in addition to &quot;file&quot;, &quot;title&quot;, and &quot;subtitle&quot;.</p> <h3>parse_modules( $directory, [ quiet =&gt; 0|1 ] )</h3>
<p>Same as method &quot;parse_dir&quot; but returns a Pod::Simple::Pandoc::Modules instance that maps module names to Pandoc::Document instances. The source directory can also be specified with option &quot;source&quot;. Option &quot;quiet&quot; disables warnings for skipped files.</p> <h3>parse_and_merge( @files_or_modules )</h3>
<p>Reads Pod from files or modules given by name and merges them into one Pandoc::Document by concatenation.</p> <h2>MAPPING</h2>
<p>Pod elements are mapped to Pandoc elements as following:</p> <h3>Formatting codes</h3>
<p>Formatting codes for <i>italic text</i> (&quot;I&lt;...&gt;&quot;), <b>bold text</b> (&quot;B&lt;...&gt;&quot;), and &quot;code&quot; (&quot;C&lt;...&gt;&quot;) are mapped to Emphasized text (&quot;Emph&quot;), strongly emphasized text (&quot;Strong&quot;), and inline code (&quot;Code&quot;). Formatting code for <i>filenames</i> (&quot;F&lt;...&gt;&quot;) are mapped to inline code with class &quot;filename&quot; (&quot;`...`{.filename}&quot; in Pandoc Markdown). Formatting codes inside code and filenames (e.g. &quot;code with <b>bold</b>&quot; or <i>&lt;http://example.org/&gt;</i> as filename) are stripped to unformatted code. Character escapes (&quot;E&lt;...&gt;&quot;) and &quot;S&lt;...&gt;&quot; are directly mapped to Unicode characters. The special formatting code &quot;X&lt;...&gt;&quot; is ignored.</p> <h3>Links</h3>
<p>Some examples of links of different kinds:</p>
<p>&lt;http://example.org/&gt;</p>
<p>pod2pandoc</p>
<p>&quot;OPTIONS&quot; in pod2pandoc</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>&quot;ENVIRONMENT&quot; in <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5)</p>
<p>hell itself!</p>
<p>Link text can contain formatting codes:</p>
<p>the &quot;pod2pandoc&quot; script</p>
<p>&quot;MAPPING&quot;</p>
<p>mapping from PoD to Pandoc</p> <h3>Titles <i>may contain formatting </i><i>&quot;codes&quot;</i><i></i>!</h3> <h3>Lists</h3>
<dl> 
<dt>1.</dt> 
<dd>Numbered lists are</dd> 
<dt>2.</dt> 
<dd>converted to &quot;NumberedList&quot; and</dd>
</dl> <ul> <li>Bulleted lists are</li> <li>converted to <p>&quot;BulletList&quot;</p> </li>
</ul> 
<dl> 
<dt>Definition</dt> 
 
<dt>Lists</dt> 
 
<dt>are</dt> 
<dd><i>also</i> supported.</dd>
</dl> <h3>=over/=back</h3>
<p>An &quot;=over&quot;...&quot;=back&quot; region containing no &quot;=item&quot; is mapped to &quot;BlockQuote&quot;.</p> <h3>Verbatim sections</h3>
<pre>  verbatim sections are mapped
    to code blocks
</pre> <h3>Data sections</h3>
<p>Data sections are passed as &quot;RawBlock&quot;. &quot;HTML&quot;, &quot;LaTeX&quot;, &quot;TeX&quot;, and &quot;tex&quot; are recognized as alias for &quot;html&quot; and &quot;tex&quot;.</p>
<p>Option &quot;parse&quot; can be used to parse data sections with pandoc executable and merge them into the result document.</p> <h2>SEE ALSO</h2>
<p>This module is based on Pod::Simple (Pod::Simple::SimpleTree). It makes obsolete several specialized &quot;Pod::Simple::...&quot; modules such as Pod::Simple::HTML, Pod::Simple::XHTML, Pod::Simple::LaTeX, Pod::Simple::RTF Pod::Simple::Text, Pod::Simple::Wiki, Pod::WordML, Pod::Perldoc::ToToc etc.</p>
