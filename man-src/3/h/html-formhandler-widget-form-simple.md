---
title: "HTML::FormHandler::Widget::Form::Simple(3)"
name: "html-formhandler-widget-form-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-widget-form-simple/"
description: "HTML::FormHandler::Widget::Form::Simple – widget to render a form with divs"
---

<p>HTML::FormHandler::Widget::Form::Simple – widget to render a form with divs</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<pre><code>Role to apply to form objects to allow rendering. This rendering role is applied to HTML::FormHandler by default. It supports block rendering. (HTML::FormHandler::Blocks, HTML::FormHandler::Widget::Block)</code></pre><p>Relevant flags:</p><pre><code>    do_form_wrapper - put a wrapper around the form</code></pre><p>If the wrapper_tag is a 'fieldset' (default if not specified) the wrapper goes inside the form tags (because it's not valid to put it outside of them). If the wrapper_tag is something else, it will go around the form tags. If you're doing one kind of wrapper and want another one, you can achieve that result by using the 'before'/'after' tags or the 'after_start'/'before_end' tags.</p><p>Supported tags:</p><pre><code>    wrapper_tag -- tag for form wrapper; default 'fieldset'
    before
    after
    after_start
    before_end
    messages_wrapper_class -- default 'form_messages'
    error_class -- default 'error_message'
    error_message -- message to issue when form contains errors
    success_class -- default 'success_message'
    success_message -- message to issue when form was submitted successfully</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
