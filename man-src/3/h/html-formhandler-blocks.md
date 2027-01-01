---
title: "HTML::FormHandler::Blocks(3)"
name: "html-formhandler-blocks"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-blocks/"
description: "HTML::FormHandler::Blocks – arrange form layout using blocks"
---

<p>HTML::FormHandler::Blocks – arrange form layout using blocks</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This is a role which provides the ability to render your form in arbitrary 'blocks', instead of by fields. This role is included by default in HTML::FormHandler.</p><pre><code>    package MyApp::Form;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    sub build_render_list {[ 'foo', 'fset' ]}
    has_field 'foo';
    has_field 'bar';
    has_field 'nox';
    has_block 'fset' =&gt; ( tag =&gt; 'fieldset', render_list =&gt; ['bar', 'nox'] );;
    ....
    $form-&gt;render;</code></pre><p>Blocks live in the HTML::FormHandler::Widget::Block:: namespace. The default, non-typed block is HTML::FormHandler::Widget::Block. Provide a type for custom blocks:</p><pre><code>    has_block 'my_block' =&gt; ( type =&gt; 'CustomBlock', render_list =&gt; [...] );</code></pre><p>You can also build blocks with a 'block_list' attribute, or the builder for it, 'build_block_list'.</p><p>Rendering with blocks is supported by the rendering widgets. Render::Simple doesn't do it, though it would be possible to make your own custom renderer.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
