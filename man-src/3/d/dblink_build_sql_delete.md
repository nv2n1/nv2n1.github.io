---

title: "dblink_build_sql_delete(3)"
name: "dblink_build_sql_delete"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_build_sql_delete/"
description: "dblink_build_sql_delete – builds a DELETE statement using supplied values for primary key field values"
---

<p>dblink_build_sql_delete – builds a DELETE statement using supplied values for primary key field values</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_build_sql_delete(text relname,
                        int2vector primary_key_attnums,
                        integer num_primary_key_atts,
                        text[] tgt_pk_att_vals_array) returns text</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_build_sql_delete</b> can be useful in doing selective replication of a local table to a remote database. It builds an SQL <b>DELETE</b> command that will delete the row with the given primary key values.</p> <h2>ARGUMENTS</h2>
<p><i>relname</i></p>
<p>Name of a local relation, for example foo or myschema.mytab. Include double quotes if the name is mixed-case or contains special characters, for example &quot;FooBar&quot;; without quotes, the string will be folded to lower case.</p>
<p><i>primary_key_attnums</i></p>
<p>Attribute numbers (1-based) of the primary key fields, for example 1 2.</p>
<p><i>num_primary_key_atts</i></p>
<p>The number of primary key fields.</p>
<p><i>tgt_pk_att_vals_array</i></p>
<p>Values of the primary key fields to be used in the resulting <b>DELETE</b> command. Each field is represented in text form.</p> <h2>RETURN VALUE</h2>
<p>Returns the requested SQL statement as text.</p> <h2>NOTES</h2>
<p>As of PostgreSQL 9.0, the attribute numbers in <i>primary_key_attnums</i> are interpreted as logical column numbers, corresponding to the column's position in SELECT * FROM relname. Previous versions interpreted the numbers as physical column positions. There is a difference if any column(s) to the left of the indicated column have been dropped during the lifetime of the table.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_build_sql_delete('&quot;MyFoo&quot;', '1 2', 2, '{&quot;1&quot;, &quot;b&quot;}');
           dblink_build_sql_delete
---------------------------------------------
 DELETE FROM &quot;MyFoo&quot; WHERE f1='1' AND f2='b'
(1 row)</pre>
