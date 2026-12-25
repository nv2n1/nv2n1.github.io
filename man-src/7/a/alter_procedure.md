---
title: "ALTER_PROCEDURE(7)"
name: "alter_procedure"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_procedure/"
description: "alter_procedure – change the definition of a procedure"
---

<p>ALTER_PROCEDURE – change the definition of a procedure</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER PROCEDURE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    action [ ... ] [ RESTRICT ]
ALTER PROCEDURE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    RENAME TO new_name
ALTER PROCEDURE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER PROCEDURE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    SET SCHEMA new_schema
ALTER PROCEDURE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    [ NO ] DEPENDS ON EXTENSION extension_name
where action is one of:
    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    SET configuration_parameter { TO | = } { value | DEFAULT }
    SET configuration_parameter FROM CURRENT
    RESET configuration_parameter
    RESET ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER PROCEDURE</b> changes the definition of a procedure.</p>
<p>You must own the procedure to use <b>ALTER PROCEDURE</b>. To change a procedure's schema, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the procedure's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the procedure. However, a superuser can alter ownership of any procedure anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing procedure. If no argument list is specified, the name must be unique in its schema.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN.</p>
<p><i>argname</i></p>
<p>The name of an argument. Note that <b>ALTER PROCEDURE</b> does not actually pay any attention to argument names, since only the argument data types are used to determine the procedure's identity.</p>
<p><i>argtype</i></p>
<p>The data type(s) of the procedure's arguments (optionally schema-qualified), if any. See DROP PROCEDURE (<b><a href="/docs/linux/man/7-drop_procedure/">DROP_PROCEDURE</a></b>(7)) for the details of how the procedure is looked up using the argument data type(s).</p>
<p><i>new_name</i></p>
<p>The new name of the procedure.</p>
<p><i>new_owner</i></p>
<p>The new owner of the procedure. Note that if the procedure is marked SECURITY DEFINER, it will subsequently execute as the new owner.</p>
<p><i>new_schema</i></p>
<p>The new schema for the procedure.</p>
<p><i>extension_name</i></p>
<p>This form marks the procedure as dependent on the extension, or no longer dependent on the extension if NO is specified. A procedure that's marked as dependent on an extension is dropped when the extension is dropped, even if cascade is not specified. A procedure can depend upon multiple extensions, and will be dropped when any one of those extensions is dropped.</p>
<p>[ EXTERNAL ] SECURITY INVOKER <br/> [ EXTERNAL ] SECURITY DEFINER</p>
<p>Change whether the procedure is a security definer or not. The key word EXTERNAL is ignored for SQL conformance. See CREATE PROCEDURE (<b><a href="/docs/linux/man/7-create_procedure/">CREATE_PROCEDURE</a></b>(7)) for more information about this capability.</p>
<p><i>configuration_parameter</i> <br/> <i>value</i></p>
<p>Add or change the assignment to be made to a configuration parameter when the procedure is called. If <i>value</i> is DEFAULT or, equivalently, RESET is used, the procedure-local setting is removed, so that the procedure executes with the value present in its environment. Use RESET ALL to clear all procedure-local settings. SET FROM CURRENT saves the value of the parameter that is current when <b>ALTER PROCEDURE</b> is executed as the value to be applied when the procedure is entered.</p><p>See <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) and Chapter 19 for more information about allowed parameter names and values.</p> <p>RESTRICT</p>
<p>Ignored for conformance with the SQL standard.</p> <h2>EXAMPLES</h2>
<p>To rename the procedure insert_data with two arguments of type integer to insert_record:</p>
 <pre>ALTER PROCEDURE insert_data(integer, integer) RENAME TO insert_record;</pre> <p>To change the owner of the procedure insert_data with two arguments of type integer to joe:</p>
 <pre>ALTER PROCEDURE insert_data(integer, integer) OWNER TO joe;</pre> <p>To change the schema of the procedure insert_data with two arguments of type integer to accounting:</p>
 <pre>ALTER PROCEDURE insert_data(integer, integer) SET SCHEMA accounting;</pre> <p>To mark the procedure insert_data(integer, integer) as being dependent on the extension myext:</p>
 <pre>ALTER PROCEDURE insert_data(integer, integer) DEPENDS ON EXTENSION myext;</pre> <p>To adjust the search path that is automatically set for a procedure:</p>
 <pre>ALTER PROCEDURE check_password(text) SET search_path = admin, pg_temp;</pre> <p>To disable automatic setting of <i>search_path</i> for a procedure:</p>
 <pre>ALTER PROCEDURE check_password(text) RESET search_path;</pre> <p>The procedure will now execute with whatever search path is used by its caller.</p> <h2>COMPATIBILITY</h2>
<p>This statement is partially compatible with the <b>ALTER PROCEDURE</b> statement in the SQL standard. The standard allows more properties of a procedure to be modified, but does not provide the ability to rename a procedure, make a procedure a security definer, attach configuration parameter values to a procedure, or change the owner, schema, or volatility of a procedure. The standard also requires the RESTRICT key word, which is optional in PostgreSQL.</p> <h2>SEE ALSO</h2>
<p>CREATE PROCEDURE (<b><a href="/docs/linux/man/7-create_procedure/">CREATE_PROCEDURE</a></b>(7)), DROP PROCEDURE (<b><a href="/docs/linux/man/7-drop_procedure/">DROP_PROCEDURE</a></b>(7)), ALTER FUNCTION (<b><a href="/docs/linux/man/7-alter_function/">ALTER_FUNCTION</a></b>(7)), ALTER ROUTINE (<b><a href="/docs/linux/man/7-alter_routine/">ALTER_ROUTINE</a></b>(7))</p>
