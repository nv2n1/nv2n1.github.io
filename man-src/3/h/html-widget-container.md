---
title: "HTML::Widget::Container(3)"
name: "html-widget-container"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-container/"
description: "HTML::Widget::Container – Container"
---

<p>HTML::Widget::Container – Container</p> <h2>SYNOPSIS</h2>
<pre><code>    my $container  = $form-&gt;element('foo');
    
    my $field = $container-&gt;field;
    my $error = $container-&gt;error;
        my $label = $container-&gt;label;
    my $field_xml      = $container-&gt;field_xml; 
    my $error_xml      = $container-&gt;error_xml;
    my $javascript_xml = $container-&gt;javascript_xml;
    my $xml = $container-&gt;as_xml;
        # $xml eq "$container"
    my $javascript = $container-&gt;javascript;</code></pre><h2>DESCRIPTION</h2>
<p>Container.</p> <h2>METHODS</h2> <h3>as_xml</h3>
<p>Return Value: $xml</p> <h3>_build_element</h3>
<p>Arguments: $element</p>
<p>Return Value: @elements</p>
<p>Convert $element to HTML::Element object. Accepts arrayref.</p>
<p>If you wish to change the rendering behaviour of HTML::Widget; specifically, the handling of elements which are array-refs, you can specify &quot;container_class&quot; in HTML::Widget::Element to a custom class which just overrides this function.</p> <h3>build_single_element</h3>
<p>Arguments: $element</p>
<p>Return Value: $element</p>
<p>Convert $element to HTML::Element object.</p>
<p>Called by &quot;_build_element&quot;.</p>
<p>If you wish to change the rendering behaviour of HTML::Widget; specifically, the handling of an individual element, you can override this function.</p> <h3>build_element_error</h3>
<p>Arguments: $element</p>
<p>Return Value: $element</p>
<p>Called by &quot;build_single_element&quot;.</p>
<p>If you wish to change how an error is rendered, override this function.</p> <h3>build_element_label</h3>
<p>Arguments: $element, $class</p>
<p>Return Value: $element</p>
<p>Called by &quot;build_single_element&quot;.</p>
<p>If you wish to change how an element's label is rendered, override this function.</p>
<p>The $class argument is the original class of the element, before &quot;build_element_error&quot; was called.</p> <h3>as_list</h3>
<p>Return Value: @elements</p>
<p>Returns a list of HTML::Element objects.</p> <h3>element</h3> <h3>field</h3>
<p>Arguments: $element</p>
<p>&quot;field&quot; is an alias for &quot;element&quot;.</p> <h3>element_xml</h3> <h3>field_xml</h3>
<p>Return Value: $xml</p>
<p>&quot;field_xml&quot; is an alias for &quot;element_xml&quot;.</p> <h3>error</h3>
<p>Arguments: $error</p>
<p>Return Value: $error</p> <h3>error_xml</h3>
<p>Return Value: $xml</p> <h3>javascript</h3> <h3>js</h3>
<p>Arguments: $javascript</p>
<p>Return Value: $javascript</p>
<p>&quot;js&quot; is an alias for &quot;javascript&quot;.</p> <h3>javascript_element</h3>
<p>Return Value: $javascript_element</p>
<p>Returns javascript in a script HTML::Element.</p> <h3>javascript_xml</h3> <h3>js_xml</h3>
<p>Return Value: $javascript_xml</p>
<p>Returns javascript in a script block.</p>
<p>&quot;js_xml&quot; is an alias for &quot;javascript_xml&quot;.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
