---

title: "dblink_open(3)"
name: "dblink_open"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_open/"
description: "dblink_open – opens a cursor in a remote database"
---

<p>dblink_open – opens a cursor in a remote database</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_open(text cursorname, text sql [, bool fail_on_error]) returns text
dblink_open(text connname, text cursorname, text sql [, bool fail_on_error]) returns text</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_open()</b> opens a cursor in a remote database. The cursor can subsequently be manipulated with <b>dblink_fetch()</b> and <b>dblink_close()</b>.</p> <h2>ARGUMENTS</h2>
<p><i>connname</i></p>
<p>Name of the connection to use; omit this parameter to use the unnamed connection.</p>
<p><i>cursorname</i></p>
<p>The name to assign to this cursor.</p>
<p><i>sql</i></p>
<p>The <b>SELECT</b> statement that you wish to execute in the remote database, for example select * from pg_class.</p>
<p><i>fail_on_error</i></p>
<p>If true (the default when omitted) then an error thrown on the remote side of the connection causes an error to also be thrown locally. If false, the remote error is locally reported as a NOTICE, and the function's return value is set to ERROR.</p> <h2>RETURN VALUE</h2>
<p>Returns status, either OK or ERROR.</p> <h2>NOTES</h2>
<p>Since a cursor can only persist within a transaction, <b>dblink_open</b> starts an explicit transaction block (<b>BEGIN</b>) on the remote side, if the remote side was not already within a transaction. This transaction will be closed again when the matching <b>dblink_close</b> is executed. Note that if you use <b>dblink_exec</b> to change data between <b>dblink_open</b> and <b>dblink_close</b>, and then an error occurs or you use <b>dblink_disconnect</b> before <b>dblink_close</b>, your change <i>will be lost</i> because the transaction will be aborted.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_connect('dbname=postgres options=-csearch_path=');
 dblink_connect
----------------
 OK
(1 row)
SELECT dblink_open('foo', 'select proname, prosrc from pg_proc');
 dblink_open
-------------
 OK
(1 row)</pre>
