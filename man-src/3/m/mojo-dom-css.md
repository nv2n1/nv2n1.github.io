---
title: "Mojo::DOM::CSS(3)"
name: "mojo-dom-css"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-dom-css/"
description: "Mojo::DOM::CSS – CSS selector engine"
---

<p>Mojo::DOM::CSS – CSS selector engine</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::DOM::CSS;
  # Select elements from DOM tree
  my $css = Mojo::DOM::CSS-&gt;new(tree =&gt; $tree);
  my $elements = $css-&gt;select('h1, h2, h3');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::DOM::CSS is the CSS selector engine used by Mojo::DOM, based on the HTML Living Standard &lt;https://html.spec.whatwg.org&gt; and Selectors Level 3 &lt;https://www.w3.org/TR/css3-selectors/&gt;.</p> <h2>SELECTORS</h2>
<p>All CSS selectors that make sense for a standalone parser are supported.</p> <h3>*</h3>
<p>Any element.</p>

<pre>  my $all = $css-&gt;select('*');
</pre> <h3>E</h3>
<p>An element of type &quot;E&quot;.</p>

<pre>  my $title = $css-&gt;select('title');
</pre> <h3>E[foo]</h3>
<p>An &quot;E&quot; element with a &quot;foo&quot; attribute.</p>

<pre>  my $links = $css-&gt;select('a[href]');
</pre> <h3>E[foo=&quot;bar&quot;]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value is exactly equal to &quot;bar&quot;.</p>

<pre>  my $case_sensitive = $css-&gt;select('input[type=&quot;hidden&quot;]');
  my $case_sensitive = $css-&gt;select('input[type=hidden]');
</pre> <h3>E[foo=&quot;bar&quot; i]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value is exactly equal to any (ASCII-range) case-permutation of &quot;bar&quot;. Note that this selector is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  my $case_insensitive = $css-&gt;select('input[type=&quot;hidden&quot; i]');
  my $case_insensitive = $css-&gt;select('input[type=hidden i]');
  my $case_insensitive = $css-&gt;select('input[class~=&quot;foo&quot; i]');
</pre>
<p>This selector is part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress.</p> <h3>E[foo=&quot;bar&quot; s]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value is exactly and case-sensitively equal to &quot;bar&quot;. Note that this selector is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  my $case_sensitive = $css-&gt;select('input[type=&quot;hidden&quot; s]');
</pre>
<p>This selector is part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress.</p> <h3>E[foo~=&quot;bar&quot;]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value is a list of whitespace-separated values, one of which is exactly equal to &quot;bar&quot;.</p>

<pre>  my $foo = $css-&gt;select('input[class~=&quot;foo&quot;]');
  my $foo = $css-&gt;select('input[class~=foo]');
</pre> <h3>E[foo^=&quot;bar&quot;]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value begins exactly with the string &quot;bar&quot;.</p>

<pre>  my $begins_with = $css-&gt;select('input[name^=&quot;f&quot;]');
  my $begins_with = $css-&gt;select('input[name^=f]');
</pre> <h3>E[foo$=&quot;bar&quot;]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value ends exactly with the string &quot;bar&quot;.</p>

<pre>  my $ends_with = $css-&gt;select('input[name$=&quot;o&quot;]');
  my $ends_with = $css-&gt;select('input[name$=o]');
</pre> <h3>E[foo*=&quot;bar&quot;]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute value contains the substring &quot;bar&quot;.</p>

<pre>  my $contains = $css-&gt;select('input[name*=&quot;fo&quot;]');
  my $contains = $css-&gt;select('input[name*=fo]');
</pre> <h3>E[foo|=&quot;en&quot;]</h3>
<p>An &quot;E&quot; element whose &quot;foo&quot; attribute has a hyphen-separated list of values beginning (from the left) with &quot;en&quot;.</p>

<pre>  my $english = $css-&gt;select('link[hreflang|=en]');
</pre> <h3>E:root</h3>
<p>An &quot;E&quot; element, root of the document.</p>

<pre>  my $root = $css-&gt;select(':root');
</pre> <h3>E:nth-child(n)</h3>
<p>An &quot;E&quot; element, the &quot;n-th&quot; child of its parent.</p>

<pre>  my $third = $css-&gt;select('div:nth-child(3)');
  my $odd   = $css-&gt;select('div:nth-child(odd)');
  my $even  = $css-&gt;select('div:nth-child(even)');
  my $top3  = $css-&gt;select('div:nth-child(-n+3)');
</pre> <h3>E:nth-last-child(n)</h3>
<p>An &quot;E&quot; element, the &quot;n-th&quot; child of its parent, counting from the last one.</p>

