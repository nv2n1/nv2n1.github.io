---
title: "HTML::FormHandler::Widget::Wrapper::Bootstrap3(3)"
name: "html-formhandler-widget-wrapper-bootstrap3"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-widget-wrapper-bootstrap3/"
description: "HTML::FormHandler::Widget::Wrapper::Bootstrap3 – Twitter Bootstrap 3.0 field wrapper"
---

<p>HTML::FormHandler::Widget::Wrapper::Bootstrap3 – Twitter Bootstrap 3.0 field wrapper</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<pre><code>Wrapper to implement Bootstrap 3.0 style form element rendering.</code></pre><h2>DESCRIPTION</h2>
<p>Differences from the Bootstrap 2.0 wrapper:</p>

<pre>   The wrapper class is 'form-group' instead of 'control-group'
   The div wrapping the form element does not
       have the 'controls' class. Used for sizing css classes.
   Input prepend &amp; append use different classes
   The input elements have a 'form-control' class
</pre>
<p>Tags supported:</p>

<pre>   label_no_filter -- don't html filter the label
   label_after -- useful for putting a colon, or other trailing formatting
   before_element -- insert tag before input, outside element's control div
   before_element_inside_div -- insert tag before input element, inside control div
   input_prepend -- for Bootstrap 'input-prepend' class
   input_append -- for Bootstrap 'input-append' class
   input_append_button -- 'input-append' with button instead of span
   no_errors -- don't append error to field rendering
   after_element -- insert tag after input element
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
