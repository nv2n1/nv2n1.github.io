---
title: "HTML::Widget::Constraint::Callback(3)"
name: "html-widget-constraint-callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-constraint-callback/"
description: "HTML::Widget::Constraint::Callback – Callback Constraint"
---

<p>HTML::Widget::Constraint::Callback – Callback Constraint</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = $widget-&gt;constraint( 'Callback', 'foo' )-&gt;callback(sub { 
        my $value=shift;
        return 1;
    });</code></pre><h2>DESCRIPTION</h2>
<p>A callback constraint which will only be run once for each submitted value of each named field.</p> <h2>METHODS</h2> <h3>callback</h3> <h3>cb</h3>
<p>Arguments: \&amp;callback</p>
<p>Define the callback to be used for validation.</p>
<p>&quot;cb&quot; is an alias for &quot;callback&quot;.</p> <h3>validate</h3>
<p>perform the actual validation.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p>
<p>Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
