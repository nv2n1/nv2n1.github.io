---
title: "HTML::FormHandler::Render::RepeatableJs(3)"
name: "html-formhandler-render-repeatablejs"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-render-repeatablejs/"
description: "HTML::FormHandler::Render::RepeatableJs"
---

<p>HTML::FormHandler::Render::RepeatableJs – role providing method to construct repeatable javascript</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Creates jQuery javascript to add and delete repeatable elements.</p><p>Note: This is still EXPERIMENTAL. This is an EXAMPLE. Changes are very likely to occur. Javascript is not guaranteed to be best practice. It will not work on all rendered repeatables (requires wrapper with id). It is strongly suggested that you make your own role if you use it. Then you can modify it as needed. Or just write out the rep_ data to javascript variables, and write the function in javascript. This function uses a plain javascript confirmation dialog. You almost certainly want to do something else. This javascript depends on the Repeatable field having a 'controls' div class in order to position the new elements. Use the Bootstrap wrapper or the 'controls_div' tag on the Simple wrapper.</p><p>A role to be used in a Form Class:</p><pre><code>    package MyApp::Form::Test;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    with 'HTML::FormHandler::Render::RepeatableJs';
    ...</code></pre><h3>DESCRIPTION</h3><p>This contains one method, 'render_repeatable_js'. It's designed to be used in a template, something like:</p><pre><code>    [% WRAPPER "wrapper.tt" %]
    [% form.render_repeatable_js %]
    &lt;h1&gt;Editing Object .... &lt;/h1&gt;
    [% form.render %]
    [% END -%]</code></pre><p>It will render javascript which can be used with the AddElement field, and setting the 'setup_for_js' flag in the Repeatable field to add the ability to dynamically add a new repeatable element in a form.</p><p>Note: this code is provided as an example. You may need to write your own javascript function if your situation is different.</p><p>Some of the extra information (level) in this function is in preparation for handling nested repeatables, but it's not supported yet.</p><p>This function operates on HTML elements that have the id of the repeatable element. That requires that the wrapper have the repeatable instance ID (now rendered by default). If you don't have wrappers around your repeatable elements, this won't work.</p><p>See HTML::FormHandler::Field::AddElement for an example of rendering an HTML element that can be used to provide the AddElement button. See that field for the requirements for the add HTML.</p><p>See HTML::FormHandler::Field::RmElement for an example of rendering an HTML element that can be used to provide a 'remove' button. See that field for the requirements for the remove HTML.</p><h2>NAME</h2>
<p>HTML::FormHandler::Render::RepeatableJs</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
