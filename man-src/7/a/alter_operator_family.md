---
title: "alter_operator_family(7)"
name: "alter_operator_family"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_operator_family/"
description: "alter_operator_family – change the definition of an operator family"
---

<p>ALTER_OPERATOR_FAMILY – change the definition of an operator family</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER OPERATOR FAMILY name USING index_method ADD
  {  OPERATOR strategy_number operator_name ( op_type, op_type )
              [ FOR SEARCH | FOR ORDER BY sort_family_name ]
   | FUNCTION support_number [ ( op_type [ , op_type ] ) ]
              function_name [ ( argument_type [, ...] ) ]
  } [, ... ]
ALTER OPERATOR FAMILY name USING index_method DROP
  {  OPERATOR strategy_number ( op_type [ , op_type ] )
   | FUNCTION support_number ( op_type [ , op_type ] )
  } [, ... ]
ALTER OPERATOR FAMILY name USING index_method
    RENAME TO new_name
ALTER OPERATOR FAMILY name USING index_method
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER OPERATOR FAMILY name USING index_method
    SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER OPERATOR FAMILY</b> changes the definition of an operator family. You can add operators and support functions to the family, remove them from the family, or change the family's name or owner.</p>
<p>When operators and support functions are added to a family with <b>ALTER OPERATOR FAMILY</b>, they are not part of any specific operator class within the family, but are just “loose” within the family. This indicates that these operators and functions are compatible with the family's semantics, but are not required for correct functioning of any specific index. (Operators and functions that are so required should be declared as part of an operator class, instead; see CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)).) PostgreSQL will allow loose members of a family to be dropped from the family at any time, but members of an operator class cannot be dropped without dropping the whole class and any indexes that depend on it. Typically, single-data-type operators and functions are part of operator classes because they are needed to support an index on that specific data type, while cross-data-type operators and functions are made loose members of the family.</p>
<p>You must be a superuser to use <b>ALTER OPERATOR FAMILY</b>. (This restriction is made because an erroneous operator family definition could confuse or even crash the server.)</p>
<p><b>ALTER OPERATOR FAMILY</b> does not presently check whether the operator family definition includes all the operators and functions required by the index method, nor whether the operators and functions form a self-consistent set. It is the user's responsibility to define a valid operator family.</p>
<p>Refer to Section 36.16 for further information.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing operator family.</p>
<p><i>index_method</i></p>
<p>The name of the index method this operator family is for.</p>
<p><i>strategy_number</i></p>
<p>The index method's strategy number for an operator associated with the operator family.</p>
<p><i>operator_name</i></p>
<p>The name (optionally schema-qualified) of an operator associated with the operator family.</p>
<p><i>op_type</i></p>
<p>In an OPERATOR clause, the operand data type(s) of the operator, or NONE to signify a prefix operator. Unlike the comparable syntax in <b>CREATE OPERATOR CLASS</b>, the operand data types must always be specified.</p><p>In an ADD FUNCTION clause, the operand data type(s) the function is intended to support, if different from the input data type(s) of the function. For B-tree comparison functions and hash functions it is not necessary to specify <i>op_type</i> since the function's input data type(s) are always the correct ones to use. For B-tree sort support functions, B-Tree equal image functions, and all functions in GiST, SP-GiST and GIN operator classes, it is necessary to specify the operand data type(s) the function is to be used with.</p>
<p>In a DROP FUNCTION clause, the operand data type(s) the function is intended to support must be specified.</p> <p><i>sort_family_name</i></p>
<p>The name (optionally schema-qualified) of an existing btree operator family that describes the sort ordering associated with an ordering operator.</p><p>If neither FOR SEARCH nor FOR ORDER BY is specified, FOR SEARCH is the default.</p> <p><i>support_number</i></p>
<p>The index method's support function number for a function associated with the operator family.</p>
<p><i>function_name</i></p>
<p>The name (optionally schema-qualified) of a function that is an index method support function for the operator family. If no argument list is specified, the name must be unique in its schema.</p>
<p><i>argument_type</i></p>
<p>The parameter data type(s) of the function.</p>
<p><i>new_name</i></p>
<p>The new name of the operator family.</p>
<p><i>new_owner</i></p>
<p>The new owner of the operator family.</p>
<p><i>new_schema</i></p>
<p>The new schema for the operator family.</p>
<p>The OPERATOR and FUNCTION clauses can appear in any order.</p> <h2>NOTES</h2>
<p>Notice that the DROP syntax only specifies the “slot” in the operator family, by strategy or support number and input data type(s). The name of the operator or function occupying the slot is not mentioned. Also, for DROP FUNCTION the type(s) to specify are the input data type(s) the function is intended to support; for GiST, SP-GiST and GIN indexes this might have nothing to do with the actual input argument types of the function.</p>
<p>Because the index machinery does not check access permissions on functions before using them, including a function or operator in an operator family is tantamount to granting public execute permission on it. This is usually not an issue for the sorts of functions that are useful in an operator family.</p>
<p>The operators should not be defined by SQL functions. An SQL function is likely to be inlined into the calling query, which will prevent the optimizer from recognizing that the query matches an index.</p> <h2>EXAMPLES</h2>
<p>The following example command adds cross-data-type operators and support functions to an operator family that already contains B-tree operator classes for data types int4 and int2.</p>
 <pre>ALTER OPERATOR FAMILY integer_ops USING btree ADD
  -- int4 vs int2
  OPERATOR 1 &lt; (int4, int2) ,
  OPERATOR 2 &lt;= (int4, int2) ,
  OPERATOR 3 = (int4, int2) ,
  OPERATOR 4 &gt;= (int4, int2) ,
  OPERATOR 5 &gt; (int4, int2) ,
  FUNCTION 1 btint42cmp(int4, int2) ,
  -- int2 vs int4
  OPERATOR 1 &lt; (int2, int4) ,
  OPERATOR 2 &lt;= (int2, int4) ,
  OPERATOR 3 = (int2, int4) ,
  OPERATOR 4 &gt;= (int2, int4) ,
  OPERATOR 5 &gt; (int2, int4) ,
  FUNCTION 1 btint24cmp(int2, int4) ;</pre> <p>To remove these entries again:</p>
 <pre>ALTER OPERATOR FAMILY integer_ops USING btree DROP
  -- int4 vs int2
  OPERATOR 1 (int4, int2) ,
  OPERATOR 2 (int4, int2) ,
  OPERATOR 3 (int4, int2) ,
  OPERATOR 4 (int4, int2) ,
  OPERATOR 5 (int4, int2) ,
  FUNCTION 1 (int4, int2) ,
  -- int2 vs int4
  OPERATOR 1 (int2, int4) ,
  OPERATOR 2 (int2, int4) ,
  OPERATOR 3 (int2, int4) ,
  OPERATOR 4 (int2, int4) ,
  OPERATOR 5 (int2, int4) ,
  FUNCTION 1 (int2, int4) ;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER OPERATOR FAMILY</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE OPERATOR FAMILY (<b><a href="/docs/linux/man/7-create_operator_family/">CREATE_OPERATOR_FAMILY</a></b>(7)), DROP OPERATOR FAMILY (<b><a href="/docs/linux/man/7-drop_operator_family/">DROP_OPERATOR_FAMILY</a></b>(7)), CREATE OPERATOR CLASS (<b><a href="/docs/linux/man/7-create_operator_class/">CREATE_OPERATOR_CLASS</a></b>(7)), ALTER OPERATOR CLASS (<b><a href="/docs/linux/man/7-alter_operator_class/">ALTER_OPERATOR_CLASS</a></b>(7)), DROP OPERATOR CLASS (<b><a href="/docs/linux/man/7-drop_operator_class/">DROP_OPERATOR_CLASS</a></b>(7))</p>
