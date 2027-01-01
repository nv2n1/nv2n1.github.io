---
title: "HTML::WikiConverter(3)"
name: "html-wikiconverter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-wikiconverter/"
description: "HTML::WikiConverter – Convert HTML to wiki markup"
---

<p>HTML::WikiConverter – Convert HTML to wiki markup</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::WikiConverter;
  my $wc = new HTML::WikiConverter( dialect =&gt; 'MediaWiki' );
  print $wc-&gt;html2wiki( html =&gt; '&lt;b&gt;text&lt;/b&gt;' ), "\n\n";
  # A more complete example
  my $html = qq(
    &lt;p&gt;&lt;i&gt;Italic&lt;/i&gt;, &lt;b&gt;bold&lt;/b&gt;, &lt;span style="font-weight:bold"&gt;also bold&lt;/span&gt;, etc.&lt;/p&gt;
  );
  my @dialects = HTML::WikiConverter-&gt;available_dialects;
  foreach my $dialect ( @dialects ) {
    my $wc = new HTML::WikiConverter( dialect =&gt; $dialect );
    my $wiki = $wc-&gt;html2wiki( html =&gt; $html );
    printf "The %s dialect gives:\n\n%s\n\n", $dialect, $wiki;
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::WikiConverter&quot; is an HTML to wiki converter. It can convert HTML source into a variety of wiki markups, called wiki &quot;dialects&quot;. The following dialects are supported:</p>

<pre>  DokuWiki
  Kwiki
  MediaWiki
  MoinMoin
  Oddmuse
  PbWiki
  PhpWiki
  PmWiki
  SlipSlap
  TikiWiki
  UseMod
  WakkaWiki
  WikkaWiki
</pre>
<p>Note that while dialects usually produce satisfactory wiki markup, not all features of all dialects are supported. Consult individual dialects' documentation for details of supported features. Suggestions for improvements, especially in the form of patches, are very much appreciated.</p>
<p>Since version 0.50 all dialects were separated out from HTML:WikiConverter. Please install the independent dialect packages as needed.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $wc = new HTML::WikiConverter( dialect =&gt; $dialect, %attrs );
</pre>
<p>Returns a converter for the specified wiki dialect. Croaks if $dialect is not provided or its dialect module is not installed on your system. Additional attributes may be specified in %attrs; see &quot;ATTRIBUTES&quot; for a complete list.</p> <h3>html2wiki</h3>
<pre>  $wiki = $wc-&gt;html2wiki( $html, %attrs );
  $wiki = $wc-&gt;html2wiki( html =&gt; $html, %attrs );
  $wiki = $wc-&gt;html2wiki( file =&gt; $file, %attrs );
  $wiki = $wc-&gt;html2wiki( uri =&gt; $uri, %attrs );
</pre>
<p>Converts HTML source to wiki markup for the current dialect. Accepts either an HTML string $html, an file $file, or a URI &lt;$uri&gt; to read from.</p>
<p>Attributes assigned in %attrs (see &quot;ATTRIBUTES&quot;) will augment or override previously assigned attributes for the duration of the &quot;html2wiki()&quot; call.</p> <h3>elem_search_lineage</h3>
<pre>  my $ancestor = $wc-&gt;elem_search_lineage( $node, \%rules );
</pre>
<p>Searches the lineage of $node and returns the first ancestor node that has rules matching those specified in %rules, or &quot;undef&quot; if no matching node is found.</p>
<p>For example, to find out whether $node has an ancestor with rules matching &quot;{ block =&gt;1 }&quot;, one could use:</p>

<pre>  if( $wc-&gt;elem_search_lineage( $node, { block =&gt; 1 } ) ) {
    # do something
  }
</pre> <h3>given_html</h3>
<pre>  my $html = $wc-&gt;given_html;
</pre>
<p>Returns the HTML passed to or fetched (ie, from a file or URI) by the last &quot;html2wiki()&quot; method call. Useful for debugging.</p> <h3>parsed_html</h3>
<pre>  my $parsed_html = $wc-&gt;parsed_html;
</pre>
<p>Returns a string containing the post-processed HTML from the last &quot;html2wiki&quot; call. Post-processing includes parsing by HTML::TreeBuilder, CSS normalization by HTML::WikiConverter::Normalizer, and calls to the &quot;preprocess&quot; and &quot;preprocess_tree&quot; dialect methods.</p> <h3>available_dialects</h3>
<pre>  my @dialects = HTML::WikiConverter-&gt;available_dialects;
</pre>
<p>Returns a list of all available dialects by searching the directories in @INC for &quot;HTML::WikiConverter::&quot; modules.</p> <h3>rules_for_tag</h3>
<pre>  my $rules = $wc-&gt;rules_for_tag( $tag );
</pre>
<p>Returns the rules that will be used for converting elements of the given tag. Follows &quot;alias&quot; references. Note that the rules used for a particular tag may depend on the current set of attributes being used.</p> <h2>ATTRIBUTES</h2>
<p>You may configure &quot;HTML::WikiConverter&quot; using a number of attributes. These may be passed as arguments to the &quot;new&quot; constructor, or can be called as object methods on an H::WC object.</p>
<p>Some dialects allow other attributes in addition to those below, and may override the attributes' default values. Consult the dialect's documentation for details.</p> <h3>base_uri</h3>
<p>URI to use for converting relative URIs to absolute ones. This effectively ensures that the &quot;src&quot; and &quot;href&quot; attributes of image and anchor tags, respectively, are absolute before converting the HTML to wiki markup, which is necessary for wiki dialects that handle internal and external links separately. Relative URIs are only converted to absolute ones if the &quot;base_uri&quot; argument is present. Defaults to &quot;undef&quot;.</p> <h3>dialect</h3>
<p>(Required) Dialect to use for converting HTML into wiki markup. See the &quot;DESCRIPTION&quot; section above for a list of dialects. &quot;new()&quot; will fail if the dialect given is not installed on your system. Use &quot;available_dialects()&quot; to list installed dialects.</p> <h3>encoding</h3>
<p>Specifies the encoding used by the HTML to be converted. Also determines the encoding of the wiki markup returned by the &quot;html2wiki&quot; method. Defaults to &quot;utf8&quot;.</p> <h3>escape_entities</h3>
<p>Passing &quot;escape_entities&quot; a true value uses HTML::Entities to encode potentially unsafe '&lt;', '&gt;', and '&amp;' characters. Defaults to true.</p> <h3>p_strict</h3>
<p>Boolean indicating whether HTML::TreeBuilder will use strict handling of paragraph tags when parsing HTML input. (This corresponds to the &quot;p_strict&quot; method in the HTML::TreeBuilder module.) Enabled by default.</p> <h3>passthrough_naked_tags</h3>
<p>Boolean indicating whether tags with no attributes (&quot;naked&quot; tags) should be removed and replaced with their content. By default, this only applies to non-semantic tags such as &lt;span&gt;, &lt;div&gt;, etc., but does not apply to semantic tags such as &lt;strong&gt;, &lt;address&gt;, etc. To override this behavior and specify the tags that should be considered for passthrough, provide this attribute with a reference to an array of tag names. Defaults to false, but you'll probably want to enable it.</p> <h3>preprocess</h3>
<p>Code reference that gets invoked after HTML is parsed but before it is converted into wiki markup. The callback is passed two arguments: the &quot;HTML::WikiConverter&quot; object and a HTML::Element pointing to the root node of the HTML tree created by HTML::TreeBuilder.</p> <h3>slurp</h3>
<p>Boolean that, if enabled, bypasses &quot;HTML::Parser&quot;'s incremental parsing (thus <i>slurping</i> the file in all at once) of files when reading HTML files. If File::Slurp is installed, its &quot;read_file()&quot; function will be used to perform slurping; otherwise, a common Perl idiom will be used for slurping instead. This option is only used if you call &quot;html2wiki()&quot; with the &quot;file&quot; argument.</p> <h3>strip_empty_tags</h3>
<p>Strips elements containing no content (unless those elements legitimately contain no content, such as is the case for &quot;br&quot; and &quot;img&quot; tags, for example). Defaults to false.</p> <h3>strip_tags</h3>
<p>A reference to an array of tags to be removed from the HTML input prior to conversion to wiki markup. Tag names are the same as those used in HTML::Element. Defaults to &quot;[ '~comment', 'head', 'script', 'style' ]&quot;.</p> <h3>user_agent</h3>
<p>Specifies the LWP::UserAgent object to be used when fetching the URI passed to &quot;html2wiki()&quot;. If unspecified and &quot;html2wiki()&quot; is passed a URI, a default user agent will be created.</p> <h3>wiki_uri</h3>
<p>Takes a URI, regular expression, or coderef (or a reference to an array of elements of these types) used to determine which links are to wiki pages: a link whose &quot;href&quot; parameter matches &quot;wiki_uri&quot; will be treated as a link to a wiki page. In addition, &quot;wiki_uri&quot; will be used to extract the title of the wiki page. The way this is done depends on whether the &quot;wiki_uri&quot; has been set to a string, regexp, or coderef. The default is &quot;undef&quot;, meaning that all links will be treated as external links by default.</p>
<p>If &quot;wiki_uri&quot; is a string, it is interpreted as a URI template, and it will be assumed that URIs to wiki pages are created by joining &quot;wiki_uri&quot; with the wiki page title. For example, the English Wikipedia might use &quot;http://en.wikipedia.org/wiki/&quot; as the value of &quot;wiki_uri&quot;. Ward's wiki might use &quot;http://c2.com/cgi/wiki?&quot;. These examples use an absolute &quot;wiki_uri&quot;, but a relative URI can be used as well; an absolute URI will be created based on the value of &quot;base_uri&quot;. For example, the Wikipedia example above can be rewritten using &quot;base_uri&quot; of &quot;http://en.wikipedia.org&quot; and a &quot;wiki_uri&quot; of &quot;/wiki/&quot;.</p>
<p>&quot;wiki_uri&quot; can also be a regexp that matches URIs to wiki pages and also extracts the page title from them. For example, the English Wikipedia might use &quot;qr~http://en\.wikipedia\.org/w/index\.php\?title\=([^&amp;]+)~&quot;.</p>
<p>&quot;wiki_uri&quot; can also be a coderef that takes the current &quot;HTML::WikiConverter&quot; object and a URI object. It should return the title of the wiki page extracted from the URI, or &quot;undef&quot; if the URI doesn't represent a link to a wiki page.</p>
<p>As mentioned above, the &quot;wiki_uri&quot; attribute can either take a single URI/regexp/coderef element or it may be assigned a reference to an array of any number of these elements. This is useful for wikis that have different ways of creating links to wiki pages. For example, the English Wikipedia might use:</p>

<pre>  my $wc = new HTML::WikiConverter(
    dialect =&gt; 'MediaWiki',
    wiki_uri =&gt; [
      'http://en.wikipiedia.org/wiki/',
      sub { pop-&gt;query_param('title') } # requires URI::QueryParam
    ]
  );
</pre> <h3>wrap_in_html</h3>
<p>Helps HTML::TreeBuilder parse HTML fragments by wrapping HTML in &quot;&lt;html&gt;&quot; and &quot;&lt;/html&gt;&quot; before passing it through &quot;html2wiki&quot;. Boolean, enabled by default.</p> <h2>ADDING A DIALECT</h2>
<p>Consult HTML::WikiConverter::Dialects for documentation on how to write your own dialect module for &quot;HTML::WikiConverter&quot;. Or if you're not up to the task, drop me an email and I'll have a go at it when I get a spare moment.</p> <h2>SEE ALSO</h2>
<p>HTML::Tree, Convert::Wiki</p> <h2>AUTHOR</h2>
<p>David J. Iberri, &quot;&lt;diberri@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-wikiconverter at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-WikiConverter&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTML::WikiConverter
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTML-WikiConverter&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTML-WikiConverter&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-WikiConverter&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/HTML-WikiConverter&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Tatsuhiko Miyagawa for suggesting Bundle::HTMLWikiConverter as well as providing code for the &quot;available_dialects()&quot; class method.</p>
<p>My thanks also goes to Martin Kudlvasr for catching (and fixing!) a bug in the logic of how HTML files were processed.</p>
<p>Big thanks to Dave Schaefer for the PbWiki dialect and for the idea behind the new &quot;attributes()&quot; implementation.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) David J. Iberri, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
