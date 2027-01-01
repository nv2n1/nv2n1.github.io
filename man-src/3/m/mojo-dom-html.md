---
title: "Mojo::DOM::HTML(3)"
name: "mojo-dom-html"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-dom-html/"
description: "Mojo::DOM::HTML – HTML/XML engine"
---

<p>Mojo::DOM::HTML – HTML/XML engine</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::DOM::HTML;
  # Turn HTML into DOM tree
  my $html = Mojo::DOM::HTML-&gt;new;
  $html-&gt;parse('&lt;div&gt;&lt;p id="a"&gt;Test&lt;/p&gt;&lt;p id="b"&gt;123&lt;/p&gt;&lt;/div&gt;');
  my $tree = $html-&gt;tree;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::DOM::HTML is the HTML/XML engine used by Mojo::DOM, based on the HTML Living Standard &lt;https://html.spec.whatwg.org&gt; and the Extensible Markup Language (XML) 1.0 &lt;https://www.w3.org/TR/xml/&gt;.</p> <h2>FUNCTIONS</h2>
<p>Mojo::DOM::HTML implements the following functions, which can be imported individually.</p> <h3>tag_to_html</h3>
<pre>  my $str = tag_to_html 'div', id =&gt; 'foo', 'safe content';
</pre>
<p>Generate HTML/XML tag and render it right away. This is a significantly faster alternative to &quot;tag&quot; for template systems that have to generate a lot of tags.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::DOM::HTML implements the following attributes.</p> <h3>tree</h3>
<pre>  my $tree = $html-&gt;tree;
  $html    = $html-&gt;tree(['root']);
</pre>
<p>Document Object Model. Note that this structure should only be used very carefully since it is very dynamic.</p> <h3>xml</h3>
<pre>  my $bool = $html-&gt;xml;
  $html    = $html-&gt;xml($bool);
</pre>
<p>Disable HTML semantics in parser and activate case-sensitivity, defaults to auto-detection based on XML declarations.</p> <h2>METHODS</h2>
<p>Mojo::DOM::HTML inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>parse</h3>
<pre>  $html = $html-&gt;parse('&lt;foo bar=&quot;baz&quot;&gt;I ♥ Mojolicious!&lt;/foo&gt;');
</pre>
<p>Parse HTML/XML fragment.</p> <h3>render</h3>
<pre>  my $str = $html-&gt;render;
</pre>
<p>Render DOM to HTML/XML.</p> <h3>tag</h3>
<pre>  $html = $html-&gt;tag('div', id =&gt; 'foo', 'safe content');
</pre>
<p>Generate HTML/XML tag.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
