---
title: "drop_operator(7)"
name: "drop_operator"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_operator/"
description: "drop_operator – remove an operator"
---

<p>DROP_OPERATOR – remove an operator</p> <h2>SYNOPSIS</h2>
<pre><code>DROP OPERATOR [ IF EXISTS ] name ( { left_type | NONE } , right_type ) [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP OPERATOR</b> drops an existing operator from the database system. To execute this command you must be the owner of the operator.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the operator does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing operator.</p>
<p><i>left_type</i></p>
<p>The data type of the operator's left operand; write NONE if the operator has no left operand.</p>
<p><i>right_type</i></p>
<p>The data type of the operator's right operand.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the operator (such as views using it), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the operator if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Remove the power operator a^b for type integer:</p>
 <pre>DROP OPERATOR ^ (integer, integer);</pre> <p>Remove the bitwise-complement prefix operator ~b for type bit:</p>
 <pre>DROP OPERATOR ~ (none, bit);</pre> <p>Remove multiple operators in one command:</p>
 <pre>DROP OPERATOR ~ (none, bit), ^ (integer, integer);</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP OPERATOR</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE OPERATOR (<b><a href="/docs/linux/man/7-create_operator/">CREATE_OPERATOR</a></b>(7)), ALTER OPERATOR (<b><a href="/docs/linux/man/7-alter_operator/">ALTER_OPERATOR</a></b>(7))</p>
