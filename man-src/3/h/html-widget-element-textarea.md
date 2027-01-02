---
title: "HTML::Widget::Element::Textarea(3)"
name: "html-widget-element-textarea"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-textarea/"
description: "HTML::Widget::Element::Textarea – Textarea Element"
---

<p>HTML::Widget::Element::Textarea – Textarea Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'Textarea', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;cols(30);
    $e-&gt;rows(40);
    $e-&gt;value('bar');
    $e-&gt;wrap('wrap');</code></pre><h2>DESCRIPTION</h2>
<p>Textarea Element.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create new textarea with default size of 20 rows and 40 columns</p> <h3>containerize</h3> <h3>label</h3> <h3>value</h3> <h3>cols</h3> <h3>rows</h3> <h3>wrap</h3> <h3>retain_default</h3>
<p>If true, overrides the default behaviour, so that after a field is missing from the form submission, the xml output will contain the default value, rather than be empty.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
