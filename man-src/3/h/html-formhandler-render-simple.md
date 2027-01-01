---
title: "HTML::FormHandler::Render::Simple(3)"
name: "html-formhandler-render-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-render-simple/"
description: "HTML::FormHandler::Render::Simple – simple rendering role"
---

<p>HTML::FormHandler::Render::Simple – simple rendering role</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This is a Moose role that is an example of a simple rendering routine for HTML::FormHandler. It's here as an example of how to write a custom renderer in one package, if you prefer that to using the widgets. It won't always be updated with improvements by default, because it was becoming a lot of work to update the rendering in multiple places.</p><p>For a 'MyApp::Form::Renderer' which you've created and modified, in your Form class:</p><pre><code>   package MyApp::Form::Silly;
   use Moose;
   extends 'HTML::FormHandler::Model::DBIC';
   with 'MyApp::Form::Renderers';</code></pre><p>In a template:</p><pre><code>   [% form.render %]</code></pre><p>The widgets are rendered with "$field-&gt;render"; rendering routines from a class like this use "$form-&gt;render_field('field_name')" to render individual fields:</p><pre><code>   [% form.render_field( 'title' ) %]</code></pre><h2>DESCRIPTION</h2>
<p>This role provides HTML output routines for the 'widget' types defined in the provided FormHandler fields. Each 'widget' name has a 'widget_$name' method here.</p>
<p>These widget routines output strings with HTML suitable for displaying form fields.</p>
<p>The widget for a particular field can be defined in the form. You can create additional widget routines in your form for custom widgets.</p>
<p>The fill-in-form values ('fif') are cleaned with the 'render_filter' method of the base field class. You can change the filter to suit your own needs: see HTML::FormHandler::Manual::Rendering</p> <h3>render</h3>
<p>To render all the fields in a form in sorted order (using 'sorted_fields' method).</p> <h3>render_start, render_end</h3>
<p>These use the methods in HTML::FormHandler::Widget::Form::Simple now. If you want to customize them, copy them to your own package.</p>
<p>Will render the beginning and ending &lt;form&gt; tags and fieldsets. Allows for easy splitting up of the form if you want to hand-render some of the fields.</p>

<pre>   [% form.render_start %]
   [% form.render_field('title') %]
   &lt;insert specially rendered field&gt;
   [% form.render_field('some_field') %]
   [% form.render_end %]
</pre> <h3>render_field</h3>
<p>Render a field passing in a field object or a field name</p>

<pre>   $form-&gt;render_field( $field )
   $form-&gt;render_field( 'title' )
</pre> <h3>render_text</h3>
<p>Output an HTML string for a text widget</p> <h3>render_password</h3>
<p>Output an HTML string for a password widget</p> <h3>render_hidden</h3>
<p>Output an HTML string for a hidden input widget</p> <h3>render_select</h3>
<p>Output an HTML string for a 'select' widget, single or multiple</p> <h3>render_checkbox</h3>
<p>Output an HTML string for a 'checkbox' widget</p> <h3>render_radio_group</h3>
<p>Output an HTML string for a 'radio_group' selection widget. This widget should be for a field that inherits from 'Select', since it requires the existence of an 'options' array.</p> <h3>render_textarea</h3>
<p>Output an HTML string for a textarea widget</p> <h3>render_compound</h3>
<p>Renders field with 'compound' widget</p> <h3>render_submit</h3>
<p>Renders field with 'submit' widget</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
