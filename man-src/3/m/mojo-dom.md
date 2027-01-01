---
title: "Mojo::DOM(3)"
name: "mojo-dom"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-dom/"
description: "Mojo::DOM – Minimalistic HTML/XML DOM parser with CSS selectors"
---

<p>Mojo::DOM – Minimalistic HTML/XML DOM parser with CSS selectors</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::DOM;
  # Parse
  my $dom = Mojo::DOM-&gt;new('&lt;div&gt;&lt;p id="a"&gt;Test&lt;/p&gt;&lt;p id="b"&gt;123&lt;/p&gt;&lt;/div&gt;');
  # Find
  say $dom-&gt;at('#b')-&gt;text;
  say $dom-&gt;find('p')-&gt;map('text')-&gt;join("\n");
  say $dom-&gt;find('[id]')-&gt;map(attr =&gt; 'id')-&gt;join("\n");
  # Iterate
  $dom-&gt;find('p[id]')-&gt;reverse-&gt;each(sub { say $_-&gt;{id} });
  # Loop
  for my $e ($dom-&gt;find('p[id]')-&gt;each) {
    say $e-&gt;{id}, ':', $e-&gt;text;
  }
  # Modify
  $dom-&gt;find('div p')-&gt;last-&gt;append('&lt;p id="c"&gt;456&lt;/p&gt;');
  $dom-&gt;at('#c')-&gt;prepend($dom-&gt;new_tag('p', id =&gt; 'd', '789'));
  $dom-&gt;find(':not(p)')-&gt;map('strip');
  # Render
  say "$dom";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::DOM is a minimalistic and relaxed HTML/XML DOM parser with CSS selector support. It will even try to interpret broken HTML and XML, so you should not use it for validation.</p> <h2>NODES AND ELEMENTS</h2>
<p>When we parse an HTML/XML fragment, it gets turned into a tree of nodes.</p>

<pre>  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Hello&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;World!&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>There are currently eight different kinds of nodes, &quot;cdata&quot;, &quot;comment&quot;, &quot;doctype&quot;, &quot;pi&quot;, &quot;raw&quot;, &quot;root&quot;, &quot;tag&quot; and &quot;text&quot;. Elements are nodes of the type &quot;tag&quot;.</p>

<pre>  root
  |- doctype (html)
  +- tag (html)
     |- tag (head)
     |  +- tag (title)
     |     +- raw (Hello)
     +- tag (body)
        +- text (World!)
</pre>
<p>While all node types are represented as Mojo::DOM objects, some methods like &quot;attr&quot; and &quot;namespace&quot; only apply to elements.</p> <h2>HTML AND XML</h2>
<p>Mojo::DOM defaults to HTML semantics, that means all tags and attribute names are lowercased and selectors need to be lowercase as well.</p>

<pre>  # HTML semantics
  my $dom = Mojo::DOM-&gt;new('&lt;P ID=&quot;greeting&quot;&gt;Hi!&lt;/P&gt;');
  say $dom-&gt;at('p[id]')-&gt;text;
</pre>
<p>If an XML declaration is found, the parser will automatically switch into XML mode and everything becomes case-sensitive.</p>

<pre>  # XML semantics
  my $dom = Mojo::DOM-&gt;new('&lt;?xml version=&quot;1.0&quot;?&gt;&lt;P ID=&quot;greeting&quot;&gt;Hi!&lt;/P&gt;');
  say $dom-&gt;at('P[ID]')-&gt;text;
</pre>
<p>HTML or XML semantics can also be forced with the &quot;xml&quot; method.</p>

<pre>  # Force HTML semantics
  my $dom = Mojo::DOM-&gt;new-&gt;xml(0)-&gt;parse('&lt;P ID=&quot;greeting&quot;&gt;Hi!&lt;/P&gt;');
  say $dom-&gt;at('p[id]')-&gt;text;
  # Force XML semantics
  my $dom = Mojo::DOM-&gt;new-&gt;xml(1)-&gt;parse('&lt;P ID=&quot;greeting&quot;&gt;Hi!&lt;/P&gt;');
  say $dom-&gt;at('P[ID]')-&gt;text;
</pre> <h2>METHODS</h2>
<p>Mojo::DOM implements the following methods.</p> <h3>all_text</h3>
<pre>  my $text = $dom-&gt;all_text;
</pre>
<p>Extract text content from all descendant nodes of this element. For HTML documents &quot;script&quot; and &quot;style&quot; elements are excluded.</p>

<pre>  # &quot;foo\nbarbaz\n&quot;
  $dom-&gt;parse(&quot;&lt;div&gt;foo\n&lt;p&gt;bar&lt;/p&gt;baz\n&lt;/div&gt;&quot;)-&gt;at('div')-&gt;all_text;
