---
title: "HTML::FormHandler::Widget::Theme::Bootstrap3(3)"
name: "html-formhandler-widget-theme-bootstrap3"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-widget-theme-bootstrap3/"
description: "HTML::FormHandler::Widget::Theme::Bootstrap3 – sample Bootstrap3 theme"
---

<p>HTML::FormHandler::Widget::Theme::Bootstrap3 – sample Bootstrap3 theme</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Also see HTML::FormHandler::Manual::Rendering.</p><p>Sample Bootstrap3 theme role. Can be applied to your subclass of HTML::FormHandler. Sets the widget wrapper to 'Bootstrap3' and renders form messages using Bootstrap3 formatting and classes.</p><p>There is an example app using Bootstrap3 at http://github.com/gshank/formhandler-example.</p><p>This is a lightweight example of what you could do in your own custom Bootstrap3 theme. The heavy lifting is done by the Bootstrap3 wrapper, HTML::FormHandler::Widget::Wrapper::Bootstrap3, which you can use by itself in your form with:</p><pre><code>    has '+widget_wrapper' =&gt; ( default =&gt; 'Bootstrap3' );</code></pre><p>It also uses HTML::FormHandler::Widget::Theme::BootstrapFormMessages to render the form messages in a Bootstrap style:</p><pre><code>   &lt;div class="alert alert-danger"&gt;
       &lt;span class="error_message"&gt;....&lt;/span&gt;
   &lt;/div&gt;</code></pre><p>By default this does 'form-horizontal' with 'build_form_element_class'. Implement your own sub to use 'form-vertical':</p><pre><code>   sub build_form_element_class { ['form-vertical'] }</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
