---
title: "HTML::Widget::Constraint::Equal(3)"
name: "html-widget-constraint-equal"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-constraint-equal/"
description: "HTML::Widget::Constraint::Equal – Equal Constraint"
---

<p>HTML::Widget::Constraint::Equal – Equal Constraint</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = $widget-&gt;constraint( 'Equal', 'foo', 'bar' );</code></pre><h2>DESCRIPTION</h2>
<p>Equal Constraint. All provided elements must be the same. Combine this with the All constraint to make sure all elements are equal.</p> <h2>METHODS</h2> <h3>process</h3> <h3>render_errors</h3>
<p>Arguments: @names</p>
<p>A list of element names for which an error should be displayed.</p>
<p>If this is not set, the default behaviour is for the error to be displayed for all of the Constraint's named elements.</p> <h2>AUTHOR</h2>
<p>Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