<pre>  my $third    = $css-&gt;select('div:nth-last-child(3)');
  my $odd      = $css-&gt;select('div:nth-last-child(odd)');
  my $even     = $css-&gt;select('div:nth-last-child(even)');
  my $bottom3  = $css-&gt;select('div:nth-last-child(-n+3)');
</pre> <h3>E:nth-of-type(n)</h3>
<p>An &quot;E&quot; element, the &quot;n-th&quot; sibling of its type.</p>

<pre>  my $third = $css-&gt;select('div:nth-of-type(3)');
  my $odd   = $css-&gt;select('div:nth-of-type(odd)');
  my $even  = $css-&gt;select('div:nth-of-type(even)');
  my $top3  = $css-&gt;select('div:nth-of-type(-n+3)');
</pre> <h3>E:nth-last-of-type(n)</h3>
<p>An &quot;E&quot; element, the &quot;n-th&quot; sibling of its type, counting from the last one.</p>

<pre>  my $third    = $css-&gt;select('div:nth-last-of-type(3)');
  my $odd      = $css-&gt;select('div:nth-last-of-type(odd)');
  my $even     = $css-&gt;select('div:nth-last-of-type(even)');
  my $bottom3  = $css-&gt;select('div:nth-last-of-type(-n+3)');
</pre> <h3>E:first-child</h3>
<p>An &quot;E&quot; element, first child of its parent.</p>

<pre>  my $first = $css-&gt;select('div p:first-child');
</pre> <h3>E:last-child</h3>
<p>An &quot;E&quot; element, last child of its parent.</p>

<pre>  my $last = $css-&gt;select('div p:last-child');
</pre> <h3>E:first-of-type</h3>
<p>An &quot;E&quot; element, first sibling of its type.</p>

<pre>  my $first = $css-&gt;select('div p:first-of-type');
</pre> <h3>E:last-of-type</h3>
<p>An &quot;E&quot; element, last sibling of its type.</p>

<pre>  my $last = $css-&gt;select('div p:last-of-type');
</pre> <h3>E:only-child</h3>
<p>An &quot;E&quot; element, only child of its parent.</p>

<pre>  my $lonely = $css-&gt;select('div p:only-child');
</pre> <h3>E:only-of-type</h3>
<p>An &quot;E&quot; element, only sibling of its type.</p>

<pre>  my $lonely = $css-&gt;select('div p:only-of-type');
</pre> <h3>E:empty</h3>
<p>An &quot;E&quot; element that has no children (including text nodes).</p>

<pre>  my $empty = $css-&gt;select(':empty');
</pre> <h3>E:any-link</h3>
<p>Alias for &quot;E:link&quot;. Note that this selector is <b>EXPERIMENTAL</b> and might change without warning! This selector is part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress.</p> <h3>E:link</h3>
<p>An &quot;E&quot; element being the source anchor of a hyperlink of which the target is not yet visited (&quot;:link&quot;) or already visited (&quot;:visited&quot;). Note that Mojo::DOM::CSS is not stateful, therefore &quot;:any-link&quot;, &quot;:link&quot; and &quot;:visited&quot; yield exactly the same results.</p>

<pre>  my $links = $css-&gt;select(':any-link');
  my $links = $css-&gt;select(':link');
  my $links = $css-&gt;select(':visited');
</pre> <h3>E:visited</h3>
<p>Alias for &quot;E:link&quot;.</p> <h3>E:scope</h3>
<p>An &quot;E&quot; element being a designated reference element. Note that this selector is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  my $scoped = $css-&gt;select('a:not(:scope &gt; a)');
  my $scoped = $css-&gt;select('div :scope p');
  my $scoped = $css-&gt;select('~ p');
</pre>
<p>This selector is part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress.</p> <h3>E:checked</h3>
<p>A user interface element &quot;E&quot; which is checked (for instance a radio-button or checkbox).</p>

<pre>  my $input = $css-&gt;select(':checked');
</pre> <h3>E.warning</h3>
<p>An &quot;E&quot; element whose class is &quot;warning&quot;.</p>

<pre>  my $warning = $css-&gt;select('div.warning');
</pre> <h3>E#myid</h3>
<p>An &quot;E&quot; element with &quot;ID&quot; equal to &quot;myid&quot;.</p>

