---
title: "HTML::Widget::Result(3)"
name: "html-widget-result"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-result/"
description: "HTML::Widget::Result – Result Class"
---

<p>HTML::Widget::Result – Result Class</p> <h2>SYNOPSIS</h2>
<pre><code>see HTML::Widget</code></pre><h2>DESCRIPTION</h2>
<p>Result Class.</p> <h2>METHODS</h2> <h3>action</h3>
<p>Arguments: $action</p>
<p>Return Value: $action</p>
<p>Contains the form action.</p> <h3>as_xml</h3>
<p>Return Value: $xml</p>
<p>Returns xml.</p> <h3>container</h3>
<p>Arguments: $tag</p>
<p>Return Value: $tag</p>
<p>Contains the container tag.</p> <h3>enctype</h3>
<p>Arguments: $enctype</p>
<p>Return Value: $enctype</p>
<p>Contains the form encoding type.</p> <h3>errors</h3> <h3>error</h3>
<p>Arguments: $name, $type</p>
<p>Return Value: @errors</p>
<p>Returns a list of HTML::Widget::Error objects.</p>

<pre>    my @errors = $form-&gt;errors;
    my @errors = $form-&gt;errors('foo');
    my @errors = $form-&gt;errors( 'foo', 'ASCII' );
</pre>
<p>&quot;error&quot; is an alias for &quot;errors&quot;.</p> <h3>elements</h3> <h3>element</h3>
<p>Arguments: $name (optional)</p>
<p>Return Value: @elements</p>
<p>If $name argument is supplied, returns a HTML::Widget::Container object for the first element matching $name. Otherwise, returns a list of HTML::Widget::Container objects for all elements.</p>

<pre>    my @form = $f-&gt;elements;
    my $age  = $f-&gt;elements('age');
</pre>
<p>&quot;element&quot; is an alias for &quot;elements&quot;.</p> <h3>elements_ref</h3>
<p>Arguments: $name (optional)</p>
<p>Return Value: \@elements</p>
<p>Accepts the same arguments as &quot;elements&quot;, but returns an arrayref of results instead of a list.</p> <h3>find_result_element</h3>
<p>Arguments: $name</p>
<p>Return Value: @elements</p>
<p>Looks for the named element and returns a HTML::Widget::Container object for it if found.</p> <h3>elements_for</h3>
<p>Arguments: $name</p>
<p>Return Value: @elements</p>
<p>If the named element is a Block or NullContainer element, return a list of HTML::Widget::Container objects for the contents of that element.</p> <h3>find_elements</h3>
<p>Return Value: @elements</p>
<p>Exactly the same as &quot;find_elements&quot; in HTML::Widget</p> <h3>empty_errors</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>Create spans for errors even when there's no errors.. (For AJAX validation validation)</p> <h3>has_errors</h3> <h3>has_error</h3> <h3>have_errors</h3>
<p>Arguments: $name</p>
<p>Return Value: $bool</p>
<p>Returns a list of element names.</p>

<pre>    my @names = $form-&gt;has_errors;
    my $error = $form-&gt;has_errors($name);
</pre>
<p>&quot;has_error&quot; and &quot;have_errors&quot; are aliases for &quot;has_errors&quot;.</p> <h3>id</h3>
<p>Arguments: $id</p>
<p>Return Value: $id</p>
<p>Contains the widget id.</p> <h3>legend</h3>
<p>Arguments: $legend</p>
<p>Return Value: $legend</p>
<p>Contains the legend.</p> <h3>method</h3>
<p>Arguments: $method</p>
<p>Return Value: $method</p>
<p>Contains the form method.</p> <h3>param</h3>
<p>Arguments: $name</p>
<p>Return Value (scalar context): $value or \@values</p>
<p>Return Value (list context): @values</p>
<p>Returns valid parameters with a CGI.pm-compatible param method. (read-only)</p> <h3>params</h3> <h3>parameters</h3>
<p>Return Value: \%params</p>
<p>Returns validated params as hashref.</p>
<p>&quot;parameters&quot; is an alias for &quot;params&quot;.</p> <h3>subcontainer</h3>
<p>Arguments: $tag</p>
<p>Return Value: $tag</p>
<p>Contains the subcontainer tag.</p> <h3>strict</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>Only consider parameters that pass at least one constraint valid.</p> <h3>submitted</h3> <h3>is_submitted</h3>
<p>Return Value: $bool</p>
<p>Returns true if &quot;$widget-&gt;process&quot; received a $query object.</p>
<p>&quot;is_submitted&quot; is an alias for &quot;submitted&quot;.</p> <h3>valid</h3>
<p>Return Value: @names</p>
<p>Arguments: $name</p>
<p>Return Value: $bool</p>
<p>Returns a list of element names. Returns true/false if a name is given.</p>

<pre>    my @names = $form-&gt;valid;
    my $valid = $form-&gt;valid($name);
</pre> <h3>add_valid</h3>
<p>Arguments: $key, $value</p>
<p>Return Value: $value</p>
<p>Adds another valid value to the hash.</p> <h3>add_error</h3>
<p>Arguments: \%attributes</p>
<p>Return Value: $error</p>

<pre>    $result-&gt;add_error({ name =&gt; 'foo' });
</pre>
<p>This allows you to add custom error messages after the widget has processed the input params.</p>
<p>Accepts 'name', 'type' and 'message' arguments. The 'name' argument is required. The default value for 'type' is 'Custom'. The default value for 'message' is 'Invalid Input'.</p>
<p>An example of use.</p>

<pre>    if ( ! $result-&gt;has_errors ) {
        my $user = $result-&gt;valid('username');
        my $pass = $result-&gt;valid('password');
        
        if ( ! $app-&gt;login( $user, $pass ) ) {
            $result-&gt;add_error({
                name =&gt; 'password',
                message =&gt; 'Incorrect Password',
            });
        }
    }
</pre>
<p>In this example, the $result initially contains no errors. If the <b>login()</b> is unsuccessful though, <b>add_error()</b> is used to add an error to the password Element. If the user is shown the form again using &quot;$result-&gt;as_xml&quot;, they will be shown an appropriate error message alongside the password field.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
