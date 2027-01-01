---
title: "Pod::Markdown(3)"
name: "pod-markdown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-markdown/"
description: "Pod::Markdown – Convert POD to Markdown"
---

<p>Pod::Markdown – Convert POD to Markdown</p> <h2>VERSION</h2>
<p>version 3.400</p> <h2>SYNOPSIS</h2>
<pre><code>  # Pod::Simple API is supported.
  # Command line usage: Parse a pod file and print to STDOUT:
  # $ perl -MPod::Markdown -e 'Pod::Markdown-&gt;new-&gt;filter(@ARGV)' path/to/POD/file &gt; README.md
  # Work with strings:
  my $markdown;
  my $parser = Pod::Markdown-&gt;new;
  $parser-&gt;output_string(\$markdown);
  $parser-&gt;parse_string_document($pod_string);
  # See Pod::Simple docs for more.</code></pre><h2>DESCRIPTION</h2>
<p>This module uses Pod::Simple to convert POD to Markdown.</p>
<p>Literal characters in Pod that are special in Markdown (like *asterisks*) are backslash-escaped when appropriate.</p>
<p>By default &quot;markdown&quot; and &quot;html&quot; formatted regions are accepted. Regions of &quot;markdown&quot; will be passed through unchanged. Regions of &quot;html&quot; will be placed inside a &quot;&lt;div&gt;&quot; tag so that markdown characters won't be processed. Regions of &quot;:markdown&quot; or &quot;:html&quot; will be processed as POD and included. To change which regions are accepted use the Pod::Simple API:</p>

<pre>  my $parser = Pod::Markdown-&gt;new;
  $parser-&gt;unaccept_targets(qw( markdown html ));