<pre>  my $foo = $css-&gt;select('div#foo');
</pre> <h3>E:not(s1, s2)</h3>
<p>An &quot;E&quot; element that does not match either compound selector &quot;s1&quot; or compound selector &quot;s2&quot;. Note that support for compound selectors is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  my $others = $css-&gt;select('div p:not(:first-child, :last-child)');
</pre>
<p>Support for compound selectors was added as part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress.</p> <h3>E:is(s1, s2)</h3>
<p>An &quot;E&quot; element that matches compound selector &quot;s1&quot; and/or compound selector &quot;s2&quot;. Note that this selector is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  my $headers = $css-&gt;select(':is(section, article, aside, nav) h1');
</pre>
<p>This selector is part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress.</p> <h3>E:has(rs1, rs2)</h3>
<p>An &quot;E&quot; element, if either of the relative selectors &quot;rs1&quot; or &quot;rs2&quot;, when evaluated with &quot;E&quot; as the :scope elements, match an element. Note that this selector is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  my $link = $css-&gt;select('a:has(&gt; img)');
</pre>
<p>This selector is part of Selectors Level 4 &lt;https://dev.w3.org/csswg/selectors-4&gt;, which is still a work in progress. Also be aware that this feature is currently marked &quot;at-risk&quot;, so there is a high chance that it will get removed completely.</p> <h3>E:text(string_or_regex)</h3>
<p>An &quot;E&quot; element containing text content that substring matches &quot;string_or_regex&quot; case-insensitively or that regex matches &quot;string_or_regex&quot;. For regular expressions use the format :text(/.../). Note that this selector is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  # Substring match
  my $login = $css-&gt;select(':text(Log in)');
  # Regex match
  my $login = $css-&gt;select(':text(/Log ?in/)');
  # Regex match (case-insensitive)
  my $login = $css-&gt;select(':text(/(?i:Log ?in)/)');
</pre>
<p>This is a custom selector for Mojo::DOM and not part of any spec.</p> <h3>A|E</h3>
<p>An &quot;E&quot; element that belongs to the namespace alias &quot;A&quot; from CSS Namespaces Module Level 3 &lt;https://www.w3.org/TR/css-namespaces-3/&gt;. Key/value pairs passed to selector methods are used to declare namespace aliases.</p>

<pre>  my $elem = $css-&gt;select('lq|elem', lq =&gt; 'http://example.com/q-markup');
</pre>
<p>Using an empty alias searches for an element that belongs to no namespace.</p>

<pre>  my $div = $c-&gt;select('|div');
</pre> <h3>E F</h3>
<p>An &quot;F&quot; element descendant of an &quot;E&quot; element.</p>

<pre>  my $headlines = $css-&gt;select('div h1');
</pre> <h3>E &gt; F</h3>
<p>An &quot;F&quot; element child of an &quot;E&quot; element.</p>

<pre>  my $headlines = $css-&gt;select('html &gt; body &gt; div &gt; h1');
</pre> <h3>E + F</h3>
<p>An &quot;F&quot; element immediately preceded by an &quot;E&quot; element.</p>

<pre>  my $second = $css-&gt;select('h1 + h2');
</pre> <h3>E ~ F</h3>
<p>An &quot;F&quot; element preceded by an &quot;E&quot; element.</p>

<pre>  my $second = $css-&gt;select('h1 ~ h2');
</pre> <h3>E, F, G</h3>
<p>Elements of type &quot;E&quot;, &quot;F&quot; and &quot;G&quot;.</p>

<pre>  my $headlines = $css-&gt;select('h1, h2, h3');
</pre> <h3>E[foo=bar][bar=baz]</h3>
<p>An &quot;E&quot; element whose attributes match all following attribute selectors.</p>

<pre>  my $links = $css-&gt;select('a[foo^=b][foo$=ar]');
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::DOM::CSS implements the following attributes.</p> <h3>tree</h3>
<pre>  my $tree = $css-&gt;tree;
  $css     = $css-&gt;tree(['root']);
</pre>
<p>Document Object Model. Note that this structure should only be used very carefully since it is very dynamic.</p> <h2>METHODS</h2>
<p>Mojo::DOM::CSS inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>matches</h3>
<pre>  my $bool = $css-&gt;matches('head &gt; title');
  my $bool = $css-&gt;matches('svg|line', svg =&gt; 'http://www.w3.org/2000/svg');
</pre>
<p>Check if first node in &quot;tree&quot; matches the CSS selector. Trailing key/value pairs can be used to declare xml namespace aliases.</p> <h3>select</h3>
<pre>  my $results = $css-&gt;select('head &gt; title');
  my $results = $css-&gt;select('svg|line', svg =&gt; 'http://www.w3.org/2000/svg');
</pre>
<p>Run CSS selector against &quot;tree&quot;. Trailing key/value pairs can be used to declare xml namespace aliases.</p> <h3>select_one</h3>
<pre>  my $result = $css-&gt;select_one('head &gt; title');
  my $result =
    $css-&gt;select_one('svg|line', svg =&gt; 'http://www.w3.org/2000/svg');
</pre>
<p>Run CSS selector against &quot;tree&quot; and stop as soon as the first node matched. Trailing key/value pairs can be used to declare xml namespace aliases.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_DOM_CSS_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_DOM_CSS_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