</pre> <h3>ancestors</h3>
<pre>  my $collection = $dom-&gt;ancestors;
  my $collection = $dom-&gt;ancestors('div ~ p');
</pre>
<p>Find all ancestor elements of this node matching the CSS selector and return a Mojo::Collection object containing these elements as Mojo::DOM objects. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # List tag names of ancestor elements
  say $dom-&gt;ancestors-&gt;map('tag')-&gt;join(&quot;\n&quot;);
</pre> <h3>append</h3>
<pre>  $dom = $dom-&gt;append('&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;');
  $dom = $dom-&gt;append(Mojo::DOM-&gt;new);
</pre>
<p>Append HTML/XML fragment to this node (for all node types other than &quot;root&quot;).</p>

<pre>  # &quot;&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')
    -&gt;at('h1')-&gt;append('&lt;h2&gt;123&lt;/h2&gt;')-&gt;root;
  # &quot;&lt;p&gt;Test 123&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')
    -&gt;child_nodes-&gt;first-&gt;append(' 123')-&gt;root;
</pre> <h3>append_content</h3>
<pre>  $dom = $dom-&gt;append_content('&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;');
  $dom = $dom-&gt;append_content(Mojo::DOM-&gt;new);
</pre>
<p>Append HTML/XML fragment (for &quot;root&quot; and &quot;tag&quot; nodes) or raw content to this node's content.</p>

<pre>  # &quot;&lt;div&gt;&lt;h1&gt;Test123&lt;/h1&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')
    -&gt;at('h1')-&gt;append_content('123')-&gt;root;
  # &quot;&lt;!-- Test 123 --&gt;&lt;br&gt;&quot;
  $dom-&gt;parse('&lt;!-- Test --&gt;&lt;br&gt;')
    -&gt;child_nodes-&gt;first-&gt;append_content('123 ')-&gt;root;
  # &quot;&lt;p&gt;Test&lt;i&gt;123&lt;/i&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')-&gt;append_content('&lt;i&gt;123&lt;/i&gt;')-&gt;root;
</pre> <h3>at</h3>
<pre>  my $result = $dom-&gt;at('div ~ p');
  my $result = $dom-&gt;at('svg|line', svg =&gt; 'http://www.w3.org/2000/svg');
</pre>
<p>Find first descendant element of this element matching the CSS selector and return it as a Mojo::DOM object, or &quot;undef&quot; if none could be found. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # Find first element with &quot;svg&quot; namespace definition
  my $namespace = $dom-&gt;at('[xmlns\:svg]')-&gt;{'xmlns:svg'};
</pre>
<p>Trailing key/value pairs can be used to declare xml namespace aliases.</p>

<pre>  # &quot;&lt;rect /&gt;&quot;
  $dom-&gt;parse('&lt;svg xmlns=&quot;http://www.w3.org/2000/svg&quot;&gt;&lt;rect /&gt;&lt;/svg&gt;')
    -&gt;at('svg|rect', svg =&gt; 'http://www.w3.org/2000/svg');
</pre> <h3>attr</h3>
<pre>  my $hash = $dom-&gt;attr;
  my $foo  = $dom-&gt;attr('foo');
  $dom     = $dom-&gt;attr({foo =&gt; 'bar'});
  $dom     = $dom-&gt;attr(foo =&gt; 'bar');
</pre>
<p>This element's attributes.</p>

<pre>  # Remove an attribute
  delete $dom-&gt;attr-&gt;{id};
  # Attribute without value
  $dom-&gt;attr(selected =&gt; undef);
  # List id attributes
  say $dom-&gt;find('*')-&gt;map(attr =&gt; 'id')-&gt;compact-&gt;join(&quot;\n&quot;);
</pre> <h3>child_nodes</h3>
<pre>  my $collection = $dom-&gt;child_nodes;
</pre>
<p>Return a Mojo::Collection object containing all child nodes of this element as Mojo::DOM objects.</p>

<pre>  # &quot;&lt;p&gt;&lt;b&gt;123&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;b&gt;123&lt;/b&gt;&lt;/p&gt;')-&gt;at('p')-&gt;child_nodes-&gt;first-&gt;remove;
  # &quot;&lt;!DOCTYPE html&gt;&quot;
  $dom-&gt;parse('&lt;!DOCTYPE html&gt;&lt;b&gt;123&lt;/b&gt;')-&gt;child_nodes-&gt;first;
  # &quot; Test &quot;
  $dom-&gt;parse('&lt;b&gt;123&lt;/b&gt;&lt;!-- Test --&gt;')-&gt;child_nodes-&gt;last-&gt;content;
</pre> <h3>children</h3>
<pre>  my $collection = $dom-&gt;children;
  my $collection = $dom-&gt;children('div ~ p');
