---
title: "drop_operator_class(7)"
name: "drop_operator_class"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_operator_class/"
description: "drop_operator_class – remove an operator class"
---

<p>DROP_OPERATOR_CLASS – remove an operator class</p> <h2>SYNOPSIS</h2>
<pre><code>DROP OPERATOR CLASS [ IF EXISTS ] name USING index_method [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP OPERATOR CLASS</b> drops an existing operator class. To execute this command you must be the owner of the operator class.</p>
<p><b>DROP OPERATOR CLASS</b> does not drop any of the operators or functions referenced by the class. If there are any indexes depending on the operator class, you will need to specify CASCADE for the drop to complete.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the operator class does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing operator class.</p>
<p><i>index_method</i></p>
<p>The name of the index access method the operator class is for.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the operator class (such as indexes), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the operator class if any objects depend on it. This is the default.</p> <h2>NOTES</h2>
<p><b>DROP OPERATOR CLASS</b> will not drop the operator family containing the class, even if there is nothing else left in the family (in particular, in the case where the family was implicitly created by <b>CREATE OPERATOR CLASS</b>). An empty operator family is harmless, but for the sake of tidiness you might wish to remove the family with <b>DROP OPERATOR FAMILY</b>; or perhaps better, use <b>DROP OPERATOR FAMILY</b> in the first place.</p> <h2>EXAMPLES</h2>
<p>Remove the B-tree operator class widget_ops:</p>
 <pre>DROP OPERATOR CLASS widget_ops USING btree;</pre> <p>This command will not succeed if there are any existing indexes that use the operator class. Add CASCADE to drop such indexes along with the operator class.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP OPERATOR CLASS</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER OPERATOR CLASS (<b><a href="/docs/linux/man/7-alter_operator_class/">ALTER_OPERATOR_CLASS</a></b>(7)), CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)), DROP OPERATOR FAMILY (<b><a href="/docs/linux/man/7-drop_operator_family/">DROP_OPERATOR_FAMILY</a></b>(7))</p>
