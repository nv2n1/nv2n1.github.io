---
title: "HTML::Widget::Element::NullContainer(3)"
name: "html-widget-element-nullcontainer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-nullcontainer/"
description: "HTML::Widget::Element::NullContainer – Null Container Element"
---

<p>HTML::Widget::Element::NullContainer – Null Container Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'NullContainer');
    $e-&gt;element('Textfield', 'bar');</code></pre><h2>DESCRIPTION</h2>
<p>NullContainer Level Element. Base class for HTML::Widget::Element::Block May also be useful for canned subwidgets.</p>
<p>See HTML::Widget::Element::Block for documentation of most methods.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Sets &quot;allow_filter&quot; in HTML::Widget::Element to false, so that filters added by &quot;$widget-&gt;filter_all&quot; won't be applied to Span elements.</p>
<p>Sets &quot;allow_constraint&quot; in HTML::Widget::Element to false, so that constraints added by &quot;$widget-&gt;constraint_all&quot; won't be applied to Span elements.</p> <h3>elem</h3> <h3>element</h3>
<p>Arguments: $type, $name, \%attributes</p>
<p>Return Value: $element</p>
<p>See &quot;element&quot; in HTML::Widget for details.</p> <h3>push_content</h3> <h3>unshift_content</h3> <h3>containerize</h3> <h3>id</h3> <h3>get_elements</h3> <h3>get_element</h3> <h3>find_elements</h3> <h3>prepare</h3>
<p>See &quot;prepare&quot; in HTML::Widget::Element</p> <h3>init</h3>
<p>See &quot;init&quot; in HTML::Widget::Element</p> <h3>process</h3>
<p>See &quot;process&quot; in HTML::Widget::Element</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Michael Gray, &quot;mjg@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
