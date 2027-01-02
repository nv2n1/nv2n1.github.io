---
title: "HTML::RewriteAttributes::Links(3)"
name: "html-rewriteattributes-links"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-rewriteattributes-links/"
description: "HTML::RewriteAttributes::Links – concise link rewriting"
---

<p>HTML::RewriteAttributes::Links – concise link rewriting</p> <h2>SYNOPSIS</h2>
<pre><code>    # up for some HTML::ResolveLink?
    $html = HTML::RewriteAttributes::Links-&gt;rewrite($html, "http://search.cpan.org");
    # or perhaps HTML::LinkExtor?
    HTML::RewriteAttributes::Links-&gt;rewrite($html, sub {
        my ($tag, $attr, $value) = @_;
        push @links, $value;
        $value;
    });</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::RewriteAttributes::Links&quot; is a special case of HTML::RewriteAttributes for rewriting links.</p>
<p>See HTML::ResolveLink and HTML::LinkExtor for examples of what you can do with this.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>You don't need to call &quot;new&quot; explicitly - it's done in &quot;rewrite&quot;. It takes no arguments.</p> <h3>&quot;rewrite&quot; HTML, (callback|base)[, args] -&gt; HTML</h3>
<p>See the documentation of HTML::RewriteAttributes.</p>
<p>Instead of a callback, you may pass a string. This will mimic the behavior of HTML::ResolveLink -- relative links will be rewritten using the given string as a base URL.</p> <h2>SEE ALSO</h2>
<p>HTML::RewriteAttributes, HTML::Parser, HTML::ResolveLink, HTML::LinkExtor</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008-2024 Best Practical Solutions, LLC. HTML::RewriteAttributes::Links is distributed under the same terms as Perl itself.</p>
