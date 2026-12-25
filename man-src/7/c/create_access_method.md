---
title: "CREATE_ACCESS_METHOD(7)"
name: "create_access_method"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_access_method/"
description: "create_access_method – define a new access method"
---

<p>CREATE_ACCESS_METHOD – define a new access method</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE ACCESS METHOD name
    TYPE access_method_type
    HANDLER handler_function</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE ACCESS METHOD</b> creates a new access method.</p>
<p>The access method name must be unique within the database.</p>
<p>Only superusers can define new access methods.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the access method to be created.</p>
<p><i>access_method_type</i></p>
<p>This clause specifies the type of access method to define. Only TABLE and INDEX are supported at present.</p>
<p><i>handler_function</i></p>
<p><i>handler_function</i> is the name (possibly schema-qualified) of a previously registered function that represents the access method. The handler function must be declared to take a single argument of type internal, and its return type depends on the type of access method; for TABLE access methods, it must be table_am_handler and for INDEX access methods, it must be index_am_handler. The C-level API that the handler function must implement varies depending on the type of access method. The table access method API is described in Chapter 62 and the index access method API is described in Chapter 63.</p> <h2>EXAMPLES</h2>
<p>Create an index access method heptree with handler function heptree_handler:</p>
 <pre>CREATE ACCESS METHOD heptree TYPE INDEX HANDLER heptree_handler;</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE ACCESS METHOD</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>DROP ACCESS METHOD (<b><a href="/docs/linux/man/7-drop_access_method/">DROP_ACCESS_METHOD</a></b>(7)), CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)), CREATE OPERATOR FAMILY (<b><a href="/docs/linux/man/7-create_operator_family/">CREATE_OPERATOR_FAMILY</a></b>(7))</p>
