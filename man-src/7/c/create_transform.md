---
title: "CREATE_TRANSFORM(7)"
name: "create_transform"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_transform/"
description: "create_transform – define a new transform"
---

<p>CREATE_TRANSFORM – define a new transform</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ OR REPLACE ] TRANSFORM FOR type_name LANGUAGE lang_name (
    FROM SQL WITH FUNCTION from_sql_function_name [ (argument_type [, ...]) ],
    TO SQL WITH FUNCTION to_sql_function_name [ (argument_type [, ...]) ]
);</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TRANSFORM</b> defines a new transform. <b>CREATE OR REPLACE TRANSFORM</b> will either create a new transform, or replace an existing definition.</p>
<p>A transform specifies how to adapt a data type to a procedural language. For example, when writing a function in PL/Python using the hstore type, PL/Python has no prior knowledge how to present hstore values in the Python environment. Language implementations usually default to using the text representation, but that is inconvenient when, for example, an associative array or a list would be more appropriate.</p>
<p>A transform specifies two functions:</p>

<p>•A “from SQL” function that converts the type from the SQL environment to the language. This function will be invoked on the arguments of a function written in the language.</p>

<p>•A “to SQL” function that converts the type from the language to the SQL environment. This function will be invoked on the return value of a function written in the language.</p>
<p>It is not necessary to provide both of these functions. If one is not specified, the language-specific default behavior will be used if necessary. (To prevent a transformation in a certain direction from happening at all, you could also write a transform function that always errors out.)</p>
<p>To be able to create a transform, you must own and have USAGE privilege on the type, have USAGE privilege on the language, and own and have EXECUTE privilege on the from-SQL and to-SQL functions, if specified.</p> <h2>PARAMETERS</h2>
<p><i>type_name</i></p>
<p>The name of the data type of the transform.</p>
<p><i>lang_name</i></p>
<p>The name of the language of the transform.</p>
<p><i>from_sql_function_name</i>[(<i>argument_type</i> [, ...])]</p>
<p>The name of the function for converting the type from the SQL environment to the language. It must take one argument of type internal and return type internal. The actual argument will be of the type for the transform, and the function should be coded as if it were. (But it is not allowed to declare an SQL-level function returning internal without at least one argument of type internal.) The actual return value will be something specific to the language implementation. If no argument list is specified, the function name must be unique in its schema.</p>
<p><i>to_sql_function_name</i>[(<i>argument_type</i> [, ...])]</p>
<p>The name of the function for converting the type from the language to the SQL environment. It must take one argument of type internal and return the type that is the type for the transform. The actual argument value will be something specific to the language implementation. If no argument list is specified, the function name must be unique in its schema.</p> <h2>NOTES</h2>
<p>Use <b>DROP TRANSFORM</b> to remove transforms.</p> <h2>EXAMPLES</h2>
<p>To create a transform for type hstore and language plpython3u, first set up the type and the language:</p>
 <pre>CREATE TYPE hstore ...;
CREATE EXTENSION plpython3u;</pre> <p>Then create the necessary functions:</p>
 <pre>CREATE FUNCTION hstore_to_plpython(val internal) RETURNS internal
LANGUAGE C STRICT IMMUTABLE
AS ...;
CREATE FUNCTION plpython_to_hstore(val internal) RETURNS hstore
LANGUAGE C STRICT IMMUTABLE
AS ...;</pre> <p>And finally create the transform to connect them all together:</p>
 <pre>CREATE TRANSFORM FOR hstore LANGUAGE plpython3u (
    FROM SQL WITH FUNCTION hstore_to_plpython(internal),
    TO SQL WITH FUNCTION plpython_to_hstore(internal)
);</pre> <p>In practice, these commands would be wrapped up in an extension.</p>
<p>The contrib section contains a number of extensions that provide transforms, which can serve as real-world examples.</p> <h2>COMPATIBILITY</h2>
<p>This form of <b>CREATE TRANSFORM</b> is a PostgreSQL extension. There is a <b>CREATE TRANSFORM</b> command in the SQL standard, but it is for adapting data types to client languages. That usage is not supported by PostgreSQL.</p> <h2>SEE ALSO</h2>
<p>CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)), CREATE LANGUAGE (<b><a href="/docs/linux/man/7-create_language/">CREATE_LANGUAGE</a></b>(7)), CREATE TYPE (<b><a href="/docs/linux/man/7-create_type/">CREATE_TYPE</a></b>(7)), DROP TRANSFORM (<b><a href="/docs/linux/man/7-drop_transform/">DROP_TRANSFORM</a></b>(7))</p>
