---

title: "dblink_build_sql_insert(3)"
name: "dblink_build_sql_insert"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_build_sql_insert/"
description: "dblink_build_sql_insert – builds an INSERT statement using a local tuple, replacing the primary key field values with alternative supplied values"
---

<p>dblink_build_sql_insert – builds an INSERT statement using a local tuple, replacing the primary key field values with alternative supplied values</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_build_sql_insert(text relname,
                        int2vector primary_key_attnums,
                        integer num_primary_key_atts,
                        text[] src_pk_att_vals_array,
                        text[] tgt_pk_att_vals_array) returns text</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_build_sql_insert</b> can be useful in doing selective replication of a local table to a remote database. It selects a row from the local table based on primary key, and then builds an SQL <b>INSERT</b> command that will duplicate that row, but with the primary key values replaced by the values in the last argument. (To make an exact copy of the row, just specify the same values for the last two arguments.)</p> <h2>ARGUMENTS</h2>
<p><i>relname</i></p>
<p>Name of a local relation, for example foo or myschema.mytab. Include double quotes if the name is mixed-case or contains special characters, for example &quot;FooBar&quot;; without quotes, the string will be folded to lower case.</p>
<p><i>primary_key_attnums</i></p>
<p>Attribute numbers (1-based) of the primary key fields, for example 1 2.</p>
<p><i>num_primary_key_atts</i></p>
<p>The number of primary key fields.</p>
<p><i>src_pk_att_vals_array</i></p>
<p>Values of the primary key fields to be used to look up the local tuple. Each field is represented in text form. An error is thrown if there is no local row with these primary key values.</p>
<p><i>tgt_pk_att_vals_array</i></p>
<p>Values of the primary key fields to be placed in the resulting <b>INSERT</b> command. Each field is represented in text form.</p> <h2>RETURN VALUE</h2>
<p>Returns the requested SQL statement as text.</p> <h2>NOTES</h2>
<p>As of PostgreSQL 9.0, the attribute numbers in <i>primary_key_attnums</i> are interpreted as logical column numbers, corresponding to the column's position in SELECT * FROM relname. Previous versions interpreted the numbers as physical column positions. There is a difference if any column(s) to the left of the indicated column have been dropped during the lifetime of the table.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_build_sql_insert('foo', '1 2', 2, '{&quot;1&quot;, &quot;a&quot;}', '{&quot;1&quot;, &quot;b''a&quot;}');
             dblink_build_sql_insert
--------------------------------------------------
 INSERT INTO foo(f1,f2,f3) VALUES('1','b''a','1')
(1 row)</pre>
