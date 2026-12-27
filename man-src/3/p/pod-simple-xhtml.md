---
title: "Pod::Simple::XHTML(3)"
name: "pod-simple-xhtml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-xhtml/"
description: "Pod::Simple::XHTML – format Pod as validating XHTML"
---

<p>Pod::Simple::XHTML -- format Pod as validating XHTML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Simple::XHTML;
  my $parser = Pod::Simple::XHTML-&gt;new();
  ...
  $parser-&gt;parse_file('path/to/file.pod');</code></pre><h2>DESCRIPTION</h2>
<p>This class is a formatter that takes Pod and renders it as XHTML validating HTML.</p>
<p>This is a subclass of Pod::Simple::Methody and inherits all its methods. The implementation is entirely different than Pod::Simple::HTML, but it largely preserves the same interface.</p> <h3>Minimal code</h3>
<pre>  use Pod::Simple::XHTML;
  my $psx = Pod::Simple::XHTML-&gt;new;
  $psx-&gt;output_string(\my $html);
  $psx-&gt;parse_file('path/to/Module/Name.pm');
  open my $out, '&gt;', 'out.html' or die &quot;Cannot open 'out.html': $!\n&quot;;
  print $out $html;
</pre>
<p>You can also control the character encoding and entities. For example, if you're sure that the POD is properly encoded (using the &quot;=encoding&quot; command), you can prevent high-bit characters from being encoded as HTML entities and declare the output character set as UTF-8 before parsing, like so:</p>

