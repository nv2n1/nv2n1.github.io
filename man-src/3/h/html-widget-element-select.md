---
title: "HTML::Widget::Element::Select(3)"
name: "html-widget-element-select"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-select/"
description: "HTML::Widget::Element::Select – Select Element"
---

<p>HTML::Widget::Element::Select – Select Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'Select', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;size(23);
    $e-&gt;options( foo =&gt; 'Foo', bar =&gt; 'Bar' );
    $e-&gt;selected(qw/foo bar/);
    $e-&gt;constrain_options(1);</code></pre><h2>DESCRIPTION</h2>
<p>Select Element.</p>
<p>As of version 1.09, an In constraint is no longer automatically added to Select elements. Use &quot;constrain_options&quot; to provide this functionality.</p> <h2>METHODS</h2> <h3>comment</h3>
<p>Add a comment to this Element's label.</p> <h3>label</h3>
<p>This label will be placed next to your Element.</p> <h3>size</h3>
<p>If set to 1, the select element is displayed as a pop-up menu, otherwise the element is displayed as a list box, with the size determining the display height in rows. The default size is 1.</p> <h3>multiple</h3>
<pre>    $widget-&gt;element( 'Select', 'foo' )-&gt;multiple( 1 );
</pre>
<p>If the multiple attribute is set, the select element is rendered as a list box, and the user may select multiple options.</p>
<p>If the size is not set, the default size (height) is the number of elements. If the size is set to 1, the element is rendered as a pop-up menu.</p> <h3>options</h3>
<p>A list of options in key =&gt; value format. Each key is the unique id of an option tag, and its corresponding value is the text displayed in the element.</p> <h3>selected</h3> <h3>value</h3>
<p>A list of keys (unique option ids) which will be pre-set to &quot;selected&quot;. Can also be addressed as value for consistency with the other elements</p>
<p>&quot;value&quot; is an alias for &quot;selected&quot;.</p> <h3>constrain_options</h3> <h3>constrain_values</h3>
<p>If true, an In constraint will automatically be added to the widget, using the key names from &quot;options&quot;.</p>
<p>&quot;constrain_values&quot; is an alias for &quot;constrain_options&quot;.</p> <h3>retain_default</h3>
<p>If true, overrides the default behaviour, so that after a field is missing from the form submission, the xml output will contain the default value, rather than be empty.</p> <h3>prepare</h3> <h3>process</h3> <h3>containerize</h3> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
