---
title: "HTML::Selector::XPath(3)"
name: "html-selector-xpath"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-selector-xpath/"
description: "HTML::Selector::XPath – CSS Selector to XPath compiler"
---

<p>HTML::Selector::XPath – CSS Selector to XPath compiler</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Selector::XPath;
  my $selector = HTML::Selector::XPath-&gt;new("li#main");
  $selector-&gt;to_xpath; # //li[@id='main']
  # functional interface
  use HTML::Selector::XPath 'selector_to_xpath';
  my $xpath = selector_to_xpath('div.foo');
  my $relative = selector_to_xpath('div.foo', root =&gt; '/html/body/p' );
  # /html/body/p/div[contains(concat(' ', @class, ' '), ' foo ')]
  my $relative = selector_to_xpath('div:root', root =&gt; '/html/body/p' );
  # /html/body/p/div</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Selector::XPath is a utility function to compile full set of CSS2 and partial CSS3 selectors to the equivalent XPath expression.</p> <h2>FUNCTIONS and METHODS</h2>
<dl> 
<dt>selector_to_xpath</dt> 
<dd> <pre>  $xpath = selector_to_xpath($selector, %options);
    </pre> <p>Shortcut for &quot;HTML::Selector::XPath-&gt;new(shift)-&gt;to_xpath(@_)&quot;. Exported upon request.</p> </dd> 
<dt>new</dt> 
<dd> <pre>  $sel = HTML::Selector::XPath-&gt;new($selector, %options);
    </pre> <p>Creates a new object.</p> </dd> 
<dt>to_xpath</dt> 
<dd> <pre>  $xpath = $sel-&gt;to_xpath;
  $xpath = $sel-&gt;to_xpath(root =&gt; &quot;.&quot;); # ./foo instead of //foo
    </pre> <p>Returns the translated XPath expression. You can optionally pass &quot;root&quot; parameter, to specify which root to start the expression. It defaults to &quot;/&quot;.</p> <p>The optional &quot;prefix&quot; option allows you to specify a namespace prefix for the generated XPath expression.</p> </dd>
</dl> <h2>SUBCLASSING NOTES</h2>
<dl> 
<dt>parse_pseudo</dt> 
<dd>This method is called during xpath construction when we encounter a pseudo selector (something that begins with comma). It is passed the selector and a reference to the string we are parsing. It should return one or more xpath sub-expressions to add to the parts if the selector is handled, otherwise return an empty list.</dd>
</dl> <h2>CAVEATS</h2> <h3>CSS SELECTOR VALIDATION</h3>
<p>This module doesn't validate whether the original CSS Selector expression is valid. For example,</p>

<pre>  div.123foo
</pre>
<p>is an invalid CSS selector (class names should not begin with numbers), but this module ignores that and tries to generate an equivalent XPath expression anyway.</p> <h2>COPYRIGHT</h2>
<p>Tatsuhiko Miyagawa 2006-2011</p>
<p>Max Maischein 2011-</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Most of the logic is based on Joe Hewitt's getElementsBySelector.js on &lt;http://www.joehewitt.com/blog/2006-03-20.php&gt; and Andrew Dupont's patch to Prototype.js on &lt;http://dev.rubyonrails.org/ticket/5171&gt;, but slightly modified using Aristotle Pegaltzis' CSS to XPath translation table per &lt;http://plasmasturm.org/log/444/&gt;</p>
<p>Also see</p>
<p>&lt;http://www.mail-archive.com/www-archive@w3.org/msg00906.html&gt;</p>
<p>and</p>
<p>&lt;http://kilianvalkhof.com/2008/css-xhtml/the-css3-not-selector/&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/REC-CSS2/selector.html&gt; &lt;http://use.perl.org/~miyagawa/journal/31090&gt; &lt;https://en.wikibooks.org/wiki/XPath/CSS_Equivalents&gt;</p>
