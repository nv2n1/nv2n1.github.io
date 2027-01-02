---
title: "HTML::Widget::Error(3)"
name: "html-widget-error"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-error/"
description: "HTML::Widget::Error – Error"
---

<p>HTML::Widget::Error – Error</p> <h2>SYNOPSIS</h2>
<pre><code>    my @errors = $form-&gt;errors('foo');
    for my $error (@errors) {
        print $error-&gt;type;
        print $error-&gt;message;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Error.</p> <h2>METHODS</h2> <h3>name</h3>
<p>Arguments: $name</p>
<p>Return Value: $name</p> <h3>message</h3>
<p>Arguments: $message</p>
<p>Return Value: $message</p> <h3>no_render</h3>
<p>Arguments: $bool</p>
<p>If true, this error will not be displayed by &quot;$result-&gt;as_xml&quot;.</p>
<p>This is used internally used by &quot;render_errors&quot; in HTML::Widget::Constraint.</p> <h3>type</h3>
<p>Arguments: $type</p>
<p>Return Value: $type</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
