---
title: "Template::Exception(3)"
name: "template-exception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-exception/"
description: "Template::Exception – Exception handling class module"
---

<p>Template::Exception – Exception handling class module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Exception;
    my $exception = Template::Exception-&gt;new($type, $info);
    $type = $exception-&gt;type;
    $info = $exception-&gt;info;
    ($type, $info) = $exception-&gt;type_info;
    print $exception-&gt;as_string();
    $handler = $exception-&gt;select_handler(\@candidates);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Exception&quot; module defines an object class for representing exceptions within the template processing life cycle. Exceptions can be raised by modules within the Template Toolkit, or can be generated and returned by user code bound to template variables.</p>
<p>Exceptions can be raised in a template using the &quot;THROW&quot; directive,</p>

<pre>    [% THROW user.login 'no user id: please login' %]
</pre>
<p>or by calling the <b>throw()</b> method on the current Template::Context object,</p>

<pre>    $context-&gt;throw('user.passwd', 'Incorrect Password');
    $context-&gt;throw('Incorrect Password');    # type 'undef'
</pre>
<p>or from Perl code by calling die() with a &quot;Template::Exception&quot; object,</p>

<pre>    die (Template::Exception-&gt;new('user.denied', 'Invalid User ID'));
</pre>
<p>or by simply calling die() with an error string. This is automagically caught and converted to an exception of '&quot;undef&quot;' type (that's the literal string '&quot;undef&quot;' rather than Perl's undefined value) which can then be handled in the usual way.</p>

<pre>    die &quot;I'm sorry Dave, I can't do that&quot;;
</pre>
<p>Each exception is defined by its type and a information component (e.g. error message). The type can be any identifying string and may contain dotted components (e.g. '&quot;foo&quot;', '&quot;foo.bar&quot;', '&quot;foo.bar.baz&quot;'). Exception types are considered to be hierarchical such that '&quot;foo.bar&quot;' would be a specific type of the more general '&quot;foo&quot;' type.</p> <h2>METHODS</h2> <h3><b>type()</b></h3>
<p>Returns the exception type.</p> <h3><b>info()</b></h3>
<p>Returns the exception information.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Context</p>
