---
title: "alter_operator_class(7)"
name: "alter_operator_class"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_operator_class/"
description: "alter_operator_class – change the definition of an operator class"
---

<p>ALTER_OPERATOR_CLASS – change the definition of an operator class</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER OPERATOR CLASS name USING index_method
    RENAME TO new_name
ALTER OPERATOR CLASS name USING index_method
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER OPERATOR CLASS name USING index_method
    SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER OPERATOR CLASS</b> changes the definition of an operator class.</p>
<p>You must own the operator class to use <b>ALTER OPERATOR CLASS</b>. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the operator class's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the operator class. However, a superuser can alter ownership of any operator class anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing operator class.</p>
<p><i>index_method</i></p>
<p>The name of the index method this operator class is for.</p>
<p><i>new_name</i></p>
<p>The new name of the operator class.</p>
<p><i>new_owner</i></p>
<p>The new owner of the operator class.</p>
<p><i>new_schema</i></p>
<p>The new schema for the operator class.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER OPERATOR CLASS</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)), DROP OPERATOR CLASS (<b><a href="/docs/linux/man/7-drop_operator_class/">DROP_OPERATOR_CLASS</a></b>(7)), ALTER OPERATOR FAMILY (<b><a href="/docs/linux/man/7-alter_operator_family/">ALTER_OPERATOR_FAMILY</a></b>(7))</p>