</pre>
<p>Find all child elements of this element matching the CSS selector and return a Mojo::Collection object containing these elements as Mojo::DOM objects. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # Show tag name of random child element
  say $dom-&gt;children-&gt;shuffle-&gt;first-&gt;tag;
</pre> <h3>content</h3>
<pre>  my $str = $dom-&gt;content;
  $dom    = $dom-&gt;content('&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;');
  $dom    = $dom-&gt;content(Mojo::DOM-&gt;new);
</pre>
<p>Return this node's content or replace it with HTML/XML fragment (for &quot;root&quot; and &quot;tag&quot; nodes) or raw content.</p>

<pre>  # &quot;&lt;b&gt;Test&lt;/b&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;b&gt;Test&lt;/b&gt;&lt;/div&gt;')-&gt;at('div')-&gt;content;
  # &quot;&lt;div&gt;&lt;h1&gt;123&lt;/h1&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')-&gt;at('h1')-&gt;content('123')-&gt;root;
  # &quot;&lt;p&gt;&lt;i&gt;123&lt;/i&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')-&gt;content('&lt;i&gt;123&lt;/i&gt;')-&gt;root;
  # &quot;&lt;div&gt;&lt;h1&gt;&lt;/h1&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')-&gt;at('h1')-&gt;content('')-&gt;root;
  # &quot; Test &quot;
  $dom-&gt;parse('&lt;!-- Test --&gt;&lt;br&gt;')-&gt;child_nodes-&gt;first-&gt;content;
  # &quot;&lt;div&gt;&lt;!-- 123 --&gt;456&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;!-- Test --&gt;456&lt;/div&gt;')
    -&gt;at('div')-&gt;child_nodes-&gt;first-&gt;content(' 123 ')-&gt;root;
</pre> <h3>descendant_nodes</h3>
<pre>  my $collection = $dom-&gt;descendant_nodes;
</pre>
<p>Return a Mojo::Collection object containing all descendant nodes of this element as Mojo::DOM objects.</p>

<pre>  # &quot;&lt;p&gt;&lt;b&gt;123&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;&lt;!-- Test --&gt;&lt;b&gt;123&lt;!-- 456 --&gt;&lt;/b&gt;&lt;/p&gt;')
    -&gt;descendant_nodes-&gt;grep(sub { $_-&gt;type eq 'comment' })
    -&gt;map('remove')-&gt;first;
  # &quot;&lt;p&gt;&lt;b&gt;test&lt;/b&gt;test&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;&lt;b&gt;123&lt;/b&gt;456&lt;/p&gt;')
    -&gt;at('p')-&gt;descendant_nodes-&gt;grep(sub { $_-&gt;type eq 'text' })
    -&gt;map(content =&gt; 'test')-&gt;first-&gt;root;
</pre> <h3>find</h3>
<pre>  my $collection = $dom-&gt;find('div ~ p');
  my $collection = $dom-&gt;find('svg|line', svg =&gt; 'http://www.w3.org/2000/svg');
</pre>
<p>Find all descendant elements of this element matching the CSS selector and return a Mojo::Collection object containing these elements as Mojo::DOM objects. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # Find a specific element and extract information
  my $id = $dom-&gt;find('div')-&gt;[23]{id};
  # Extract information from multiple elements
  my @headers = $dom-&gt;find('h1, h2, h3')-&gt;map('text')-&gt;each;
  # Count all the different tags
  my $hash = $dom-&gt;find('*')-&gt;reduce(sub { $a-&gt;{$b-&gt;tag}++; $a }, {});
  # Find elements with a class that contains dots
  my @divs = $dom-&gt;find('div.foo\.bar')-&gt;each;
</pre>
<p>Trailing key/value pairs can be used to declare xml namespace aliases.</p>

<pre>  # &quot;&lt;rect /&gt;&quot;
  $dom-&gt;parse('&lt;svg xmlns=&quot;http://www.w3.org/2000/svg&quot;&gt;&lt;rect /&gt;&lt;/svg&gt;')
    -&gt;find('svg|rect', svg =&gt; 'http://www.w3.org/2000/svg')-&gt;first;
</pre> <h3>following</h3>
<pre>  my $collection = $dom-&gt;following;
  my $collection = $dom-&gt;following('div ~ p');
</pre>
<p>Find all sibling elements after this node matching the CSS selector and return a Mojo::Collection object containing these elements as Mojo::DOM objects. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # List tags of sibling elements after this node
  say $dom-&gt;following-&gt;map('tag')-&gt;join(&quot;\n&quot;);
</pre> <h3>following_nodes</h3>
<pre>  my $collection = $dom-&gt;following_nodes;
</pre>
<p>Return a Mojo::Collection object containing all sibling nodes after this node as Mojo::DOM objects.</p>

