---
title: "alter_function(7)"
name: "alter_function"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_function/"
description: "alter_function – change the definition of a function"
---

<p>ALTER_FUNCTION – change the definition of a function</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER FUNCTION name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    action [ ... ] [ RESTRICT ]
ALTER FUNCTION name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    RENAME TO new_name
ALTER FUNCTION name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER FUNCTION name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    SET SCHEMA new_schema
ALTER FUNCTION name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    [ NO ] DEPENDS ON EXTENSION extension_name
where action is one of:
    CALLED ON NULL INPUT | RETURNS NULL ON NULL INPUT | STRICT
    IMMUTABLE | STABLE | VOLATILE
    [ NOT ] LEAKPROOF
    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    PARALLEL { UNSAFE | RESTRICTED | SAFE }
    COST execution_cost
    ROWS result_rows
    SUPPORT support_function
    SET configuration_parameter { TO | = } { value | DEFAULT }
    SET configuration_parameter FROM CURRENT
    RESET configuration_parameter
    RESET ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER FUNCTION</b> changes the definition of a function.</p>
<p>You must own the function to use <b>ALTER FUNCTION</b>. To change a function's schema, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the function's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the function. However, a superuser can alter ownership of any function anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing function. If no argument list is specified, the name must be unique in its schema.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN. Note that <b>ALTER FUNCTION</b> does not actually pay any attention to OUT arguments, since only the input arguments are needed to determine the function's identity. So it is sufficient to list the IN, INOUT, and VARIADIC arguments.</p>
<p><i>argname</i></p>
<p>The name of an argument. Note that <b>ALTER FUNCTION</b> does not actually pay any attention to argument names, since only the argument data types are needed to determine the function's identity.</p>
<p><i>argtype</i></p>
<p>The data type(s) of the function's arguments (optionally schema-qualified), if any.</p>
<p><i>new_name</i></p>
<p>The new name of the function.</p>
<p><i>new_owner</i></p>
<p>The new owner of the function. Note that if the function is marked SECURITY DEFINER, it will subsequently execute as the new owner.</p>
<p><i>new_schema</i></p>
<p>The new schema for the function.</p>
<p>DEPENDS ON EXTENSION <i>extension_name</i> <br/> NO DEPENDS ON EXTENSION <i>extension_name</i></p>
<p>This form marks the function as dependent on the extension, or no longer dependent on that extension if NO is specified. A function that's marked as dependent on an extension is dropped when the extension is dropped, even if CASCADE is not specified. A function can depend upon multiple extensions, and will be dropped when any one of those extensions is dropped.</p>
<p>CALLED ON NULL INPUT <br/> RETURNS NULL ON NULL INPUT <br/> STRICT</p>
<p>CALLED ON NULL INPUT changes the function so that it will be invoked when some or all of its arguments are null. RETURNS NULL ON NULL INPUT or STRICT changes the function so that it is not invoked if any of its arguments are null; instead, a null result is assumed automatically. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for more information.</p>
<p>IMMUTABLE <br/> STABLE <br/> VOLATILE</p>
<p>Change the volatility of the function to the specified setting. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for details.</p>
<p>[ EXTERNAL ] SECURITY INVOKER <br/> [ EXTERNAL ] SECURITY DEFINER</p>
<p>Change whether the function is a security definer or not. The key word EXTERNAL is ignored for SQL conformance. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for more information about this capability.</p>
<p>PARALLEL</p>
<p>Change whether the function is deemed safe for parallelism. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for details.</p>
<p>LEAKPROOF</p>
<p>Change whether the function is considered leakproof or not. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for more information about this capability.</p>
<p>COST <i>execution_cost</i></p>
<p>Change the estimated execution cost of the function. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for more information.</p>
<p>ROWS <i>result_rows</i></p>
<p>Change the estimated number of rows returned by a set-returning function. See CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)) for more information.</p>
<p>SUPPORT <i>support_function</i></p>
<p>Set or change the planner support function to use for this function. See Section 36.11 for details. You must be superuser to use this option.</p><p>This option cannot be used to remove the support function altogether, since it must name a new support function. Use <b>CREATE OR REPLACE FUNCTION</b> if you need to do that.</p> <p><i>configuration_parameter</i> <br/> <i>value</i></p>
<p>Add or change the assignment to be made to a configuration parameter when the function is called. If <i>value</i> is DEFAULT or, equivalently, RESET is used, the function-local setting is removed, so that the function executes with the value present in its environment. Use RESET ALL to clear all function-local settings. SET FROM CURRENT saves the value of the parameter that is current when <b>ALTER FUNCTION</b> is executed as the value to be applied when the function is entered.</p><p>See <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) and Chapter 19 for more information about allowed parameter names and values.</p> <p>RESTRICT</p>
<p>Ignored for conformance with the SQL standard.</p> <h2>EXAMPLES</h2>
<p>To rename the function sqrt for type integer to square_root:</p>
 <pre>ALTER FUNCTION sqrt(integer) RENAME TO square_root;</pre> <p>To change the owner of the function sqrt for type integer to joe:</p>
 <pre>ALTER FUNCTION sqrt(integer) OWNER TO joe;</pre> <p>To change the schema of the function sqrt for type integer to maths:</p>
 <pre>ALTER FUNCTION sqrt(integer) SET SCHEMA maths;</pre> <p>To mark the function sqrt for type integer as being dependent on the extension mathlib:</p>
 <pre>ALTER FUNCTION sqrt(integer) DEPENDS ON EXTENSION mathlib;</pre> <p>To adjust the search path that is automatically set for a function:</p>
 <pre>ALTER FUNCTION check_password(text) SET search_path = admin, pg_temp;</pre> <p>To disable automatic setting of <i>search_path</i> for a function:</p>
 <pre>ALTER FUNCTION check_password(text) RESET search_path;</pre> <p>The function will now execute with whatever search path is used by its caller.</p> <h2>COMPATIBILITY</h2>
<p>This statement is partially compatible with the <b>ALTER FUNCTION</b> statement in the SQL standard. The standard allows more properties of a function to be modified, but does not provide the ability to rename a function, make a function a security definer, attach configuration parameter values to a function, or change the owner, schema, or volatility of a function. The standard also requires the RESTRICT key word, which is optional in PostgreSQL.</p> <h2>SEE ALSO</h2>
<p>CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)), DROP FUNCTION (<b><a href="/docs/linux/man/7-drop_function/">DROP_FUNCTION</a></b>(7)), ALTER PROCEDURE (<b>ALTER_PROCEDURE</b>(7)), ALTER ROUTINE (<b>ALTER_ROUTINE</b>(7))</p>
