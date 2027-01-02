---
title: "HTML::Widget::Filter::Callback(3)"
name: "html-widget-filter-callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-filter-callback/"
description: "HTML::Widget::Filter::Callback – Lower Case Filter"
---

<p>HTML::Widget::Filter::Callback – Lower Case Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = $widget-&gt;filter( 'Callback', 'foo' )-&gt;callback(sub {
        my $value=shift;
        $value =~ s/before/after/g;
        return $value;
    });</code></pre><h2>DESCRIPTION</h2>
<p>Callback Filter.</p>  <h2>callback</h2>
<p>Argument: \&amp;callback</p>
<p>Define the callback to be used for filter.</p>
<p>&quot;cb&quot; is an alias for &quot;callback&quot;.</p> <h3>filter</h3> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato@gmail.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
