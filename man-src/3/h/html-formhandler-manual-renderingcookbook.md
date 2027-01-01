---
title: "HTML::FormHandler::Manual::RenderingCookbook(3)"
name: "html-formhandler-manual-renderingcookbook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-renderingcookbook/"
description: "HTML::FormHandler::Manual::Rendering::Cookbook"
---

<p>HTML::FormHandler::Manual::RenderingCookbook – rendering recipes</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<pre><code>Collection of rendering recipes</code></pre><h2>NAME</h2>
<p>HTML::FormHandler::Manual::Rendering::Cookbook</p> <h2>Recipes</h2> <h3>Custom renderer, custom attributes</h3>
<p>You want to be able to specify the attributes that are rendered in the 'td' tag of the table renderer...</p>
<p>First make your own copy of 'HTML::FormHandler::Widget::Wrapper::Table, in your own name space, and specify that name space in the 'widget_name_space' for the form.</p>
<p>Change this line in the Table wrapper:</p>

<pre>    $output .= '&lt;td&gt;' . $self-&gt;do_render_label($result) . '&lt;/td&gt;';
</pre>
<p>to this:</p>

<pre>    my $td_attr = process_attrs($self-&gt;get_tag('td_attr') || {} );
    $output .= &quot;&lt;td$td_attr&gt;&quot; . $self-&gt;do_render_label($result) . '&lt;/td&gt;';
</pre>
<p>Now you can specify the attributes for the 'td' tag on a field:</p>

<pre>    has_field 'foo' =&gt; ( tags =&gt; { td_attr =&gt; { class =&gt; ['emph', 'label'] } } );
</pre> <h3>Render a collection of checkboxes like a checkbox group</h3> <h3>Add a 'required' class to labels</h3>
<p>Create a custom widget wrapper:</p>

<pre>    package MyApp::Form::Widget::Wrapper::CustomLabel;
    use Moose::Role;
    with 'HTML::FormHandler::Widget::Wrapper::Simple';
    sub render_label {
        my ($self) = @_;
        return '&lt;label class=&quot;label' . ($self-&gt;required ?
            ' required' : '') .  '&quot; for=&quot;' . $self-&gt;id . '&quot;&gt;' .
                 $self-&gt;html_filter($self-&gt;loc_label) . ':
            &lt;/label&gt;';
    }
</pre>
<p>Or enable html5 output which adds a 'required' attribute.</p>
<p>Or use the 'html_attributes' callback:</p>

<pre>    &lt;in a form&gt;
    sub html_attributes {
        my ( $self, $field, $type, $attr ) = @_;
        push @{$attr-&gt;{class}}, 'required'
            if ( $type eq 'label' &amp;&amp; $field-&gt;required );
    }
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
