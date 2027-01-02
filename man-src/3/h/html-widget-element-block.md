---
title: "HTML::Widget::Element::Block(3)"
name: "html-widget-element-block"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-block/"
description: "HTML::Widget::Element::Block – Block Level Element"
---

<p>HTML::Widget::Element::Block – Block Level Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'Block', 'div' );
    $e-&gt;value('bar');</code></pre><h2>DESCRIPTION</h2>
<p>Block Level Element. Base class for HTML::Widget::Element::Fieldset</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new Block element. Not usually required, use $widget-&gt;<b>element()</b> or $block-&gt;<b>element()</b> to create a new Block element within an existing widget or element.</p> <h3>type</h3>
<p>Default value is div, to create a &lt;div&gt; container. Can be changed to create a tag of any type.</p> <h3>element</h3>
<p>Add a new element, nested within this Block. See &quot;element&quot; in HTML::Widget for full documentation.</p> <h3>push_content</h3>
<p>Add previously-created elements to the end of this block's elements.</p> <h3>unshift_content</h3>
<p>Add previously-created elements to the start of this block's elements.</p> <h3>block_container</h3>
<p>Creates a new block container object of type $self-&gt;block_container_class. Defaults to HTML::Widget::BlockContainer.</p> <h3>block_container_class</h3>
<p>Sets the class to be used by $self-&gt;block_container. Can be called as a class or instance method.</p> <h3>containerize</h3>
<p>Containerize the block and all its contained elements for later rendering. Uses HTML::Widget::BlockContainer by default, but this can be over-ridden on a class or instance basis via block_container_class.</p> <h3>get_elements</h3>
<pre>    my @elements = $self-&gt;get_elements;
    
    my @elements = $self-&gt;get_elements( type =&gt; 'Textfield' );
    
    my @elements = $self-&gt;get_elements( name =&gt; 'username' );
</pre>
<p>Returns a list of all elements added to the widget.</p>
<p>If a 'type' argument is given, only returns the elements of that type.</p>
<p>If a 'name' argument is given, only returns the elements with that name.</p> <h3>get_element</h3>
<pre>    my $element = $self-&gt;get_element;
    
    my $element = $self-&gt;get_element( type =&gt; 'Textfield' );
    
    my $element = $self-&gt;get_element( name =&gt; 'username' );
</pre>
<p>Similar to <b>get_elements()</b>, but only returns the first element in the list.</p>
<p>Accepts the same arguments as <b>get_elements()</b>.</p> <h3>find_elements</h3>
<p>Similar to <b>get_elements()</b>, and has the same alternate forms, but performs a recursive search through itself and child elements.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Michael Gray, &quot;mjg@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
