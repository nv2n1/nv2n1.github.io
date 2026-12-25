---
title: "CREATE_PROCEDURE(7)"
name: "create_procedure"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_procedure/"
description: "create_procedure – define a new procedure"
---

<p>CREATE_PROCEDURE – define a new procedure</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ OR REPLACE ] PROCEDURE
    name ( [ [ argmode ] [ argname ] argtype [ { DEFAULT | = } default_expr ] [, ...] ] )
  { LANGUAGE lang_name
    | TRANSFORM { FOR TYPE type_name } [, ... ]
    | [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    | SET configuration_parameter { TO value | = value | FROM CURRENT }
    | AS 'definition'
    | AS 'obj_file', 'link_symbol'
    | sql_body
  } ...</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE PROCEDURE</b> defines a new procedure. <b>CREATE OR REPLACE PROCEDURE</b> will either create a new procedure, or replace an existing definition. To be able to define a procedure, the user must have the USAGE privilege on the language.</p>
<p>If a schema name is included, then the procedure is created in the specified schema. Otherwise it is created in the current schema. The name of the new procedure must not match any existing procedure or function with the same input argument types in the same schema. However, procedures and functions of different argument types can share a name (this is called overloading).</p>
<p>To replace the current definition of an existing procedure, use <b>CREATE OR REPLACE PROCEDURE</b>. It is not possible to change the name or argument types of a procedure this way (if you tried, you would actually be creating a new, distinct procedure).</p>
<p>When <b>CREATE OR REPLACE PROCEDURE</b> is used to replace an existing procedure, the ownership and permissions of the procedure do not change. All other procedure properties are assigned the values specified or implied in the command. You must own the procedure to replace it (this includes being a member of the owning role).</p>
<p>The user that creates the procedure becomes the owner of the procedure.</p>
<p>To be able to create a procedure, you must have USAGE privilege on the argument types.</p>
<p>Refer to Section 36.4 for further information on writing procedures.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the procedure to create.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN.</p>
<p><i>argname</i></p>
<p>The name of an argument.</p>
<p><i>argtype</i></p>
<p>The data type(s) of the procedure's arguments (optionally schema-qualified), if any. The argument types can be base, composite, or domain types, or can reference the type of a table column.</p><p>Depending on the implementation language it might also be allowed to specify “pseudo-types” such as cstring. Pseudo-types indicate that the actual argument type is either incompletely specified, or outside the set of ordinary SQL data types.</p>
<p>The type of a column is referenced by writing <i>table_name</i>.<i>column_name</i>%TYPE. Using this feature can sometimes help make a procedure independent of changes to the definition of a table.</p> <p><i>default_expr</i></p>
<p>An expression to be used as default value if the parameter is not specified. The expression has to be coercible to the argument type of the parameter. All input parameters following a parameter with a default value must have default values as well.</p>
<p><i>lang_name</i></p>
<p>The name of the language that the procedure is implemented in. It can be sql, c, internal, or the name of a user-defined procedural language, e.g., plpgsql. The default is sql if <i>sql_body</i> is specified. Enclosing the name in single quotes is deprecated and requires matching case.</p>
<p>TRANSFORM { FOR TYPE <i>type_name</i> } [, ... ]</p>
<p>Lists which transforms a call to the procedure should apply. Transforms convert between SQL types and language-specific data types; see CREATE TRANSFORM (<b><a href="/docs/linux/man/7-create_transform/">CREATE_TRANSFORM</a></b>(7)). Procedural language implementations usually have hardcoded knowledge of the built-in types, so those don't need to be listed here. If a procedural language implementation does not know how to handle a type and no transform is supplied, it will fall back to a default behavior for converting data types, but this depends on the implementation.</p>
<p>[EXTERNAL] SECURITY INVOKER <br/> [EXTERNAL] SECURITY DEFINER</p>
<p>SECURITY INVOKER indicates that the procedure is to be executed with the privileges of the user that calls it. That is the default. SECURITY DEFINER specifies that the procedure is to be executed with the privileges of the user that owns it.</p><p>The key word EXTERNAL is allowed for SQL conformance, but it is optional since, unlike in SQL, this feature applies to all procedures not only external ones.</p>
<p>A SECURITY DEFINER procedure cannot execute transaction control statements (for example, <b>COMMIT</b> and <b>ROLLBACK</b>, depending on the language).</p> <p><i>configuration_parameter</i> <br/> <i>value</i></p>
<p>The SET clause causes the specified configuration parameter to be set to the specified value when the procedure is entered, and then restored to its prior value when the procedure exits. SET FROM CURRENT saves the value of the parameter that is current when <b>CREATE PROCEDURE</b> is executed as the value to be applied when the procedure is entered.</p><p>If a SET clause is attached to a procedure, then the effects of a <b>SET LOCAL</b> command executed inside the procedure for the same variable are restricted to the procedure: the configuration parameter's prior value is still restored at procedure exit. However, an ordinary <b>SET</b> command (without LOCAL) overrides the SET clause, much as it would do for a previous <b>SET LOCAL</b> command: the effects of such a command will persist after procedure exit, unless the current transaction is rolled back.</p>
<p>If a SET clause is attached to a procedure, then that procedure cannot execute transaction control statements (for example, <b>COMMIT</b> and <b>ROLLBACK</b>, depending on the language).</p>
<p>See <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) and Chapter 19 for more information about allowed parameter names and values.</p> <p><i>definition</i></p>
<p>A string constant defining the procedure; the meaning depends on the language. It can be an internal procedure name, the path to an object file, an SQL command, or text in a procedural language.</p><p>It is often helpful to use dollar quoting (see Section 4.1.2.4) to write the procedure definition string, rather than the normal single quote syntax. Without dollar quoting, any single quotes or backslashes in the procedure definition must be escaped by doubling them.</p> <p><i>obj_file</i>, <i>link_symbol</i></p>
<p>This form of the AS clause is used for dynamically loadable C language procedures when the procedure name in the C language source code is not the same as the name of the SQL procedure. The string <i>obj_file</i> is the name of the shared library file containing the compiled C procedure, and is interpreted as for the <b>LOAD</b> command. The string <i>link_symbol</i> is the procedure's link symbol, that is, the name of the procedure in the C language source code. If the link symbol is omitted, it is assumed to be the same as the name of the SQL procedure being defined.</p><p>When repeated <b>CREATE PROCEDURE</b> calls refer to the same object file, the file is only loaded once per session. To unload and reload the file (perhaps during development), start a new session.</p> <p><i>sql_body</i></p>
<p>The body of a LANGUAGE SQL procedure. This should be a block</p> <pre>BEGIN ATOMIC
  <i>statement</i>;
  <i>statement</i>;
  ...
  <i>statement</i>;
