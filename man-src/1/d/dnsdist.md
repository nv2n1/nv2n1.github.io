---

title: "dnsdist(1)"
name: "dnsdist"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsdist/"
description: "dnsdist – A DNS and DoS aware, scriptable loadbalancer"
---

<p>dnsdist – A DNS and DoS aware, scriptable loadbalancer</p> <h2>SYNOPSIS</h2>
<pre><code>dnsdist [&lt;option&gt;...] [address]...</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsdist</b> receives DNS queries and relays them to one or more downstream servers. It subsequently sends back responses to the original requestor.</p>
<p><b>dnsdist</b> operates over TCP and UDP, and strives to deliver very high performance over both.</p>
<p>Currently, queries are sent to the downstream server with the least outstanding queries. This effectively implies load balancing, making sure that slower servers get less queries.</p>
<p>If a reply has not come in after a few seconds, it is removed from the queue, but in the short term, timeouts do cause a server to get less traffic.</p>
<p>IPv4 and IPv6 operation can be mixed and matched, in other words, queries coming in over IPv6 could be forwarded to IPv4 and vice versa.</p>
<p><b>dnsdist</b> is scriptable in Lua, see the dnsdist documentation for more information on this.</p> <h2>SCOPE</h2>
<p><b>dnsdist</b> does not 'think' about DNS queries, it restricts itself to measuring response times and error codes and routing questions accordingly. It comes with a very high performance packet-cache.</p>
<p>The goal for dnsdist is to remain simple. If more powerful loadbalancing is required, dedicated hardware or software is recommended. Linux Virtual Server for example is often mentioned.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b><i> &lt;netmask&gt;,<b></b></i><b><b> --acl</b></b><i><b> &lt;netmask&gt;</b></i></dt> 
<dd>Add <i>netmask</i> to the ACL.</dd> 
<dt><b>-C</b><i> &lt;file&gt;,<b></b></i><b><b> --config</b></b><i><b> &lt;file&gt;</b></i></dt> 
<dd>Load configuration from <i>file</i>.</dd> 
<dt><b>--check-config</b></dt> 
<dd>Test the configuration file (which may be set with <b>--config</b> or <b>-C</b>) for errors. dnsdist will show the errors and exit with a non-zero exit-code when errors are found.</dd> 
<dt><b>-c</b><i> &lt;address&gt;,<b></b></i><b><b> --client</b></b><i><b> &lt;address&gt;</b></i></dt> 
<dd>Operate as a client, connect to dnsdist. This will read the dnsdist configuration for the <b>controlSocket</b> statement and connect to it. When <i>address</i> (with an optional port number) is set, dnsdist will connect to that instead.</dd> 
<dt><b>-k</b><i> &lt;key&gt;,<b></b></i><b><b> --setkey</b></b><i><b> &lt;key&gt;</b></i></dt> 
<dd>When operating as a client(<b>-c</b>, <b>--client</b>), use <i>key</i> as shared secret to connect to dnsdist. This should be the same key that is used on the server (set with <b>setKey()</b>). Note that this will leak the key into your shell's history and into the systems running process list. Only available when dnsdist is compiled with libsodium or libcrypto support.</dd> 
<dt><b>-e<b>,</b><b></b></b><i><b>--execute</b></i><b><b> &lt;command&gt;</b></b></dt> 
<dd>Connect to dnsdist and execute <i>command</i>.</dd> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Display a helpful message and exit.</dd> 
<dt><b>-l<b>,</b><b></b></b><i><b>--local</b></i><b><b> &lt;address&gt;</b></b></dt> 
<dd>Bind to <i>address</i>, Supply as many addresses (using multiple <b>--local</b> statements) to listen on as required. Specify IPv4 as 0.0.0.0:53 and IPv6 as [::]:53.</dd> 
<dt><b>--supervised</b></dt> 
<dd>Run in foreground, but do not spawn a console. Use this switch to run dnsdist inside a supervisor (use with e.g. systemd and daemontools).</dd> 
<dt><b>--disable-syslog</b></dt> 
<dd>Disable logging to syslog. Use this when running inside a supervisor that handles logging (like systemd).</dd> 
<dt><b>--log-timestamps</b></dt> 
<dd>Prepend timestamps to messages logged to standard out.</dd> 
<dt><b>-u<b>,</b><b></b></b><i><b>--uid</b></i><b><b> &lt;uid&gt;</b></b></dt> 
<dd>Change the process user to <i>uid</i> after binding sockets. <i>uid</i> can be a name or number.</dd> 
<dt><b>-g<i>,</i><b></b></b><i><b>--gid</b></i><b><b> &lt;gid&gt;</b></b></dt> 
<dd>Change the process group to <i>gid</i> after binding sockets. <i>gid</i> Can be a name or number.</dd> 
<dt><b>-V<i>,</i><b> --version</b></b></dt> 
<dd>Show the dnsdist version and exit.</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose.</dd>
</dl><p><b>address</b> are any number of downstream DNS servers, in the same syntax as used with <b>--local</b>. If the port is not specified, 53 is used.</p> <h2>BUGS</h2>
<p>Right now, the TCP support has some rather arbitrary limits.</p> <h2>RESOURCES</h2>
<p>Website: <i>https://dnsdist.org</i></p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV and its contributors</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV and its contributors</p>
