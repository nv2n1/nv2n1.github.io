---
title: "HTML::Widget::Element::Reset(3)"
name: "html-widget-element-reset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-reset/"
description: "HTML::Widget::Element::Reset – Reset Element"
---

<p>HTML::Widget::Element::Reset – Reset Element</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = $widget-&gt;element( 'Reset', 'foo' );
    $e-&gt;value('bar');</code></pre><h2>DESCRIPTION</h2>
<p>Reset button element.</p>
<p>Inherits all methods from HTML::Widget::Element::Button.</p>
<p>Automatically sets type to &quot;reset&quot;.</p> <h2>METHODS</h2> <h3>new</h3> <h3>label</h3> <h3>value</h3>
<p>Sets the form field value. Is also used by the browser as the button label.</p>
<p>If not set, the browser will usually display the label as &quot;Reset&quot;.</p>
<p>&quot;label&quot; is an alias for &quot;value&quot;.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element::Button, HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
