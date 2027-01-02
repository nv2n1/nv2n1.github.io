---
title: "HTML::Widget::Filter::HTMLStrip(3)"
name: "html-widget-filter-htmlstrip"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-filter-htmlstrip/"
description: "HTML::Widget::Filter::HTMLStrip – HTML Strip Filter"
---

<p>HTML::Widget::Filter::HTMLStrip – HTML Strip Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = $widget-&gt;filter( 'HTMLStrip', 'foo' )-&gt;allow( 'br', 'a' );</code></pre><h2>DESCRIPTION</h2>
<p>HTML Strip Filter.</p> <h2>METHODS</h2> <h3>allow</h3>
<p>Accepts a list of HTML tags which shouldn't be stripped</p> <h3>filter</h3> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato@gmail.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
