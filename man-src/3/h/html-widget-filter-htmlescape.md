---
title: "HTML::Widget::Filter::HTMLEscape(3)"
name: "html-widget-filter-htmlescape"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-filter-htmlescape/"
description: "HTML::Widget::Filter::HTMLEscape – HTML Escaping Filter"
---

<p>HTML::Widget::Filter::HTMLEscape – HTML Escaping Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = $widget-&gt;filter( 'HTMLEscape', 'foo' );</code></pre><h2>DESCRIPTION</h2>
<p>HTML Escaping Filter.</p> <h2>METHODS</h2> <h3>filter</h3> <h2>BUGS</h2>
<p>HTML::Element now checks for, and refuses to escape already-escaped characters. This means that if you wish to double-escape characters, you must now do it yourself.</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato@gmail.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
