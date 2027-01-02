---
title: "HTML::Widget::Constraint::Any(3)"
name: "html-widget-constraint-any"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-constraint-any/"
description: "HTML::Widget::Constraint::Any – Any Constraint"
---

<p>HTML::Widget::Constraint::Any – Any Constraint</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = $widget-&gt;constraint( 'Any', 'foo', 'bar' );</code></pre><h2>DESCRIPTION</h2>
<p>One or more of the named fields must be present.</p> <h2>METHODS</h2> <h3>process</h3> <h3>default_message</h3> <h3>render_errors</h3>
<p>Arguments: @names</p>
<p>A list of element names for which an error should be displayed.</p>
<p>If this is not set, the default behaviour is for the error to be displayed for all of the Constraint's named elements.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
