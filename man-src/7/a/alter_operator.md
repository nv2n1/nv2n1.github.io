---
title: "alter_operator(7)"
name: "alter_operator"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_operator/"
description: "alter_operator – change the definition of an operator"
---

<p>ALTER_OPERATOR – change the definition of an operator</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER OPERATOR name ( { left_type | NONE } , right_type )
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER OPERATOR name ( { left_type | NONE } , right_type )
    SET SCHEMA new_schema
ALTER OPERATOR name ( { left_type | NONE } , right_type )
    SET ( {  RESTRICT = { res_proc | NONE }
           | JOIN = { join_proc | NONE }
           | COMMUTATOR = com_op
           | NEGATOR = neg_op
           | HASHES
           | MERGES
          } [, ... ] )</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER OPERATOR</b> changes the definition of an operator.</p>
<p>You must own the operator to use <b>ALTER OPERATOR</b>. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the operator's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the operator. However, a superuser can alter ownership of any operator anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing operator.</p>
<p><i>left_type</i></p>
<p>The data type of the operator's left operand; write NONE if the operator has no left operand.</p>
<p><i>right_type</i></p>
<p>The data type of the operator's right operand.</p>
<p><i>new_owner</i></p>
<p>The new owner of the operator.</p>
<p><i>new_schema</i></p>
<p>The new schema for the operator.</p>
<p><i>res_proc</i></p>
<p>The restriction selectivity estimator function for this operator; write NONE to remove existing selectivity estimator.</p>
<p><i>join_proc</i></p>
<p>The join selectivity estimator function for this operator; write NONE to remove existing selectivity estimator.</p>
<p><i>com_op</i></p>
<p>The commutator of this operator. Can only be changed if the operator does not have an existing commutator.</p>
<p><i>neg_op</i></p>
<p>The negator of this operator. Can only be changed if the operator does not have an existing negator.</p>
<p>HASHES</p>
<p>Indicates this operator can support a hash join. Can only be enabled and not disabled.</p>
<p>MERGES</p>
<p>Indicates this operator can support a merge join. Can only be enabled and not disabled.</p> <h2>NOTES</h2>
<p>Refer to Section 36.14 and Section 36.15 for further information.</p>
<p>Since commutators come in pairs that are commutators of each other, ALTER OPERATOR SET COMMUTATOR will also set the commutator of the <i>com_op</i> to be the target operator. Likewise, ALTER OPERATOR SET NEGATOR will also set the negator of the <i>neg_op</i> to be the target operator. Therefore, you must own the commutator or negator operator as well as the target operator.</p> <h2>EXAMPLES</h2>
<p>Change the owner of a custom operator a @@ b for type text:</p>
 <pre>ALTER OPERATOR @@ (text, text) OWNER TO joe;</pre> <p>Change the restriction and join selectivity estimator functions of a custom operator a &amp;&amp; b for type int[]:</p>
 <pre>ALTER OPERATOR &amp;&amp; (int[], int[]) SET (RESTRICT = _int_contsel, JOIN = _int_contjoinsel);</pre> <p>Mark the &amp;&amp; operator as being its own commutator:</p>
 <pre>ALTER OPERATOR &amp;&amp; (int[], int[]) SET (COMMUTATOR = &amp;&amp;);</pre>  <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER OPERATOR</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE OPERATOR (<b><a href="/docs/linux/man/7-create_operator/">CREATE_OPERATOR</a></b>(7)), DROP OPERATOR (<b><a href="/docs/linux/man/7-drop_operator/">DROP_OPERATOR</a></b>(7))</p>
