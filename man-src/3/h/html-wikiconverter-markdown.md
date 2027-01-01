---
title: "HTML::WikiConverter::Markdown(3)"
name: "html-wikiconverter-markdown"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-wikiconverter-markdown/"
description: "HTML::WikiConverter::Markdown – Convert HTML to Markdown markup"
---

<p>HTML::WikiConverter::Markdown – Convert HTML to Markdown markup</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::WikiConverter;
  my $wc = new HTML::WikiConverter( dialect =&gt; 'Markdown' );
  print $wc-&gt;html2wiki( $html );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains rules for converting HTML into Markdown markup. You should not use this module directly; HTML::WikiConverter is the entry point for html-&gt;wiki conversion (eg, see synopsis above). See HTML::WikiConverter for additional usage details.</p> <h2>ATTRIBUTES</h2>
<p>In addition to the regular set of attributes recognized by the HTML::WikiConverter constructor, this dialect also accepts the following attributes that can be passed into the &quot;new()&quot; constructor. See &quot;ATTRIBUTES&quot; in HTML::WikiConverter for usage details.</p> <h3>header_style</h3>
<p>Possible values: 'setext', 'atx'. Determines how headers &quot;h1&quot;-&quot;h6&quot; will be formatted. See &lt;http://daringfireball.net/projects/markdown/syntax#header&gt; for more information. Default is 'atx'.</p> <h3>link_style</h3>
<p>Possible values: 'inline', 'reference'. See &lt;http://daringfireball.net/projects/markdown/syntax#link&gt; for more information. Default is 'reference'.</p> <h3>force_inline_anchor_links</h3>
<p>Possible values: 0, 1. If enabled, links to anchors within the same page (eg, &quot;#some-anchor&quot;) will always produce inline Markdown links, even under reference link style. This might be useful for building tables of contents. Default is 0.</p> <h3>image_style</h3>
<p>Possible values: 'inline', 'reference'. See &lt;http://daringfireball.net/projects/markdown/syntax#img&gt; for more information. Default is 'reference'.</p> <h3>image_tag_fallback</h3>
<p>Possible values: 0, 1. Markdown's image markup does not support image dimensions. If &quot;image_tag_fallback&quot; is enabled, image tags containing dimensional information (ie, width or height) will not be converted into Markdown markup. Rather, they will be roughly preserved in their HTML form. Default is 1.</p> <h3>unordered_list_style</h3>
<p>Possible values: 'asterisk', 'plus', 'dash'. See &lt;http://daringfireball.net/projects/markdown/syntax#list&gt; for more information. Default is 'asterisk'.</p> <h3>ordered_list_style</h3>
<p>Possible values: 'sequential', 'one-dot'. Markdown supports two different markups for ordered lists. Sequential style gives each list element its own ordinal number (ie, '1.', '2.', '3.', etc.). One-dot style gives each list element the same ordinal number (ie, '1.'). See &lt;http://daringfireball.net/projects/markdown/syntax#list&gt; for more information. Default is 'sequential'.</p> <h3>md_extra</h3>
<p>Possible values: 0, 1. Support MarkDown Extra &lt;https://github.com/jmcmanus/pagedown-extra&gt; extensions. Default is 0.</p>
<p>This support is incomplete.</p>

<pre>    # Tables                            Supported
    # Fenced Code Blocks
    # Definition Lists          Supported
    # Footnotes
    # Special Attributes
    # SmartyPants
    # Newlines
    # Strikethrough
</pre> <h2>AUTHOR</h2>
<p>David J. Iberri, &quot;&lt;diberri at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-wikiconverter-markdown at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-WikiConverter-Markdown&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTML::WikiConverter::Markdown
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTML-WikiConverter-Markdown&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTML-WikiConverter-Markdown&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-WikiConverter-Markdown&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/HTML-WikiConverter-Markdown&gt;</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 David J. Iberri, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
