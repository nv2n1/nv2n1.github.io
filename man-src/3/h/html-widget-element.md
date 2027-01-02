---
title: "HTML::Widget::Element(3)"
name: "html-widget-element"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element/"
description: "HTML::Widget::Element – Element Base Class"
---

<p>HTML::Widget::Element – Element Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( $type, $name, {disabled =&gt; 'disabled'} );
    $e-&gt;name('bar');
    $e-&gt;class('foo');</code></pre><h2>DESCRIPTION</h2>
<p>Element Base Class.</p> <h2>METHODS</h2> <h3>new</h3> <h3>attributes</h3> <h3>attrs</h3>
<p>Arguments: %attributes</p>
<p>Arguments: \%attributes</p>
<p>Return Value: $element</p>
<p>Arguments: none</p>
<p>Return Value: \%attributes</p>
<p>Accepts either a list of key/value pairs, or a hash-ref.</p>

<pre>    $e-&gt;attributes( $key =&gt; $value );
    $e-&gt;attributes( { $key =&gt; $value } );
</pre>
<p>Returns the $element object, to allow method chaining.</p>
<p>As of v1.10, passing a hash-ref no longer deletes current attributes, instead the attributes are added to the current attributes hash.</p>
<p>This means the attributes hash-ref can no longer be emptied using &quot;$e-&gt;attributes( { } );&quot;. Instead, you may use &quot;%{ $e-&gt;attributes } = ();&quot;.</p>
<p>As a special case, if no arguments are passed, the return value is a hash-ref of attributes instead of the object reference. This provides backwards compatibility to support:</p>

<pre>    $e-&gt;attributes-&gt;{key} = $value;
</pre>
<p>&quot;attrs&quot; is an alias for &quot;attributes&quot;.</p> <h3>container</h3>
<p>Arguments: \%attributes</p>
<p>Return Value: $container</p>
<p>Creates a new $container_class. Defaults to HTML::Widget::Container.</p> <h3>id</h3>
<p>Arguments: $widget</p>
<p>Return Value: $id</p>
<p>Creates a element id.</p> <h3>init</h3>
<p>Arguments: $widget</p>
<p>Called once when <b>process()</b> gets called for the first time.</p> <h3>mk_error</h3>
<p>Arguments: $widget, \@errors</p>
<p>Return Value: $error</p>
<p>Creates a new HTML::Widget::Error.</p> <h3>mk_input</h3>
<p>Arguments: $widget, \%attributes, \@errors</p>
<p>Return Value: $input_tag</p>
<p>Creates a new input tag.</p> <h3>mk_tag</h3>
<p>Arguments: $widget, $tagtype, \%attributes, \@errors</p>
<p>Return Value: $element_tag</p>
<p>Creates a new tag.</p> <h3>mk_label</h3>
<p>Arguments: $widget, $name, $comment, \@errors</p>
<p>Return Value: $label_tag</p>
<p>Creates a new label tag.</p> <h3>name</h3>
<p>Arguments: $name</p>
<p>Return Value: $name</p>
<p>Contains the element name.</p> <h3>passive</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>Defines if element gets automatically rendered.</p> <h3>prepare</h3>
<p>Arguments: $widget</p>
<p>Called whenever &quot;$widget-&gt;process&quot; gets called, before &quot;$element-&gt;process&quot;.</p> <h3>process</h3>
<p>Arguments: \%params, \@uploads</p>
<p>Return Value: \@errors</p>
<p>Called whenever &quot;$widget-&gt;process&quot; is called.</p>
<p>Returns an arrayref of HTML::Widget::Error objects.</p> <h3>containerize</h3>
<p>Arguments: $widget, $value, \@errors</p>
<p>Return Value: $container_tag</p>
<p>Containerize the element, label and error for later rendering. Uses HTML::Widget::Container by default, but this can be over-ridden on a class or instance basis via &quot;container_class&quot;.</p> <h3>container_class</h3>
<p>Arguments: $class</p>
<p>Return Value: $class</p>
<p>Contains the class to use for contain the element which then get rendered. Defaults to HTML::Widget::Container. &quot;container_class&quot; can be set at a class or instance level:</p>

<pre>  HTML::Widget::Element-&gt;container_class('My::Container'); 
  # Override default to custom class
  
  HTML::Widget::Element::Password-&gt;container_class(undef); 
  # Passwords use the default class
   
  $w-&gt;element('Textfield')-&gt;name('foo')-&gt;container_class-&gt;('My::Other::Container'); 
  # This element only will use My::Other::Container to render
</pre> <h3>find_elements</h3>
<p>Return Value: \@elements</p>
<p>For non-block-container elements, simply returns a one-element list containing this element.</p> <h3>new</h3> <h3>allow_filter</h3>
<p>Used by &quot;$widget-&gt;filter_all&quot;. If false, the filter won't be added.</p>
<p>Default true.</p> <h3>allow_constraint</h3>
<p>Used by &quot;$widget-&gt;constraint_all&quot;. If false, the filter won't be added.</p>
<p>Default true.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
