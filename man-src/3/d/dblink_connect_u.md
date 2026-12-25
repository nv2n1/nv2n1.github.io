---

title: "dblink_connect_u(3)"
name: "dblink_connect_u"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_connect_u/"
description: "dblink_connect_u – opens a persistent connection to a remote database, insecurely"
---

<p>dblink_connect_u – opens a persistent connection to a remote database, insecurely</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_connect_u(text connstr) returns text
dblink_connect_u(text connname, text connstr) returns text</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_connect_u()</b> is identical to <b>dblink_connect()</b>, except that it will allow non-superusers to connect using any authentication method.</p>
<p>If the remote server selects an authentication method that does not involve a password, then impersonation and subsequent escalation of privileges can occur, because the session will appear to have originated from the user as which the local PostgreSQL server runs. Also, even if the remote server does demand a password, it is possible for the password to be supplied from the server environment, such as a ~/.pgpass file belonging to the server's user. This opens not only a risk of impersonation, but the possibility of exposing a password to an untrustworthy remote server. Therefore, <b>dblink_connect_u()</b> is initially installed with all privileges revoked from PUBLIC, making it un-callable except by superusers. In some situations it may be appropriate to grant EXECUTE permission for <b>dblink_connect_u()</b> to specific users who are considered trustworthy, but this should be done with care. It is also recommended that any ~/.pgpass file belonging to the server's user <i>not</i> contain any records specifying a wildcard host name.</p>
<p>For further details see <b>dblink_connect()</b>.</p>