<pre>  $psx-&gt;html_charset('UTF-8');
use warnings;
  $psx-&gt;html_encode_chars(q{&amp;&lt;&gt;'&quot;});
</pre> <h2>METHODS</h2>
<p>Pod::Simple::XHTML offers a number of methods that modify the format of the HTML output. Call these after creating the parser object, but before the call to &quot;parse_file&quot;:</p>

<pre>  my $parser = Pod::PseudoPod::HTML-&gt;new();
  $parser-&gt;set_optional_param(&quot;value&quot;);
  $parser-&gt;parse_file($file);
</pre> <h3>perldoc_url_prefix</h3>
<p>In turning Foo::Bar into http://whatever/Foo%3a%3aBar, what to put before the &quot;Foo%3a%3aBar&quot;. The default value is &quot;https://metacpan.org/pod/&quot;.</p> <h3>perldoc_url_postfix</h3>
<p>What to put after &quot;Foo%3a%3aBar&quot; in the URL. This option is not set by default.</p> <h3>man_url_prefix</h3>
<p>In turning &quot;<b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5)&quot; into http://whatever/man/1/crontab, what to put before the &quot;1/crontab&quot;. The default value is &quot;http://man.he.net/man&quot;.</p> <h3>man_url_postfix</h3>
<p>What to put after &quot;1/crontab&quot; in the URL. This option is not set by default.</p> <h3>title_prefix, title_postfix</h3>
<p>What to put before and after the title in the head. The values should already be &amp;-escaped.</p> <h3>html_css</h3>
<pre>  $parser-&gt;html_css('path/to/style.css');
</pre>
<p>The URL or relative path of a CSS file to include. This option is not set by default.</p> <h3>html_javascript</h3>
<p>The URL or relative path of a JavaScript file to pull in. This option is not set by default.</p> <h3>html_doctype</h3>
<p>A document type tag for the file. This option is not set by default.</p> <h3>html_charset</h3>
<p>The character set to declare in the Content-Type meta tag created by default for &quot;html_header_tags&quot;. Note that this option will be ignored if the value of &quot;html_header_tags&quot; is changed. Defaults to &quot;ISO-8859-1&quot;.</p> <h3>html_header_tags</h3>
<p>Additional arbitrary HTML tags for the header of the document. The default value is just a content type header tag:</p>

<pre>  &lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;text/html; charset=ISO-8859-1&quot;&gt;
</pre>
<p>Add additional meta tags here, or blocks of inline CSS or JavaScript (wrapped in the appropriate tags).</p>
<p><i>html_encode_chars</i></p>
<p>A string containing all characters that should be encoded as HTML entities, specified using the regular expression character class syntax (what you find within brackets in regular expressions). This value will be passed as the second argument to the &quot;encode_entities&quot; function of HTML::Entities. If HTML::Entities is not installed, then any characters other than &quot;&amp;&lt;&quot;&quot;'&gt; will be encoded numerically.</p> <h3>html_h_level</h3>
<p>This is the level of HTML &quot;Hn&quot; element to which a Pod &quot;head1&quot; corresponds. For example, if &quot;html_h_level&quot; is set to 2, a head1 will produce an H2, a head2 will produce an H3, and so on.</p> <h3>default_title</h3>
<p>Set a default title for the page if no title can be determined from the content. The value of this string should already be &amp;-escaped.</p> <h3>force_title</h3>
<p>Force a title for the page (don't try to determine it from the content). The value of this string should already be &amp;-escaped.</p> <h3>html_header, html_footer</h3>
<p>Set the HTML output at the beginning and end of each file. The default header includes a title, a doctype tag (if &quot;html_doctype&quot; is set), a content tag (customized by &quot;html_header_tags&quot;), a tag for a CSS file (if &quot;html_css&quot; is set), and a tag for a Javascript file (if &quot;html_javascript&quot; is set). The default footer simply closes the &quot;html&quot; and &quot;body&quot; tags.</p>
<p>The options listed above customize parts of the default header, but setting &quot;html_header&quot; or &quot;html_footer&quot; completely overrides the built-in header or footer. These may be useful if you want to use template tags instead of literal HTML headers and footers or are integrating converted POD pages in a larger website.</p>
<p>If you want no headers or footers output in the HTML, set these options to the empty string.</p> <h3>index</h3>
<p>Whether to add a table-of-contents at the top of each page (called an index for the sake of tradition).</p> <h3>anchor_items</h3>
<p>Whether to anchor every definition &quot;=item&quot; directive. This needs to be enabled if you want to be able to link to specific &quot;=item&quot; directives, which are output as &quot;&lt;dt&gt;&quot; elements. Disabled by default.</p> <h3>backlink</h3>
<p>Whether to turn every =head1 directive into a link pointing to the top of the page (specifically, the opening body tag).</p> <h2>SUBCLASSING</h2>
<p>If the standard options aren't enough, you may want to subclass Pod::Simple::XHMTL. These are the most likely candidates for methods you'll want to override when subclassing.</p> <h3>handle_text</h3>
<p>This method handles the body of text within any element: it's the body of a paragraph, or everything between a &quot;=begin&quot; tag and the corresponding &quot;=end&quot; tag, or the text within an L entity, etc. You would want to override this if you are adding a custom element type that does more than just display formatted text. Perhaps adding a way to generate HTML tables from an extended version of POD.</p>
<p>So, let's say you want to add a custom element called 'foo'. In your subclass's &quot;new&quot; method, after calling &quot;SUPER::new&quot; you'd call:</p>

<pre>  $new-&gt;accept_targets_as_text( 'foo' );
</pre>
<p>Then override the &quot;start_for&quot; method in the subclass to check for when &quot;$flags-&gt;{'target'}&quot; is equal to 'foo' and set a flag that marks that you're in a foo block (maybe &quot;$self-&gt;{'in_foo'} = 1&quot;). Then override the &quot;handle_text&quot; method to check for the flag, and pass $text to your custom subroutine to construct the HTML output for 'foo' elements, something like:</p>

<pre>  sub handle_text {
      my ($self, $text) = @_;
      if ($self-&gt;{'in_foo'}) {
          $self-&gt;{'scratch'} .= build_foo_html($text);
          return;
      }
      $self-&gt;SUPER::handle_text($text);
  }
</pre> <h3>handle_code</h3>
<p>This method handles the body of text that is marked up to be code. You might for instance override this to plug in a syntax highlighter. The base implementation just escapes the text.</p>
<p>The callback methods &quot;start_code&quot; and &quot;end_code&quot; emits the &quot;code&quot; tags before and after &quot;handle_code&quot; is invoked, so you might want to override these together with &quot;handle_code&quot; if this wrapping isn't suitable.</p>
<p>Note that the code might be broken into multiple segments if there are nested formatting codes inside a &quot;C&lt;...&gt;&quot; sequence. In between the calls to &quot;handle_code&quot; other markup tags might have been emitted in that case. The same is true for verbatim sections if the &quot;codes_in_verbatim&quot; option is turned on.</p> <h3>accept_targets_as_html</h3>
<p>This method behaves like &quot;accept_targets_as_text&quot;, but also marks the region as one whose content should be emitted literally, without HTML entity escaping or wrapping in a &quot;div&quot; element.</p> <h3>resolve_pod_page_link</h3>
<pre>  my $url = $pod-&gt;resolve_pod_page_link('Net::Ping', 'INSTALL');
  my $url = $pod-&gt;resolve_pod_page_link('perlpodspec');
  my $url = $pod-&gt;resolve_pod_page_link(undef, 'SYNOPSIS');
</pre>
<p>Resolves a POD link target (typically a module or POD file name) and section name to a URL. The resulting link will be returned for the above examples as:</p>

<pre>  https://metacpan.org/pod/Net::Ping#INSTALL
  https://metacpan.org/pod/perlpodspec
  #SYNOPSIS
</pre>
<p>Note that when there is only a section argument the URL will simply be a link to a section in the current document.</p> <h3>resolve_man_page_link</h3>
<pre>  my $url = $pod-&gt;resolve_man_page_link('crontab(5)', 'EXAMPLE CRON FILE');
  my $url = $pod-&gt;resolve_man_page_link('crontab');
</pre>
<p>Resolves a man page link target and numeric section to a URL. The resulting link will be returned for the above examples as:</p>

<pre>    http://man.he.net/man5/crontab
    http://man.he.net/man1/crontab
</pre>
<p>Note that the first argument is required. The section number will be parsed from it, and if it's missing will default to 1. The second argument is currently ignored, as man.he.net &lt;http://man.he.net&gt; does not currently include linkable IDs or anchor names in its pages. Subclass to link to a different man page HTTP server.</p> <h3>idify</h3>
<pre>  my $id   = $pod-&gt;idify($text);
  my $hash = $pod-&gt;idify($text, 1);
</pre>
<p>This method turns an arbitrary string into a valid XHTML ID attribute value. The rules enforced, following &lt;http://webdesign.about.com/od/htmltags/a/aa031707.htm&gt;, are:</p>
<ul> <li>The id must start with a letter (a-z or A-Z)</li> <li>All subsequent characters can be letters, numbers (0-9), hyphens (-), underscores (_), colons (:), and periods (.).</li> <li>The final character can't be a hyphen, colon, or period. URLs ending with these characters, while allowed by XHTML, can be awkward to extract from plain text.</li> <li>Each id must be unique within the document.</li>
</ul>
<p>In addition, the returned value will be unique within the context of the Pod::Simple::XHTML object unless a second argument is passed a true value. ID attributes should always be unique within a single XHTML document, but pass the true value if you are creating not an ID but a URL hash to point to an ID (i.e., if you need to put the &quot;#foo&quot; in &quot;&lt;a href=&quot;#foo&quot;&gt;foo&lt;/a&gt;&quot;.</p> <h3>batch_mode_page_object_init</h3>
<pre>  $pod-&gt;batch_mode_page_object_init($batchconvobj, $module, $infile, $outfile, $depth);
</pre>
<p>Called by Pod::Simple::HTMLBatch so that the class has a chance to initialize the converter. Internally it sets the &quot;batch_mode&quot; property to true and sets batch_mode_current_level(), but Pod::Simple::XHTML does not currently use those features. Subclasses might, though.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::Text, Pod::Spell</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2003-2005 Allison Randal.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Hurricane Electric &lt;http://he.net/&gt; for permission to use its Linux man pages online &lt;http://man.he.net/&gt; site for man page links.</p>
<p>Thanks to search.cpan.org &lt;http://search.cpan.org/&gt; for permission to use the site for Perl module links.</p> <h2>AUTHOR</h2>
<p>Pod::Simpele::XHTML was created by Allison Randal &lt;allison@perl.org&gt;.</p>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
