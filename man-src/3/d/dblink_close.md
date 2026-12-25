---

title: "dblink_close(3)"
name: "dblink_close"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_close/"
description: "dblink_close – closes a cursor in a remote database"
---

<p>dblink_close – closes a cursor in a remote database</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_close(text cursorname [, bool fail_on_error]) returns text
dblink_close(text connname, text cursorname [, bool fail_on_error]) returns text</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_close</b> closes a cursor previously opened with <b>dblink_open</b>.</p> <h2>ARGUMENTS</h2>
<p><i>connname</i></p>
<p>Name of the connection to use; omit this parameter to use the unnamed connection.</p>
<p><i>cursorname</i></p>
<p>The name of the cursor to close.</p>
<p><i>fail_on_error</i></p>
<p>If true (the default when omitted) then an error thrown on the remote side of the connection causes an error to also be thrown locally. If false, the remote error is locally reported as a NOTICE, and the function's return value is set to ERROR.</p> <h2>RETURN VALUE</h2>
<p>Returns status, either OK or ERROR.</p> <h2>NOTES</h2>
<p>If <b>dblink_open</b> started an explicit transaction block, and this is the last remaining open cursor in this connection, <b>dblink_close</b> will issue the matching <b>COMMIT</b>.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_connect('dbname=postgres options=-csearch_path=');
 dblink_connect
----------------
 OK
(1 row)
SELECT dblink_open('foo', 'select proname, prosrc from pg_proc');
 dblink_open
-------------
 OK
(1 row)
SELECT dblink_close('foo');
 dblink_close
--------------
 OK
(1 row)</pre>
