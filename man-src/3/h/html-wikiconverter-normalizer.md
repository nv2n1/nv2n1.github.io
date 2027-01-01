---
title: "HTML::WikiConverter::Normalizer(3)"
name: "html-wikiconverter-normalizer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-wikiconverter-normalizer/"
description: "HTML::WikiConverter::Normalizer – Convert CSS styles to (roughly) corresponding HTML"
---

<p>HTML::WikiConverter::Normalizer – Convert CSS styles to (roughly) corresponding HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::TreeBuilder;
  use HTML::WikiConverter::Normalizer;
  my $tree = new HTML::TreeBuilder();
  $tree-&gt;parse( '&lt;p&gt;&lt;font style="font-style:italic; font-weight:bold"&gt;text&lt;/font&gt;&lt;/p&gt;' );
  my $norm = new HTML::WikiConverter::Normalizer();
  $norm-&gt;normalize($tree);
  # Roughly gives "&lt;p&gt;&lt;font&gt;&lt;b&gt;&lt;i&gt;text&lt;/i&gt;&lt;/b&gt;&lt;/font&gt;&lt;/p&gt;"
  print $tree-&gt;as_HTML();</code></pre><h2>DESCRIPTION</h2>
<p>HTML::WikiConverter dialects convert HTML into wiki markup. Most (if not all) know nothing about CSS, nor do they take it into consideration when performing html-to-wiki conversion. But there is no good reason for, say, &quot;&lt;font style=&quot;font-weight:bold&quot;&gt;text&lt;/font&gt;&quot; not to be converted into '''text''' in the MediaWiki dialect. The same is true of other dialects, all of which should be able to use CSS information to produce wiki markup.</p>
<p>The issue becomes especially problematic when considering that several WYSIWYG HTML editors (e.g. Mozilla's) produce this sort of CSS-heavy HTML. Prior to &quot;HTML::WikiConverter::Normalizer&quot;, this HTML would have been essentially converted to text, the CSS information having been ignored by &quot;HTML::WikiConverter&quot;.</p>
<p>&quot;HTML::WikiConverter::Normalizer&quot; avoids this with a few simple transformations that convert CSS styles into HTML tags.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $norm = new HTML::WikiConverter::Normalizer();
</pre>
<p>Constructs a new normalizer</p> <h3>normalize</h3>
<pre>  $norm-&gt;normalize($elem);
</pre>
<p>Normalizes $elem and all its descendents, where $elem is an HTML::Element object.</p> <h2>SUBCLASSING</h2>
<p>The following methods may be useful to subclasses.</p> <h3>handlers</h3>
<pre>  my $handlers = $self-&gt;handlers;
</pre>
<p>Class method returning reference to an array of handlers used to convert CSS to HTML. Each handler is a hashref that specifies the CSS properties and values to match, and the HTML tags and attributes the matched properties will be converted to.</p>
<p>The &quot;type&quot;, &quot;name&quot;, &quot;value&quot;, and &quot;tag&quot; keys may be used to match an element's property or attribute. &quot;type&quot; may be either &quot;css&quot; if matching a CSS property (in which case &quot;name&quot; must contain the name of the property, and &quot;value&quot; must contain the property value to match) or &quot;attr&quot; if matching an HTML tag attribute (in which case &quot;name&quot; must contain the name of the attribute, and &quot;value&quot; must contain the attribute value to match).</p>
<p>&quot;value&quot; may be a string (for an exact match), regex (which will be used to match against the element's property or attribute value), coderef (which will be passed the property or attribute value and is expected to return true on match, false otherwise), or &quot;*&quot; (which matches any property or attribute value). A tag or list of tags can also be matched with the &quot;tag&quot; key, which takes either a string or an arrayref.</p>
<p>To specify what actions the handler will take, the &quot;new_tag&quot;, &quot;new_attr&quot;, and &quot;normalizer&quot; keys are used. &quot;new_tag&quot; is required and indicates the name of the tag that will be created. &quot;attribute&quot; is optional and indicates the name of the attribute in the new tag that will take the value of the original CSS property. If a coderef is given as the &quot;normalizer&quot;, it will be passed the value of the property/attribute and should return one suitable to be assigned to the new tag attribute.</p> <h2>SEE ALSO</h2>
<p>CSS</p> <h2>AUTHOR</h2>
<p>David J. Iberri, &quot;&lt;diberri@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-wikiconverter at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-WikiConverter&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 David J. Iberri, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
