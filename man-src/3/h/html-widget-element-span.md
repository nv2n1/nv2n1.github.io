---
title: "HTML::Widget::Element::Span(3)"
name: "html-widget-element-span"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-span/"
description: "HTML::Widget::Element::Span – Span Element"
---

<p>HTML::Widget::Element::Span – Span Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'Span', 'foo' );
    $e-&gt;content('bar');</code></pre><h2>DESCRIPTION</h2>
<p>Span Element.</p> <h2>METHODS</h2> <h3>content</h3>
<p>&quot;content()&quot; can contain a string, an HTML::Element object, or an array-ref of HTML::Element objects.</p> <h3>containerize</h3> <h3>new</h3>
<p>Sets &quot;allow_filter&quot; in HTML::Widget::Element to false, so that filters added by &quot;$widget-&gt;filter_all&quot; won't be applied to Span elements.</p>
<p>Sets &quot;allow_constraint&quot; in HTML::Widget::Element to false, so that constraints added by &quot;$widget-&gt;constraint_all&quot; won't be applied to Span elements.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
