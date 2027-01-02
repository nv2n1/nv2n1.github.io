---
title: "HTML::Widget::Element::Submit(3)"
name: "html-widget-element-submit"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-submit/"
description: "HTML::Widget::Element::Submit – Submit Element"
---

<p>HTML::Widget::Element::Submit – Submit Element</p> <h2>SYNOPSIS</h2>
<pre><code>    $e = $widget-&gt;element( 'Submit', 'foo' );
    $e-&gt;value('bar');</code></pre><h2>DESCRIPTION</h2>
<p>Submit button element.</p>
<p>Inherits all methods from HTML::Widget::Element::Button.</p>
<p>Automatically sets type to &quot;submit&quot;.</p> <h2>METHODS</h2> <h3>new</h3> <h3>value</h3> <h3>label</h3>
<p>Sets the form field value. Is also used by the browser as the button label.</p>
<p>If not set, the browser will usually display the label as &quot;Submit&quot;.</p>
<p>&quot;label&quot; is an alias for &quot;value&quot;.</p> <h3>retain_default</h3>
<p>If true, overrides the default behaviour, so that after a field is missing from the form submission, the xml output will contain the default value, rather than be empty.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
