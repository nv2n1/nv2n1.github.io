---

title: "dblink_get_notify(3)"
name: "dblink_get_notify"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_get_notify/"
description: "dblink_get_notify – retrieve async notifications on a connection"
---

<p>dblink_get_notify – retrieve async notifications on a connection</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_get_notify() returns setof (notify_name text, be_pid int, extra text)
dblink_get_notify(text connname) returns setof (notify_name text, be_pid int, extra text)</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_get_notify</b> retrieves notifications on either the unnamed connection, or on a named connection if specified. To receive notifications via dblink, <b>LISTEN</b> must first be issued, using <b>dblink_exec</b>. For details see <b><a href="/docs/linux/man/7-listen/">LISTEN</a></b>(7) and <b><a href="/docs/linux/man/7-notify/">NOTIFY</a></b>(7).</p> <h2>ARGUMENTS</h2>
<p><i>connname</i></p>
<p>The name of a named connection to get notifications on.</p> <h2>RETURN VALUE</h2>
<p>Returns setof (notify_name text, be_pid int, extra text), or an empty set if none.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_exec('LISTEN virtual');
 dblink_exec
-------------
 LISTEN
(1 row)
SELECT * FROM dblink_get_notify();
 notify_name | be_pid | extra
-------------+--------+-------
(0 rows)
NOTIFY virtual;
NOTIFY
SELECT * FROM dblink_get_notify();
 notify_name | be_pid | extra
-------------+--------+-------
 virtual     |   1229 |
(1 row)</pre>