<pre>  # &quot;C&quot;
  $dom-&gt;parse('&lt;p&gt;A&lt;/p&gt;&lt;!-- B --&gt;C')-&gt;at('p')-&gt;following_nodes-&gt;last-&gt;content;
</pre> <h3>matches</h3>
<pre>  my $bool = $dom-&gt;matches('div ~ p');
  my $bool = $dom-&gt;matches('svg|line', svg =&gt; 'http://www.w3.org/2000/svg');
</pre>
<p>Check if this element matches the CSS selector. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # True
  $dom-&gt;parse('&lt;p class=&quot;a&quot;&gt;A&lt;/p&gt;')-&gt;at('p')-&gt;matches('.a');
  $dom-&gt;parse('&lt;p class=&quot;a&quot;&gt;A&lt;/p&gt;')-&gt;at('p')-&gt;matches('p[class]');
  # False
  $dom-&gt;parse('&lt;p class=&quot;a&quot;&gt;A&lt;/p&gt;')-&gt;at('p')-&gt;matches('.b');
  $dom-&gt;parse('&lt;p class=&quot;a&quot;&gt;A&lt;/p&gt;')-&gt;at('p')-&gt;matches('p[id]');
</pre>
<p>Trailing key/value pairs can be used to declare xml namespace aliases.</p>

<pre>  # True
  $dom-&gt;parse('&lt;svg xmlns=&quot;http://www.w3.org/2000/svg&quot;&gt;&lt;rect /&gt;&lt;/svg&gt;')
    -&gt;matches('svg|rect', svg =&gt; 'http://www.w3.org/2000/svg');
</pre> <h3>namespace</h3>
<pre>  my $namespace = $dom-&gt;namespace;
</pre>
<p>Find this element's namespace, or return &quot;undef&quot; if none could be found.</p>

<pre>  # &quot;http://www.w3.org/2000/svg&quot;
  Mojo::DOM-&gt;new('&lt;svg xmlns:svg=&quot;http://www.w3.org/2000/svg&quot;&gt;&lt;svg:circle&gt;3.14&lt;/svg:circle&gt;&lt;/svg&gt;')-&gt;at('svg\:circle')-&gt;namespace;
  # Find namespace for an element with namespace prefix
  my $namespace = $dom-&gt;at('svg &gt; svg\:circle')-&gt;namespace;
  # Find namespace for an element that may or may not have a namespace prefix
  my $namespace = $dom-&gt;at('svg &gt; circle')-&gt;namespace;
</pre> <h3>new</h3>
<pre>  my $dom = Mojo::DOM-&gt;new;
  my $dom = Mojo::DOM-&gt;new('&lt;foo bar=&quot;baz&quot;&gt;I ♥ Mojolicious!&lt;/foo&gt;');
</pre>
<p>Construct a new scalar-based Mojo::DOM object and &quot;parse&quot; HTML/XML fragment if necessary.</p> <h3>new_tag</h3>
<pre>  my $tag = Mojo::DOM-&gt;new_tag('div');
  my $tag = $dom-&gt;new_tag('div');
  my $tag = $dom-&gt;new_tag('div', id =&gt; 'foo', hidden =&gt; undef);
  my $tag = $dom-&gt;new_tag('div', 'safe content');
  my $tag = $dom-&gt;new_tag('div', id =&gt; 'foo', 'safe content');
  my $tag = $dom-&gt;new_tag('div', data =&gt; {mojo =&gt; 'rocks'}, 'safe content');
  my $tag = $dom-&gt;new_tag('div', id =&gt; 'foo', sub { 'unsafe content' });
</pre>
<p>Construct a new Mojo::DOM object for an HTML/XML tag with or without attributes and content. The &quot;data&quot; attribute may contain a hash reference with key/value pairs to generate attributes from.</p>

<pre>  # &quot;&lt;br&gt;&quot;
  $dom-&gt;new_tag('br');
  # &quot;&lt;div&gt;&lt;/div&gt;&quot;
  $dom-&gt;new_tag('div');
  # &quot;&lt;div id=&quot;foo&quot; hidden&gt;&lt;/div&gt;&quot;
  $dom-&gt;new_tag('div', id =&gt; 'foo', hidden =&gt; undef);
  # &quot;&lt;div&gt;test &amp;amp; 123&lt;/div&gt;&quot;
  $dom-&gt;new_tag('div', 'test &amp; 123');
  # &quot;&lt;div id=&quot;foo&quot;&gt;test &amp;amp; 123&lt;/div&gt;&quot;
  $dom-&gt;new_tag('div', id =&gt; 'foo', 'test &amp; 123');
  # &quot;&lt;div data-foo=&quot;1&quot; data-bar=&quot;test&quot;&gt;test &amp;amp; 123&lt;/div&gt;&quot;&quot;
  $dom-&gt;new_tag('div', data =&gt; {foo =&gt; 1, Bar =&gt; 'test'}, 'test &amp; 123');
  # &quot;&lt;div id=&quot;foo&quot;&gt;test &amp; 123&lt;/div&gt;&quot;
  $dom-&gt;new_tag('div', id =&gt; 'foo', sub { 'test &amp; 123' });
  # &quot;&lt;div&gt;Hello&lt;b&gt;Mojo!&lt;/b&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;Hello&lt;/div&gt;')-&gt;at('div')
    -&gt;append_content($dom-&gt;new_tag('b', 'Mojo!'))-&gt;root;
