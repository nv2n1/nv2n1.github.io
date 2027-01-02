---
title: "HTML::Widget::Constraint(3)"
name: "html-widget-constraint"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-constraint/"
description: "HTML::Widget::Constraint – Constraint Base Class"
---

<p>HTML::Widget::Constraint – Constraint Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = $widget-&gt;constraint( $type, @names );
    $c-&gt;message('Validation error.');
    $c-&gt;names(@names);
    $c-&gt;not(1);</code></pre><h2>DESCRIPTION</h2>
<p>Constraint Base Class.</p> <h2>METHODS</h2> <h3>default_message</h3>
<p>Arguments: $message</p>
<p>Return Value: $message</p>
<p>Default error message for failing constraints.</p> <h3>init</h3>
<p>Arguments: $widget</p>
<p>Called once when <b>process()</b> gets called for the first time.</p> <h3>javascript</h3>
<p>Arguments: $id</p>
<p>Should return JavaScript for client side validation and the like.</p> <h3>msg</h3> <h3>message</h3>
<p>Arguments: $message</p>
<p>Contains the validation error message.</p> <h3>mk_message</h3>
<p>Arguments: $message</p>
<p>Returns a validation error message.</p> <h3>names</h3>
<p>Arguments: @names</p>
<p>Return Value: @names</p>
<p>Contains names of params to test.</p> <h3>not</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>Negate constraint.</p> <h3>prepare</h3>
<p>Arguments: $widget</p>
<p>Called every time <b>process()</b> gets called.</p> <h3>process</h3>
<p>Arguments: $widget, $params, \@uploads</p>
<p>Return Value: \@errors</p>
<p>Validates params and returns a arrayref containing HTML::Widget::Error objects representing failed constraints.</p> <h3>process_js</h3>
<p>Arguments: $id</p>
<p>Returns a hashref containing JavaScripts for client side validation and the like.</p> <h3>render_errors</h3>
<p>Arguments: @names</p>
<p>A list of element names for which an error should be displayed.</p>
<p>If this is not set, the default behaviour is for the error to be displayed for all of the Constraint's named elements.</p> <h3>validate</h3>
<p>Arguments: $value</p>
<p>Return Value: $bool</p>
<p>Validates a value and returns 1 or 0.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
