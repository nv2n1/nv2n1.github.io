---
title: "HTML::FormHandler::Widget::Wrapper::Simple(3)"
name: "html-formhandler-widget-wrapper-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-widget-wrapper-simple/"
description: "HTML::FormHandler::Widget::Wrapper::Simple – simple field wrapper"
---

<p>HTML::FormHandler::Widget::Wrapper::Simple – simple field wrapper</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This is the default wrapper role. It will be installed if no other wrapper is specified and widget_wrapper is not set to 'none'.</p><p>Relevant field flags:</p><pre><code>   do_wrapper
   do_label</code></pre><p>If 'do_label' is set and not 'do_wrapper', only the label plus the form element will be rendered.</p><p>Supported 'tags', all set via the 'tags' hashref on the field:</p><pre><code>    wrapper_tag    -- the tag to use in the wrapper, default 'div'
    label_tag      -- tag to use for label (default 'label')
    label_after    -- string to append to label, for example ': ' to append a colon
    before_element -- string that goes right before the element
    after_element  -- string that goes right after the element
    no_errors      -- don't issue error messages on the field
    error_class    -- class for error messages (default 'error_message')
    warning_class  -- class for warning messages (default 'warning_message' )
    no_wrapped_label -- for checkboxes. Don't provide an inner wrapped label
                        (from Base wrapper)</code></pre><p>Example:</p><pre><code>    has_field 'foo' =&gt; ( tags =&gt; { wrapper_tag =&gt; 'span', no_errors =&gt; 1 } );</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