</pre> <h3>A note on encoding and escaping</h3>
<p>The common Pod::Simple API returns a character string. If you want Pod::Markdown to return encoded octets, there are two attributes to assist: &quot;match_encoding&quot; and &quot;output_encoding&quot;.</p>
<p>When an output encoding is requested any characters that are not valid for that encoding will be escaped as HTML entities.</p>
<p>This is not 100% safe, however.</p>
<p>Markdown escapes all ampersands inside of code spans, so escaping a character as an HTML entity inside of a code span will not be correct. However, with pod's &quot;S&quot; and &quot;E&quot; sequences it is possible to end up with high-bit characters inside of code spans.</p>
<p>So, while &quot;output_encoding =&gt; 'ascii'&quot; can work, it is not recommended. For these reasons (and more), &quot;UTF-8&quot; is the default, fallback encoding (when one is required).</p>
<p>If you prefer HTML entities over literal characters you can use &quot;html_encode_chars&quot; which will only operate outside of code spans (where it is safe).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  Pod::Markdown-&gt;new(%options);
</pre>
<p>The constructor accepts the following named arguments:</p>
<ul> <li>&quot;local_module_url_prefix&quot; <p>Alters the perldoc urls that are created from &quot;L&lt;&gt;&quot; codes when the module is a &quot;local&quot; module (&quot;Local::*&quot; or &quot;Foo_Corp::*&quot; (see perlmodlib)).</p> <p>The default is to use &quot;perldoc_url_prefix&quot;.</p> </li> <li>&quot;local_module_re&quot; <p>Alternate regular expression for determining &quot;local&quot; modules. Default is &quot;our $LOCAL_MODULE_RE = qr/^(Local::|\w*?_\w*)/&quot;.</p> </li> <li>&quot;man_url_prefix&quot; <p>Alters the man page urls that are created from &quot;L&lt;&gt;&quot; codes.</p> <p>The default is &quot;http://man.he.net/man&quot;.</p> </li> <li>&quot;perldoc_url_prefix&quot; <p>Alters the perldoc urls that are created from &quot;L&lt;&gt;&quot; codes. Can be:</p> </li>
</ul> <ul> <li>&quot;metacpan&quot; (shortcut for &quot;https://metacpan.org/pod/&quot;)</li> <li>&quot;sco&quot; (shortcut for &quot;http://search.cpan.org/perldoc?&quot;)</li> <li>any url</li>
</ul> <p>The default is &quot;metacpan&quot;.</p>

<pre>    Pod::Markdown-&gt;new(perldoc_url_prefix =&gt; 'http://localhost/perl/pod');
</pre> <dl> 
<dt>•</dt> 
<dd>&quot;perldoc_fragment_format&quot; <p>Alters the format of the url fragment for any &quot;L&lt;&gt;&quot; links that point to a section of an external document (&quot;&quot;section&quot; in name&quot;). The default will be chosen according to the destination &quot;perldoc_url_prefix&quot;. Alternatively you can specify one of the following:</p> </dd>
</dl> <ul> <li>&quot;metacpan&quot;</li> <li>&quot;sco&quot;</li> <li>&quot;pod_simple_xhtml&quot;</li> <li>&quot;pod_simple_html&quot;</li> <li>A code ref</li>
</ul> <p>The code ref can expect to receive two arguments: the parser object ($self) and the section text. For convenience the topic variable ($_) is also set to the section text:</p>

<pre>  perldoc_fragment_format =&gt; sub { s/\W+/-/g; }
</pre> <ul> <li>&quot;markdown_fragment_format&quot; <p>Alters the format of the url fragment for any &quot;L&lt;&gt;&quot; links that point to an internal section of this document (&quot;section&quot;).</p> <p>Unfortunately the format of the id attributes produced by whatever system translates the markdown into html is unknown at the time the markdown is generated so we do some simple clean up.</p> <p><b>Note:</b> &quot;markdown_fragment_format&quot; and &quot;perldoc_fragment_format&quot; accept the same values: a (shortcut to a) method name or a code ref.</p> </li> <li>&quot;include_meta_tags&quot; <p>Specifies whether or not to print author/title meta tags at the top of the document. Default is false.</p> </li> <li>&quot;escape_url&quot; <p>Specifies whether or not to escape URLs. Default is true. It is not recommended to turn this off with an empty local_module_url_prefix, as the resulting local module URLs can be confused with IPv6 addresses by web browsers.</p> </li>
</ul> <h3>html_encode_chars</h3>
<p>A string of characters to encode as html entities (using &quot;encode_entities&quot; in HTML::Entities if available, falling back to numeric entities if not).</p>
<p>Possible values:</p>
<ul> <li>A value of 1 will use the default set of characters from HTML::Entities (control chars, high-bit chars, and &quot;&lt;&amp;&gt;&quot;'&quot;).</li> <li>A false value will disable.</li> <li>Any other value is used as a string of characters (like a regular expression character class).</li>
</ul>
<p>By default this is disabled and literal characters will be in the output stream. If you specify a desired &quot;output_encoding&quot; any characters not valid for that encoding will be HTML entity encoded.</p>
<p><b>Note</b> that Markdown requires ampersands (&quot;&amp;&quot;) and left angle brackets (&quot;&lt;&quot;) to be entity-encoded if they could otherwise be interpreted as html entities. If this attribute is configured to encode those characters, they will always be encoded. If not, the module will make an effort to only encode the ones required, so there will be less html noise in the output.</p> <h3>match_encoding</h3>
<p>Boolean: If true, use the &quot;=encoding&quot; of the input pod as the encoding for the output.</p>
<p>If no encoding is specified, Pod::Simple will guess the encoding if it sees a high-bit character.</p>
<p>If no encoding is guessed (or the specified encoding is unusable), &quot;output_encoding&quot; will be used if it was specified. Otherwise &quot;UTF-8&quot; will be used.</p>
<p>This attribute is not recommended but is provided for consistency with other pod converters.</p>
<p>Defaults to false.</p> <h3>output_encoding</h3>
<p>The encoding to use when writing to the output file handle.</p>
<p>If neither this nor &quot;match_encoding&quot; are specified, a character string will be returned in whatever Pod::Simple output method you specified.</p> <h3>local_module_re</h3>
<p>Returns the regular expression used to determine local modules.</p> <h3>local_module_url_prefix</h3>
<p>Returns the url prefix in use for local modules.</p> <h3>man_url_prefix</h3>
<p>Returns the url prefix in use for man pages.</p> <h3>perldoc_url_prefix</h3>
<p>Returns the url prefix in use (after resolving shortcuts to urls).</p> <h3>perldoc_fragment_format</h3>
<p>Returns the coderef or format name used to format a url fragment to a section in an external document.</p> <h3>markdown_fragment_format</h3>
<p>Returns the coderef or format name used to format a url fragment to an internal section in this document.</p> <h3>include_meta_tags</h3>
<p>Returns the boolean value indicating whether or not meta tags will be printed.</p> <h3>escape_url</h3>
<p>Returns the boolean value indicating whether or not URLs should be escaped.</p> <h3>format_man_url</h3>
<p>Used internally to create a url (using &quot;man_url_prefix&quot;) from a string like <a href="/docs/linux/man/1-man/">man</a>(1).</p> <h3>format_perldoc_url</h3>
<pre>    # With $name and section being the two parts of L&lt;name/section&gt;.
    my $url = $parser-&gt;format_perldoc_url($name, $section);
</pre>
<p>Used internally to create a url from the name (of a module or script) and a possible section (heading).</p>
<p>The format of the url fragment (when pointing to a section in a document) varies depending on the destination url so &quot;perldoc_fragment_format&quot; is used (which can be customized).</p>
<p>If the module name portion of the link is blank then the section is treated as an internal fragment link (to a section of the generated markdown document) and &quot;markdown_fragment_format&quot; is used (which can be customized).</p> <h3>format_fragment_markdown</h3>
<p>Format url fragment for an internal link by replacing non-word characters with dashes.</p> <h3>format_fragment_pod_simple_xhtml</h3>
<p>Format url fragment like &quot;idify&quot; in Pod::Simple::XHTML.</p> <h3>format_fragment_pod_simple_html</h3>
<p>Format url fragment like &quot;section_name_tidy&quot; in Pod::Simple::HTML.</p> <h3>format_fragment_metacpan</h3>
<p>Format fragment for metacpan.org (uses &quot;format_fragment_pod_simple_xhtml&quot;).</p> <h3>format_fragment_sco</h3>
<p>Format fragment for search.cpan.org (uses &quot;format_fragment_pod_simple_html&quot;).</p> <h3>is_local_module</h3>
<p>Uses &quot;local_module_re&quot; to determine if passed module is a &quot;local&quot; module.</p> <h2>SEE ALSO</h2>
<ul> <li>pod2markdown - script included for command line usage</li> <li>Pod::Simple - Super class that handles Pod parsing</li> <li>perlpod - For writing POD</li> <li>perlpodspec - For parsing POD</li> <li>&lt;http://daringfireball.net/projects/markdown/syntax&gt; - Markdown spec</li>
</ul> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Pod::Markdown
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<dl> 
<dt>•</dt> 
<dd>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Pod-Markdown&gt;</p> </dd>
</dl> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-pod-markdown at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Pod-Markdown&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>&lt;https://github.com/rwstauner/Pod-Markdown&gt;</p>

<pre>  git clone https://github.com/rwstauner/Pod-Markdown.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Marcel Gruenauer &lt;marcel@cpan.org&gt;</li> <li>Victor Moral &lt;victor@taquiones.net&gt;</li> <li>Ryan C. Thompson &lt;rct at thompsonclan d0t org&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Randy Stauner &lt;rwstauner@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Aristotle Pagaltzis &lt;aristotle@cpan.org&gt;</li> <li>Cindy Wang (CindyLinz) &lt;cindylinz@gmail.com&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Johannes Schauer Marin Rodrigues &lt;josch@mister-muffin.de&gt;</li> <li>Mike Covington &lt;mfcovington@gmail.com&gt;</li> <li>motemen &lt;motemen@cpan.org&gt;</li> <li>moznion &lt;moznion@cpan.org&gt;</li> <li>Peter Vereshagin &lt;veresc@cpan.org&gt;</li> <li>Ryan C. Thompson &lt;rthompson@cpan.org&gt;</li> <li>Yasutaka ATARASHI &lt;yakex@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
