---
title: "HTML::Widget::Filter(3)"
name: "html-widget-filter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-filter/"
description: "HTML::Widget::Filter – Filter Base Class"
---

<p>HTML::Widget::Filter – Filter Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = $widget-&gt;filter( $type, @names );
    $c-&gt;names(@names);</code></pre><h2>DESCRIPTION</h2>
<p>Filter Base Class.</p> <h2>METHODS</h2> <h3>filter</h3>
<p>Arguments: $value</p>
<p>Return Value: $filtered_value</p>
<p>FIlter given value.</p> <h3>init</h3>
<p>Arguments: $widget</p>
<p>Called once when <b>process()</b> gets called for the first time.</p> <h3>names</h3>
<p>Arguments: @names</p>
<p>Return Value: @names</p>
<p>Contains names of params to filter.</p> <h3>prepare</h3>
<p>Arguments: $widget</p>
<p>Called whenever <b>process()</b> gets called.</p> <h3>process</h3>
<p>Arguments: \%params, \@uploads</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