</pre> <h3>next</h3>
<pre>  my $sibling = $dom-&gt;next;
</pre>
<p>Return Mojo::DOM object for next sibling element, or &quot;undef&quot; if there are no more siblings.</p>

<pre>  # &quot;&lt;h2&gt;123&lt;/h2&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;')-&gt;at('h1')-&gt;next;
</pre> <h3>next_node</h3>
<pre>  my $sibling = $dom-&gt;next_node;
</pre>
<p>Return Mojo::DOM object for next sibling node, or &quot;undef&quot; if there are no more siblings.</p>

<pre>  # &quot;456&quot;
  $dom-&gt;parse('&lt;p&gt;&lt;b&gt;123&lt;/b&gt;&lt;!-- Test --&gt;456&lt;/p&gt;')
    -&gt;at('b')-&gt;next_node-&gt;next_node;
  # &quot; Test &quot;
  $dom-&gt;parse('&lt;p&gt;&lt;b&gt;123&lt;/b&gt;&lt;!-- Test --&gt;456&lt;/p&gt;')
    -&gt;at('b')-&gt;next_node-&gt;content;
</pre> <h3>parent</h3>
<pre>  my $parent = $dom-&gt;parent;
</pre>
<p>Return Mojo::DOM object for parent of this node, or &quot;undef&quot; if this node has no parent.</p>

<pre>  # &quot;&lt;b&gt;&lt;i&gt;Test&lt;/i&gt;&lt;/b&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;&lt;b&gt;&lt;i&gt;Test&lt;/i&gt;&lt;/b&gt;&lt;/p&gt;')-&gt;at('i')-&gt;parent;
</pre> <h3>parse</h3>
<pre>  $dom = $dom-&gt;parse('&lt;foo bar=&quot;baz&quot;&gt;I ♥ Mojolicious!&lt;/foo&gt;');
</pre>
<p>Parse HTML/XML fragment with Mojo::DOM::HTML.</p>

<pre>  # Parse XML
  my $dom = Mojo::DOM-&gt;new-&gt;xml(1)-&gt;parse('&lt;foo&gt;I ♥ Mojolicious!&lt;/foo&gt;');
</pre> <h3>preceding</h3>
<pre>  my $collection = $dom-&gt;preceding;
  my $collection = $dom-&gt;preceding('div ~ p');
</pre>
<p>Find all sibling elements before this node matching the CSS selector and return a Mojo::Collection object containing these elements as Mojo::DOM objects. All selectors from &quot;SELECTORS&quot; in Mojo::DOM::CSS are supported.</p>

<pre>  # List tags of sibling elements before this node
  say $dom-&gt;preceding-&gt;map('tag')-&gt;join(&quot;\n&quot;);
</pre> <h3>preceding_nodes</h3>
<pre>  my $collection = $dom-&gt;preceding_nodes;
</pre>
<p>Return a Mojo::Collection object containing all sibling nodes before this node as Mojo::DOM objects.</p>

<pre>  # &quot;A&quot;
  $dom-&gt;parse('A&lt;!-- B --&gt;&lt;p&gt;C&lt;/p&gt;')-&gt;at('p')-&gt;preceding_nodes-&gt;first-&gt;content;
</pre> <h3>prepend</h3>
<pre>  $dom = $dom-&gt;prepend('&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;');
  $dom = $dom-&gt;prepend(Mojo::DOM-&gt;new);
</pre>
<p>Prepend HTML/XML fragment to this node (for all node types other than &quot;root&quot;).</p>

<pre>  # &quot;&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;')
    -&gt;at('h2')-&gt;prepend('&lt;h1&gt;Test&lt;/h1&gt;')-&gt;root;
  # &quot;&lt;p&gt;Test 123&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;123&lt;/p&gt;')
    -&gt;at('p')-&gt;child_nodes-&gt;first-&gt;prepend('Test ')-&gt;root;
</pre> <h3>prepend_content</h3>
<pre>  $dom = $dom-&gt;prepend_content('&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;');
  $dom = $dom-&gt;prepend_content(Mojo::DOM-&gt;new);
