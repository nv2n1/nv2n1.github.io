---
title: "drop_function(7)"
name: "drop_function"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_function/"
description: "drop_function – remove a function"
---

<p>DROP_FUNCTION – remove a function</p> <h2>SYNOPSIS</h2>
<pre><code>DROP FUNCTION [ IF EXISTS ] name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP FUNCTION</b> removes the definition of an existing function. To execute this command the user must be the owner of the function. The argument types to the function must be specified, since several different functions can exist with the same name and different argument lists.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the function does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing function. If no argument list is specified, the name must be unique in its schema.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN. Note that <b>DROP FUNCTION</b> does not actually pay any attention to OUT arguments, since only the input arguments are needed to determine the function's identity. So it is sufficient to list the IN, INOUT, and VARIADIC arguments.</p>
<p><i>argname</i></p>
<p>The name of an argument. Note that <b>DROP FUNCTION</b> does not actually pay any attention to argument names, since only the argument data types are needed to determine the function's identity.</p>
<p><i>argtype</i></p>
<p>The data type(s) of the function's arguments (optionally schema-qualified), if any.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the function (such as operators or triggers), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the function if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>This command removes the square root function:</p>
 <pre>DROP FUNCTION sqrt(integer);</pre> <p>Drop multiple functions in one command:</p>
 <pre>DROP FUNCTION sqrt(integer), sqrt(bigint);</pre> <p>If the function name is unique in its schema, it can be referred to without an argument list:</p>
 <pre>DROP FUNCTION update_employee_salaries;</pre> <p>Note that this is different from</p>
 <pre>DROP FUNCTION update_employee_salaries();</pre> <p>which refers to a function with zero arguments, whereas the first variant can refer to a function with any number of arguments, including zero, as long as the name is unique.</p> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard, with these PostgreSQL extensions:</p>

<p>•The standard only allows one function to be dropped per command.</p>

<p>•The IF EXISTS option</p>

<p>•The ability to specify argument modes and names</p> <h2>SEE ALSO</h2>
<p>CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)), ALTER FUNCTION (<b><a href="/docs/linux/man/7-alter_function/">ALTER_FUNCTION</a></b>(7)), DROP PROCEDURE (<b>DROP_PROCEDURE</b>(7)), DROP ROUTINE (<b>DROP_ROUTINE</b>(7))</p>
