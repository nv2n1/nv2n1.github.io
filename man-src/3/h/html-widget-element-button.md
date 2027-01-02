---
title: "HTML::Widget::Element::Button(3)"
name: "html-widget-element-button"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-button/"
description: "HTML::Widget::Element::Button – Button Element"
---

<p>HTML::Widget::Element::Button – Button Element</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = $widget-&gt;element( 'Button', 'foo' );
    $e-&gt;value('bar');</code></pre><h2>DESCRIPTION</h2>
<p>Button Element.</p> <h2>METHODS</h2> <h3>new</h3> <h3>value</h3> <h3>label</h3>
<p>The value of this Button element. Is also used by the browser as the button label.</p>
<p>&quot;label&quot; is an alias for &quot;value&quot;.</p> <h3>content</h3>
<p>If set, the element will use a &quot;button&quot; tag rather than an &quot;input&quot; tag.</p>
<p>The value of &quot;content&quot; will be used between the &quot;button&quot; tags, unescaped. This means that any html markup may be used to display the button.</p> <h3>type</h3>
<p>Valid values are &quot;button&quot;, &quot;submit&quot;, &quot;reset&quot; and &quot;image&quot;.</p> <h3>src</h3>
<p>If set, the element will be rendered as an image button, using this url as the image.</p>
<p>Automatically sets &quot;type&quot; to &quot;image&quot;.</p> <h3>retain_default</h3>
<p>If true, overrides the default behaviour, so that after a field is missing from the form submission, the xml output will contain the default value, rather than be empty.</p> <h3>render</h3> <h3>containerize</h3> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