</pre>
<p>Prepend HTML/XML fragment (for &quot;root&quot; and &quot;tag&quot; nodes) or raw content to this node's content.</p>

<pre>  # &quot;&lt;div&gt;&lt;h2&gt;Test123&lt;/h2&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;')
    -&gt;at('h2')-&gt;prepend_content('Test')-&gt;root;
  # &quot;&lt;!-- Test 123 --&gt;&lt;br&gt;&quot;
  $dom-&gt;parse('&lt;!-- 123 --&gt;&lt;br&gt;')
    -&gt;child_nodes-&gt;first-&gt;prepend_content(' Test')-&gt;root;
  # &quot;&lt;p&gt;&lt;i&gt;123&lt;/i&gt;Test&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')-&gt;prepend_content('&lt;i&gt;123&lt;/i&gt;')-&gt;root;
</pre> <h3>previous</h3>
<pre>  my $sibling = $dom-&gt;previous;
</pre>
<p>Return Mojo::DOM object for previous sibling element, or &quot;undef&quot; if there are no more siblings.</p>

<pre>  # &quot;&lt;h1&gt;Test&lt;/h1&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;')-&gt;at('h2')-&gt;previous;
</pre> <h3>previous_node</h3>
<pre>  my $sibling = $dom-&gt;previous_node;
</pre>
<p>Return Mojo::DOM object for previous sibling node, or &quot;undef&quot; if there are no more siblings.</p>

<pre>  # &quot;123&quot;
  $dom-&gt;parse('&lt;p&gt;123&lt;!-- Test --&gt;&lt;b&gt;456&lt;/b&gt;&lt;/p&gt;')
    -&gt;at('b')-&gt;previous_node-&gt;previous_node;
  # &quot; Test &quot;
  $dom-&gt;parse('&lt;p&gt;123&lt;!-- Test --&gt;&lt;b&gt;456&lt;/b&gt;&lt;/p&gt;')
    -&gt;at('b')-&gt;previous_node-&gt;content;
</pre> <h3>remove</h3>
<pre>  my $parent = $dom-&gt;remove;
</pre>
<p>Remove this node and return &quot;root&quot; (for &quot;root&quot; nodes) or &quot;parent&quot;.</p>

<pre>  # &quot;&lt;div&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')-&gt;at('h1')-&gt;remove;
  # &quot;&lt;p&gt;&lt;b&gt;456&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;123&lt;b&gt;456&lt;/b&gt;&lt;/p&gt;')
    -&gt;at('p')-&gt;child_nodes-&gt;first-&gt;remove-&gt;root;
</pre> <h3>replace</h3>
<pre>  my $parent = $dom-&gt;replace('&lt;div&gt;I ♥ Mojolicious!&lt;/div&gt;');
  my $parent = $dom-&gt;replace(Mojo::DOM-&gt;new);
</pre>
<p>Replace this node with HTML/XML fragment and return &quot;root&quot; (for &quot;root&quot; nodes) or &quot;parent&quot;.</p>

<pre>  # &quot;&lt;div&gt;&lt;h2&gt;123&lt;/h2&gt;&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')-&gt;at('h1')-&gt;replace('&lt;h2&gt;123&lt;/h2&gt;');
  # &quot;&lt;p&gt;&lt;b&gt;123&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')
    -&gt;at('p')-&gt;child_nodes-&gt;[0]-&gt;replace('&lt;b&gt;123&lt;/b&gt;')-&gt;root;
</pre> <h3>root</h3>
<pre>  my $root = $dom-&gt;root;
</pre>
<p>Return Mojo::DOM object for &quot;root&quot; node.</p> <h3>selector</h3>
<pre>  my $selector = $dom-&gt;selector;
</pre>
<p>Get a unique CSS selector for this element.</p>

<pre>  # &quot;ul:nth-child(1) &gt; li:nth-child(2)&quot;
  $dom-&gt;parse('&lt;ul&gt;&lt;li&gt;Test&lt;/li&gt;&lt;li&gt;123&lt;/li&gt;&lt;/ul&gt;')-&gt;find('li')-&gt;last-&gt;selector;
  # &quot;p:nth-child(1) &gt; b:nth-child(1) &gt; i:nth-child(1)&quot;
  $dom-&gt;parse('&lt;p&gt;&lt;b&gt;&lt;i&gt;Test&lt;/i&gt;&lt;/b&gt;&lt;/p&gt;')-&gt;at('i')-&gt;selector;
</pre> <h3>strip</h3>
<pre>  my $parent = $dom-&gt;strip;
</pre>
<p>Remove this element while preserving its content and return &quot;parent&quot;.</p>