END</pre> <p>This is similar to writing the text of the procedure body as a string constant (see <i>definition</i> above), but there are some differences: This form only works for LANGUAGE SQL, the string constant form works for all languages. This form is parsed at procedure definition time, the string constant form is parsed at execution time; therefore this form cannot support polymorphic argument types and other constructs that are not resolvable at procedure definition time. This form tracks dependencies between the procedure and objects used in the procedure body, so DROP ... CASCADE will work correctly, whereas the form using string literals may leave dangling procedures. Finally, this form is more compatible with the SQL standard and other SQL implementations.</p> <h2>NOTES</h2>
<p>See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for more details on function creation that also apply to procedures.</p>
<p>Use <b><a href="/docs/linux/man/7-call/">CALL</a></b>(7) to execute a procedure.</p> <h2>EXAMPLES</h2> <pre>CREATE PROCEDURE insert_data(a integer, b integer)
LANGUAGE SQL
AS $$
INSERT INTO tbl VALUES (a);
INSERT INTO tbl VALUES (b);
$$;</pre> <p>or</p>
 <pre>CREATE PROCEDURE insert_data(a integer, b integer)
LANGUAGE SQL
BEGIN ATOMIC
  INSERT INTO tbl VALUES (a);
  INSERT INTO tbl VALUES (b);
END;</pre> <p>and call like this:</p>
 <pre>CALL insert_data(1, 2);</pre> <h2>COMPATIBILITY</h2>
<p>A <b>CREATE PROCEDURE</b> command is defined in the SQL standard. The PostgreSQL implementation can be used in a compatible way but has many extensions. For details see also CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)).</p> <h2>SEE ALSO</h2>
<p>ALTER PROCEDURE (<b><a href="/docs/linux/man/7-alter_procedure/">ALTER_PROCEDURE</a></b>(7)), DROP PROCEDURE (<b><a href="/docs/linux/man/7-drop_procedure/">DROP_PROCEDURE</a></b>(7)), <b><a href="/docs/linux/man/7-call/">CALL</a></b>(7), CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7))</p>
