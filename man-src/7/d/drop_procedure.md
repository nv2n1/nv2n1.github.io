---
title: "DROP_PROCEDURE(7)"
name: "drop_procedure"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_procedure/"
description: "drop_procedure – remove a procedure"
---

<p>DROP_PROCEDURE – remove a procedure</p> <h2>SYNOPSIS</h2>
<pre><code>DROP PROCEDURE [ IF EXISTS ] name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP PROCEDURE</b> removes the definition of one or more existing procedures. To execute this command the user must be the owner of the procedure(s). The argument types to the procedure(s) usually must be specified, since several different procedures can exist with the same name and different argument lists.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the procedure does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing procedure.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN (but see below).</p>
<p><i>argname</i></p>
<p>The name of an argument. Note that <b>DROP PROCEDURE</b> does not actually pay any attention to argument names, since only the argument data types are used to determine the procedure's identity.</p>
<p><i>argtype</i></p>
<p>The data type(s) of the procedure's arguments (optionally schema-qualified), if any. See below for details.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the procedure, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the procedure if any objects depend on it. This is the default.</p> <h2>NOTES</h2>
<p>If there is only one procedure of the given name, the argument list can be omitted. Omit the parentheses too in this case.</p>
<p>In PostgreSQL, it's sufficient to list the input (including INOUT) arguments, because no two routines of the same name are allowed to share the same input-argument list. Moreover, the <b>DROP</b> command will not actually check that you wrote the types of OUT arguments correctly; so any arguments that are explicitly marked OUT are just noise. But writing them is recommendable for consistency with the corresponding <b>CREATE</b> command.</p>
<p>For compatibility with the SQL standard, it is also allowed to write all the argument data types (including those of OUT arguments) without any <i>argmode</i> markers. When this is done, the types of the procedure's OUT argument(s) <i>will</i> be verified against the command. This provision creates an ambiguity, in that when the argument list contains no <i>argmode</i> markers, it's unclear which rule is intended. The <b>DROP</b> command will attempt the lookup both ways, and will throw an error if two different procedures are found. To avoid the risk of such ambiguity, it's recommendable to write IN markers explicitly rather than letting them be defaulted, thus forcing the traditional PostgreSQL interpretation to be used.</p>
<p>The lookup rules just explained are also used by other commands that act on existing procedures, such as <b>ALTER PROCEDURE</b> and <b>COMMENT ON PROCEDURE</b>.</p> <h2>EXAMPLES</h2>
<p>If there is only one procedure do_db_maintenance, this command is sufficient to drop it:</p>
 <pre>DROP PROCEDURE do_db_maintenance;</pre> <p>Given this procedure definition:</p>
 <pre>CREATE PROCEDURE do_db_maintenance(IN target_schema text, OUT results text) ...</pre> <p>any one of these commands would work to drop it:</p>
 <pre>DROP PROCEDURE do_db_maintenance(IN target_schema text, OUT results text);
DROP PROCEDURE do_db_maintenance(IN text, OUT text);
DROP PROCEDURE do_db_maintenance(IN text);
DROP PROCEDURE do_db_maintenance(text);
DROP PROCEDURE do_db_maintenance(text, text);  -- potentially ambiguous</pre> <p>However, the last example would be ambiguous if there is also, say,</p>
 <pre>CREATE PROCEDURE do_db_maintenance(IN target_schema text, IN options text) ...</pre> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard, with these PostgreSQL extensions:</p>

<p>•The standard only allows one procedure to be dropped per command.</p>

<p>•The IF EXISTS option is an extension.</p>

<p>•The ability to specify argument modes and names is an extension, and the lookup rules differ when modes are given.</p> <h2>SEE ALSO</h2>
<p>CREATE PROCEDURE (<b><a href="/docs/linux/man/7-create_procedure/">CREATE_PROCEDURE</a></b>(7)), ALTER PROCEDURE (<b><a href="/docs/linux/man/7-alter_procedure/">ALTER_PROCEDURE</a></b>(7)), DROP FUNCTION (<b><a href="/docs/linux/man/7-drop_function/">DROP_FUNCTION</a></b>(7)), DROP ROUTINE (<b><a href="/docs/linux/man/7-drop_routine/">DROP_ROUTINE</a></b>(7))</p>
