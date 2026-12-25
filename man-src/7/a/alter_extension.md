---
title: "alter_extension(7)"
name: "alter_extension"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_extension/"
description: "alter_extension – change the definition of an extension"
---

<p>ALTER_EXTENSION – change the definition of an extension</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER EXTENSION name UPDATE [ TO new_version ]
ALTER EXTENSION name SET SCHEMA new_schema
ALTER EXTENSION name ADD member_object
ALTER EXTENSION name DROP member_object
where member_object is:
  ACCESS METHOD object_name |
  AGGREGATE aggregate_name ( aggregate_signature ) |
  CAST (source_type AS target_type) |
  COLLATION object_name |
  CONVERSION object_name |
  DOMAIN object_name |
  EVENT TRIGGER object_name |
  FOREIGN DATA WRAPPER object_name |
  FOREIGN TABLE object_name |
  FUNCTION function_name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] |
  MATERIALIZED VIEW object_name |
  OPERATOR operator_name (left_type, right_type) |
  OPERATOR CLASS object_name USING index_method |
  OPERATOR FAMILY object_name USING index_method |
  [ PROCEDURAL ] LANGUAGE object_name |
  PROCEDURE procedure_name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] |
  ROUTINE routine_name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] |
  SCHEMA object_name |
  SEQUENCE object_name |
  SERVER object_name |
  TABLE object_name |
  TEXT SEARCH CONFIGURATION object_name |
  TEXT SEARCH DICTIONARY object_name |
  TEXT SEARCH PARSER object_name |
  TEXT SEARCH TEMPLATE object_name |
  TRANSFORM FOR type_name LANGUAGE lang_name |
  TYPE object_name |
  VIEW object_name
and aggregate_signature is:
* |
[ argmode ] [ argname ] argtype [ , ... ] |
[ [ argmode ] [ argname ] argtype [ , ... ] ] ORDER BY [ argmode ] [ argname ] argtype [ , ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER EXTENSION</b> changes the definition of an installed extension. There are several subforms:</p>
<p>UPDATE</p>
<p>This form updates the extension to a newer version. The extension must supply a suitable update script (or series of scripts) that can modify the currently-installed version into the requested version.</p>
<p>SET SCHEMA</p>
<p>This form moves the extension's objects into another schema. The extension has to be relocatable for this command to succeed.</p>
<p>ADD <i>member_object</i></p>
<p>This form adds an existing object to the extension. This is mainly useful in extension update scripts. The object will subsequently be treated as a member of the extension; notably, it can only be dropped by dropping the extension.</p>
<p>DROP <i>member_object</i></p>
<p>This form removes a member object from the extension. This is mainly useful in extension update scripts. The object is not dropped, only disassociated from the extension.</p><p>See Section 36.17 for more information about these operations.</p><p>You must own the extension to use <b>ALTER EXTENSION</b>. The ADD/DROP forms require ownership of the added/dropped object as well.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an installed extension.</p>
<p><i>new_version</i></p>
<p>The desired new version of the extension. This can be written as either an identifier or a string literal. If not specified, <b>ALTER EXTENSION UPDATE</b> attempts to update to whatever is shown as the default version in the extension's control file.</p>
<p><i>new_schema</i></p>
<p>The new schema for the extension.</p>
<p><i>object_name</i> <br/> <i>aggregate_name</i> <br/> <i>function_name</i> <br/> <i>operator_name</i> <br/> <i>procedure_name</i> <br/> <i>routine_name</i></p>
<p>The name of an object to be added to or removed from the extension. Names of tables, aggregates, domains, foreign tables, functions, operators, operator classes, operator families, procedures, routines, sequences, text search objects, types, and views can be schema-qualified.</p>
<p><i>source_type</i></p>
<p>The name of the source data type of the cast.</p>
<p><i>target_type</i></p>
<p>The name of the target data type of the cast.</p>
<p><i>argmode</i></p>
<p>The mode of a function, procedure, or aggregate argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN. Note that <b>ALTER EXTENSION</b> does not actually pay any attention to OUT arguments, since only the input arguments are needed to determine the function's identity. So it is sufficient to list the IN, INOUT, and VARIADIC arguments.</p>
<p><i>argname</i></p>
<p>The name of a function, procedure, or aggregate argument. Note that <b>ALTER EXTENSION</b> does not actually pay any attention to argument names, since only the argument data types are needed to determine the function's identity.</p>
<p><i>argtype</i></p>
<p>The data type of a function, procedure, or aggregate argument.</p>
<p><i>left_type</i> <br/> <i>right_type</i></p>
<p>The data type(s) of the operator's arguments (optionally schema-qualified). Write NONE for the missing argument of a prefix operator.</p>
<p>PROCEDURAL</p>
<p>This is a noise word.</p>
<p><i>type_name</i></p>
<p>The name of the data type of the transform.</p>
<p><i>lang_name</i></p>
<p>The name of the language of the transform.</p> <h2>EXAMPLES</h2>
<p>To update the hstore extension to version 2.0:</p>
 <pre>ALTER EXTENSION hstore UPDATE TO '2.0';</pre> <p>To change the schema of the hstore extension to utils:</p>
 <pre>ALTER EXTENSION hstore SET SCHEMA utils;</pre> <p>To add an existing function to the hstore extension:</p>
 <pre>ALTER EXTENSION hstore ADD FUNCTION populate_record(anyelement, hstore);</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER EXTENSION</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE EXTENSION (<b><a href="/docs/linux/man/7-create_extension/">CREATE_EXTENSION</a></b>(7)), DROP EXTENSION (<b><a href="/docs/linux/man/7-drop_extension/">DROP_EXTENSION</a></b>(7))</p>
