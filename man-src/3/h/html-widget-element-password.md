---
title: "HTML::Widget::Element::Password(3)"
name: "html-widget-element-password"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-password/"
description: "HTML::Widget::Element::Password – Password Element"
---

<p>HTML::Widget::Element::Password – Password Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'Password', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;fill(1);
    $e-&gt;label('Foo');
    $e-&gt;size(23);
    $e-&gt;value('bar');</code></pre><h2>DESCRIPTION</h2>
<p>Password Element.</p> <h2>METHODS</h2> <h3>retain_default</h3>
<p>If true, overrides the default behaviour, so that after a field is missing from the form submission, the xml output will contain the default value, rather than be empty.</p> <h3>containerize</h3> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
