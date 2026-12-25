---
title: "drop_operator_family(7)"
name: "drop_operator_family"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_operator_family/"
description: "drop_operator_family – remove an operator family"
---

<p>DROP_OPERATOR_FAMILY – remove an operator family</p> <h2>SYNOPSIS</h2>
<pre><code>DROP OPERATOR FAMILY [ IF EXISTS ] name USING index_method [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP OPERATOR FAMILY</b> drops an existing operator family. To execute this command you must be the owner of the operator family.</p>
<p><b>DROP OPERATOR FAMILY</b> includes dropping any operator classes contained in the family, but it does not drop any of the operators or functions referenced by the family. If there are any indexes depending on operator classes within the family, you will need to specify CASCADE for the drop to complete.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the operator family does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing operator family.</p>
<p><i>index_method</i></p>
<p>The name of the index access method the operator family is for.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the operator family, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the operator family if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Remove the B-tree operator family float_ops:</p>
 <pre>DROP OPERATOR FAMILY float_ops USING btree;</pre> <p>This command will not succeed if there are any existing indexes that use operator classes within the family. Add CASCADE to drop such indexes along with the operator family.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP OPERATOR FAMILY</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER OPERATOR FAMILY (<b><a href="/docs/linux/man/7-alter_operator_family/">ALTER_OPERATOR_FAMILY</a></b>(7)), CREATE OPERATOR FAMILY (<b><a href="/docs/linux/man/7-create_operator_family/">CREATE_OPERATOR_FAMILY</a></b>(7)), ALTER OPERATOR CLASS (<b><a href="/docs/linux/man/7-alter_operator_class/">ALTER_OPERATOR_CLASS</a></b>(7)), CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)), DROP OPERATOR CLASS (<b><a href="/docs/linux/man/7-drop_operator_class/">DROP_OPERATOR_CLASS</a></b>(7))</p>