<pre>  # &quot;&lt;div&gt;Test&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;h1&gt;Test&lt;/h1&gt;&lt;/div&gt;')-&gt;at('h1')-&gt;strip;
</pre> <h3>tag</h3>
<pre>  my $tag = $dom-&gt;tag;
  $dom    = $dom-&gt;tag('div');
</pre>
<p>This element's tag name.</p>

<pre>  # List tag names of child elements
  say $dom-&gt;children-&gt;map('tag')-&gt;join(&quot;\n&quot;);
</pre> <h3>tap</h3>
<pre>  $dom = $dom-&gt;tap(sub {...});
</pre>
<p>Alias for &quot;tap&quot; in Mojo::Base.</p> <h3>text</h3>
<pre>  my $text = $dom-&gt;text;
</pre>
<p>Extract text content from this element only (not including child elements).</p>

<pre>  # &quot;bar&quot;
  $dom-&gt;parse(&quot;&lt;div&gt;foo&lt;p&gt;bar&lt;/p&gt;baz&lt;/div&gt;&quot;)-&gt;at('p')-&gt;text;
  # &quot;foo\nbaz\n&quot;
  $dom-&gt;parse(&quot;&lt;div&gt;foo\n&lt;p&gt;bar&lt;/p&gt;baz\n&lt;/div&gt;&quot;)-&gt;at('div')-&gt;text;
</pre>
<p>To extract text content from all descendant nodes see &quot;all_text&quot;.</p> <h3>to_string</h3>
<pre>  my $str = $dom-&gt;to_string;
</pre>
<p>Render this node and its content to HTML/XML.</p>

<pre>  # &quot;&lt;b&gt;Test&lt;/b&gt;&quot;
  $dom-&gt;parse('&lt;div&gt;&lt;b&gt;Test&lt;/b&gt;&lt;/div&gt;')-&gt;at('div b')-&gt;to_string;
</pre> <h3>tree</h3>
<pre>  my $tree = $dom-&gt;tree;
  $dom     = $dom-&gt;tree(['root']);
</pre>
<p>Document Object Model. Note that this structure should only be used very carefully since it is very dynamic.</p> <h3>type</h3>
<pre>  my $type = $dom-&gt;type;
</pre>
<p>This node's type, usually &quot;cdata&quot;, &quot;comment&quot;, &quot;doctype&quot;, &quot;pi&quot;, &quot;raw&quot;, &quot;root&quot;, &quot;tag&quot; or &quot;text&quot;.</p>

<pre>  # &quot;cdata&quot;
  $dom-&gt;parse('&lt;![CDATA[Test]]&gt;')-&gt;child_nodes-&gt;first-&gt;type;
  # &quot;comment&quot;
  $dom-&gt;parse('&lt;!-- Test --&gt;')-&gt;child_nodes-&gt;first-&gt;type;
  # &quot;doctype&quot;
  $dom-&gt;parse('&lt;!DOCTYPE html&gt;')-&gt;child_nodes-&gt;first-&gt;type;
  # &quot;pi&quot;
  $dom-&gt;parse('&lt;?xml version=&quot;1.0&quot;?&gt;')-&gt;child_nodes-&gt;first-&gt;type;
  # &quot;raw&quot;
  $dom-&gt;parse('&lt;title&gt;Test&lt;/title&gt;')-&gt;at('title')-&gt;child_nodes-&gt;first-&gt;type;
  # &quot;root&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;type;
  # &quot;tag&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')-&gt;type;
  # &quot;text&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')-&gt;child_nodes-&gt;first-&gt;type;
</pre> <h3>val</h3>
<pre>  my $value = $dom-&gt;val;
</pre>
<p>Extract value from form element (such as &quot;button&quot;, &quot;input&quot;, &quot;option&quot;, &quot;select&quot; and &quot;textarea&quot;), or return &quot;undef&quot; if this element has no value. In the case of &quot;select&quot; with &quot;multiple&quot; attribute, find &quot;option&quot; elements with &quot;selected&quot; attribute and return an array reference with all values, or &quot;undef&quot; if none could be found.</p>

<pre>  # &quot;a&quot;
  $dom-&gt;parse('&lt;input name=test value=a&gt;')-&gt;at('input')-&gt;val;
  # &quot;b&quot;
  $dom-&gt;parse('&lt;textarea&gt;b&lt;/textarea&gt;')-&gt;at('textarea')-&gt;val;
  # &quot;c&quot;
  $dom-&gt;parse('&lt;option value=&quot;c&quot;&gt;Test&lt;/option&gt;')-&gt;at('option')-&gt;val;
  # &quot;d&quot;
  $dom-&gt;parse('&lt;select&gt;&lt;option selected&gt;d&lt;/option&gt;&lt;/select&gt;')
    -&gt;at('select')-&gt;val;
  # &quot;e&quot;
  $dom-&gt;parse('&lt;select multiple&gt;&lt;option selected&gt;e&lt;/option&gt;&lt;/select&gt;')
    -&gt;at('select')-&gt;val-&gt;[0];
  # &quot;on&quot;
  $dom-&gt;parse('&lt;input name=test type=checkbox&gt;')-&gt;at('input')-&gt;val;
