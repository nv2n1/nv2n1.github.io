---
title: "HTML::Widget::Element::Fieldset(3)"
name: "html-widget-element-fieldset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-fieldset/"
description: "HTML::Widget::Element::Fieldset – Fieldset Element"
---

<p>HTML::Widget::Element::Fieldset – Fieldset Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $fs = $widget-&gt;element( 'Fieldset', 'address' );
    $fs-&gt;element( 'Textfield', 'street' );
    $fs-&gt;element( 'Textfield', 'town' );</code></pre><h2>DESCRIPTION</h2>
<p>Fieldset Element. Container element creating a fieldset which can contain other Elements.</p> <h2>METHODS</h2> <h3>new</h3> <h3>legend</h3>
<p>Set a legend for this fieldset.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Michael Gray, &quot;mjg@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
