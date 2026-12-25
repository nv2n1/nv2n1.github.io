---

title: "dblink_send_query(3)"
name: "dblink_send_query"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_send_query/"
description: "dblink_send_query – sends an async query to a remote database"
---

<p>dblink_send_query – sends an async query to a remote database</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_send_query(text connname, text sql) returns int</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_send_query</b> sends a query to be executed asynchronously, that is, without immediately waiting for the result. There must not be an async query already in progress on the connection.</p>
<p>After successfully dispatching an async query, completion status can be checked with <b>dblink_is_busy</b>, and the results are ultimately collected with <b>dblink_get_result</b>. It is also possible to attempt to cancel an active async query using <b>dblink_cancel_query</b>.</p> <h2>ARGUMENTS</h2>
<p><i>connname</i></p>
<p>Name of the connection to use.</p>
<p><i>sql</i></p>
<p>The SQL statement that you wish to execute in the remote database, for example select * from pg_class.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 if the query was successfully dispatched, 0 otherwise.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_send_query('dtest1', 'SELECT * FROM foo WHERE f1 &lt; 3');</pre>
