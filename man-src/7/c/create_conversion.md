---
title: "create_conversion(7)"
name: "create_conversion"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_conversion/"
description: "create_conversion – define a new encoding conversion"
---

<p>CREATE_CONVERSION – define a new encoding conversion</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ DEFAULT ] CONVERSION name
    FOR source_encoding TO dest_encoding FROM function_name</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE CONVERSION</b> defines a new conversion between two character set encodings.</p>
<p>Conversions that are marked DEFAULT can be used for automatic encoding conversion between client and server. To support that usage, two conversions, from encoding A to B <i>and</i> from encoding B to A, must be defined.</p>
<p>To be able to create a conversion, you must have EXECUTE privilege on the function and CREATE privilege on the destination schema.</p> <h2>PARAMETERS</h2>
<p>DEFAULT</p>
<p>The DEFAULT clause indicates that this conversion is the default for this particular source to destination encoding. There should be only one default encoding in a schema for the encoding pair.</p>
<p><i>name</i></p>
<p>The name of the conversion. The conversion name can be schema-qualified. If it is not, the conversion is defined in the current schema. The conversion name must be unique within a schema.</p>
<p><i>source_encoding</i></p>
<p>The source encoding name.</p>
<p><i>dest_encoding</i></p>
<p>The destination encoding name.</p>
<p><i>function_name</i></p>
<p>The function used to perform the conversion. The function name can be schema-qualified. If it is not, the function will be looked up in the path.</p><p>The function must have the following signature:</p>
 <pre>conv_proc(
    integer,  -- source encoding ID
    integer,  -- destination encoding ID
    cstring,  -- source string (null terminated C string)
    internal, -- destination (fill with a null terminated C string)
    integer,  -- source string length
    boolean   -- if true, don't throw an error if conversion fails
) RETURNS integer;</pre> <p>The return value is the number of source bytes that were successfully converted. If the last argument is false, the function must throw an error on invalid input, and the return value is always equal to the source string length.</p> <h2>NOTES</h2>
<p>Neither the source nor the destination encoding can be SQL_ASCII, as the server's behavior for cases involving the SQL_ASCII “encoding” is hard-wired.</p>
<p>Use <b>DROP CONVERSION</b> to remove user-defined conversions.</p>
<p>The privileges required to create a conversion might be changed in a future release.</p> <h2>EXAMPLES</h2>
<p>To create a conversion from encoding UTF8 to LATIN1 using <b>myfunc</b>:</p>
 <pre>CREATE CONVERSION myconv FOR 'UTF8' TO 'LATIN1' FROM myfunc;</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE CONVERSION</b> is a PostgreSQL extension. There is no <b>CREATE CONVERSION</b> statement in the SQL standard, but a <b>CREATE TRANSLATION</b> statement that is very similar in purpose and syntax.</p> <h2>SEE ALSO</h2>
<p>ALTER CONVERSION (<b><a href="/docs/linux/man/7-alter_conversion/">ALTER_CONVERSION</a></b>(7)), CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)), DROP CONVERSION (<b><a href="/docs/linux/man/7-drop_conversion/">DROP_CONVERSION</a></b>(7))</p>
