---

title: "radzap(1)"
name: "radzap"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radzap/"
description: "radzap – remove rogue entries from the active sessions database"
---

<p>radzap – remove rogue entries from the active sessions database</p> <h2>SYNOPSIS</h2>
<pre><code>radzap [-d raddb_directory] [-h] [-N nas_ip_address] [-P nas_port] [-u user] [-U user] [-x] server[:port] secret</code></pre><h2>DESCRIPTION</h2>
<p>The FreeRADIUS server can be configured to maintain an active session database in a file called <i>radutmp</i>. Commands like <b><a href="/docs/linux/man/1-radwho/">radwho</a></b>(1) use this database. Sometimes that database can get out of sync, and then it might contain rogue entries. <b>radzap</b> can clean up this database.</p>
<p>As of FreeRADIUS 1.1.0, <b>radzap</b> is a simple shell-script wrapper around <b><a href="/docs/linux/man/1-radwho/">radwho</a></b>(1) and <b><a href="/docs/linux/man/1-radclient/">radclient</a></b>(1).</p>
<p>The sessions are &quot;zapped&quot; by sending an Accounting-Request packet which contains the information necessary for the server to delete the session record. <b>radzap</b> sends a packet to the server, rather than writing to <i>radutmp</i> directly, because session records may also be maintained in SQL.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>raddb_directory</i></dt> 
<dd>The directory that contains the RADIUS configuration files. <b>radzap</b> reads <i>radiusd.conf</i> to determine the location of the <i>radutmp</i> file.</dd> 
<dt>-h</dt> 
<dd>Print usage help information.</dd> 
<dt>-N <i>nas_ip_address</i></dt> 
<dd>Zap the entries which match the given NAS IP address.</dd> 
<dt>-P <i>nas_port</i></dt> 
<dd>Zap the entries which match the given NAS port.</dd> 
<dt>-u <i>user</i></dt> 
<dd>Zap the entries which match the given username (case insensitive).</dd> 
<dt>-U <i>user</i></dt> 
<dd>Zap the entries which match the given username (case sensitive).</dd> 
<dt>-x</dt> 
<dd>Enable debugging output.</dd> 
<dt>server[:port]</dt> 
<dd>The hostname or IP address of the remote server. Optionally a UDP port can be specified. If no UDP port is specified, it is looked up in <i>/etc/services</i>. The service name looked for is <b>radacct</b> for accounting packets, and <b>radius</b> for all other requests. If a service is not found in <i>/etc/services</i>, 1813 and 1812 are used respectively.</dd> 
<dt>secret</dt> 
<dd>The shared secret for this client. It needs to be defined on the radius server side too, for the IP address you are sending the radius packets from.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-radwho/">radwho</a>(1), <a href="/docs/linux/man/1-radclient/">radclient</a>(1), <a href="/docs/linux/man/8-radiusd/">radiusd</a>(8), <a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a>(5).</p> <h2>AUTHOR</h2>
<p>Alan DeKok &lt;aland@ox.org&gt;</p>