</pre> <h3>with_roles</h3>
<pre>  my $new_class = Mojo::DOM-&gt;with_roles('Mojo::DOM::Role::One');
  my $new_class = Mojo::DOM-&gt;with_roles('+One', '+Two');
  $dom          = $dom-&gt;with_roles('+One', '+Two');
</pre>
<p>Alias for &quot;with_roles&quot; in Mojo::Base.</p> <h3>wrap</h3>
<pre>  $dom = $dom-&gt;wrap('&lt;div&gt;&lt;/div&gt;');
  $dom = $dom-&gt;wrap(Mojo::DOM-&gt;new);
</pre>
<p>Wrap HTML/XML fragment around this node (for all node types other than &quot;root&quot;), placing it as the last child of the first innermost element.</p>

<pre>  # &quot;&lt;p&gt;123&lt;b&gt;Test&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;b&gt;Test&lt;/b&gt;')-&gt;at('b')-&gt;wrap('&lt;p&gt;123&lt;/p&gt;')-&gt;root;
  # &quot;&lt;div&gt;&lt;p&gt;&lt;b&gt;Test&lt;/b&gt;&lt;/p&gt;123&lt;/div&gt;&quot;
  $dom-&gt;parse('&lt;b&gt;Test&lt;/b&gt;')-&gt;at('b')-&gt;wrap('&lt;div&gt;&lt;p&gt;&lt;/p&gt;123&lt;/div&gt;')-&gt;root;
  # &quot;&lt;p&gt;&lt;b&gt;Test&lt;/b&gt;&lt;/p&gt;&lt;p&gt;123&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;b&gt;Test&lt;/b&gt;')-&gt;at('b')-&gt;wrap('&lt;p&gt;&lt;/p&gt;&lt;p&gt;123&lt;/p&gt;')-&gt;root;
  # &quot;&lt;p&gt;&lt;b&gt;Test&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;/p&gt;')-&gt;at('p')-&gt;child_nodes-&gt;first-&gt;wrap('&lt;b&gt;')-&gt;root;
</pre> <h3>wrap_content</h3>
<pre>  $dom = $dom-&gt;wrap_content('&lt;div&gt;&lt;/div&gt;');
  $dom = $dom-&gt;wrap_content(Mojo::DOM-&gt;new);
</pre>
<p>Wrap HTML/XML fragment around this node's content (for &quot;root&quot; and &quot;tag&quot; nodes), placing it as the last children of the first innermost element.</p>

<pre>  # &quot;&lt;p&gt;&lt;b&gt;123Test&lt;/b&gt;&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;p&gt;Test&lt;p&gt;')-&gt;at('p')-&gt;wrap_content('&lt;b&gt;123&lt;/b&gt;')-&gt;root;
  # &quot;&lt;p&gt;&lt;b&gt;Test&lt;/b&gt;&lt;/p&gt;&lt;p&gt;123&lt;/p&gt;&quot;
  $dom-&gt;parse('&lt;b&gt;Test&lt;/b&gt;')-&gt;wrap_content('&lt;p&gt;&lt;/p&gt;&lt;p&gt;123&lt;/p&gt;');
</pre> <h3>xml</h3>
<pre>  my $bool = $dom-&gt;xml;
  $dom     = $dom-&gt;xml($bool);
</pre>
<p>Disable HTML semantics in parser and activate case-sensitivity, defaults to auto-detection based on XML declarations.</p> <h2>OPERATORS</h2>
<p>Mojo::DOM overloads the following operators.</p> <h3>array</h3>
<pre>  my @nodes = @$dom;
</pre>
<p>Alias for &quot;child_nodes&quot;.</p>

<pre>  # &quot;&lt;!-- Test --&gt;&quot;
  $dom-&gt;parse('&lt;!-- Test --&gt;&lt;b&gt;123&lt;/b&gt;')-&gt;[0];
</pre> <h3>bool</h3>
<pre>  my $bool = !!$dom;
</pre>
<p>Always true.</p> <h3>hash</h3>
<pre>  my %attrs = %$dom;
</pre>
<p>Alias for &quot;attr&quot;.</p>

<pre>  # &quot;test&quot;
  $dom-&gt;parse('&lt;div id=&quot;test&quot;&gt;Test&lt;/div&gt;')-&gt;at('div')-&gt;{id};
</pre> <h3>stringify</h3>
<pre>  my $str = &quot;$dom&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
