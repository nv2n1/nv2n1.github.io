---
title: "create_operator_family(7)"
name: "create_operator_family"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_operator_family/"
description: "create_operator_family – define a new operator family"
---

<p>CREATE_OPERATOR_FAMILY – define a new operator family</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE OPERATOR FAMILY name USING index_method</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE OPERATOR FAMILY</b> creates a new operator family. An operator family defines a collection of related operator classes, and perhaps some additional operators and support functions that are compatible with these operator classes but not essential for the functioning of any individual index. (Operators and functions that are essential to indexes should be grouped within the relevant operator class, rather than being “loose” in the operator family. Typically, single-data-type operators are bound to operator classes, while cross-data-type operators can be loose in an operator family containing operator classes for both data types.)</p>
<p>The new operator family is initially empty. It should be populated by issuing subsequent <b>CREATE OPERATOR CLASS</b> commands to add contained operator classes, and optionally <b>ALTER OPERATOR FAMILY</b> commands to add “loose” operators and their corresponding support functions.</p>
<p>If a schema name is given then the operator family is created in the specified schema. Otherwise it is created in the current schema. Two operator families in the same schema can have the same name only if they are for different index methods.</p>
<p>The user who defines an operator family becomes its owner. Presently, the creating user must be a superuser. (This restriction is made because an erroneous operator family definition could confuse or even crash the server.)</p>
<p>Refer to Section 36.16 for further information.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the operator family to be created. The name can be schema-qualified.</p>
<p><i>index_method</i></p>
<p>The name of the index method this operator family is for.</p> <h2>COMPATIBILITY</h2>
<p><b>CREATE OPERATOR FAMILY</b> is a PostgreSQL extension. There is no <b>CREATE OPERATOR FAMILY</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER OPERATOR FAMILY (<b><a href="/docs/linux/man/7-alter_operator_family/">ALTER_OPERATOR_FAMILY</a></b>(7)), DROP OPERATOR FAMILY (<b><a href="/docs/linux/man/7-drop_operator_family/">DROP_OPERATOR_FAMILY</a></b>(7)), CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)), ALTER OPERATOR CLASS (<b><a href="/docs/linux/man/7-alter_operator_class/">ALTER_OPERATOR_CLASS</a></b>(7)), DROP OPERATOR CLASS (<b><a href="/docs/linux/man/7-drop_operator_class/">DROP_OPERATOR_CLASS</a></b>(7))</p>
