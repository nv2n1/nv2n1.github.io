---
title: "HTML::FormHandler::Widget::Block(3)"
name: "html-formhandler-widget-block"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-widget-block/"
description: "HTML::FormHandler::Widget::Block – base block renderer"
---

<p>HTML::FormHandler::Widget::Block – base block renderer</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Base block renderer to be used with HTML::FormHandler::Blocks.</p><pre><code>    has_block 'my_fieldset' =&gt; ( tag =&gt; 'fieldset',
        render_list =&gt; ['bar'], label =&gt; 'My Special Bar' );</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>render_list</dt> 
<dd>List of names of objects to render (fields and blocks)</dd> 
<dt>build_render_list_method</dt> 
<dd>Coderef for constructing the list of names of objects to render (fields and blocks)</dd> 
<dt>tag</dt> 
<dd>HTML tag for this block. Default 'div'.</dd> 
<dt>class</dt> 
<dd>Arrayref of classes for the HTML element.</dd> 
<dt>attr</dt> 
<dd>Other attributes for the HTML element.</dd> 
<dt>label_tag</dt> 
<dd>Tag to use for the label. Default: 'span'; default for 'fieldset' is 'legend'.</dd> 
<dt>label_class</dt> 
<dd>Classes for the label.</dd> 
<dt>label</dt> 
<dd>Label string. Will be localized.</dd>
</dl> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
