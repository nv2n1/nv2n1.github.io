---
title: "HTML::Widget::Constraint::Regex(3)"
name: "html-widget-constraint-regex"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-constraint-regex/"
description: "HTML::Widget::Constraint::Regex – Regex Constraint"
---

<p>HTML::Widget::Constraint::Regex – Regex Constraint</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = $widget-&gt;constraint( 'Regex', 'foo' );
    $c-&gt;regex(qr/^\w+$/);</code></pre><h2>DESCRIPTION</h2>
<p>Regex Constraint.</p>
<p>The Regex constraint always allows an &quot;undef&quot; value or an empty string. If you don't want this behaviour, also use the HTML::Widget::Constraint::All.</p> <h2>METHODS</h2> <h3>regex</h3>
<p>Arguments: qr/ regex /</p> <h3>validate</h3> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
