---
title: "Qpsmtpd::Connection(3)"
name: "qpsmtpd-connection"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-connection/"
description: "Qpsmtpd::Connection – A single SMTP connection"
---

<p>Qpsmtpd::Connection – A single SMTP connection</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rdns = $qp-&gt;connection-&gt;remote_host;
  my $ip = $qp-&gt;connection-&gt;remote_ip;</code></pre><h2>DESCRIPTION</h2>
<p>This class contains details about an individual SMTP connection. A connection lasts the lifetime of a TCP connection to the SMTP server.</p>
<p>See also Qpsmtpd::Transaction which is a class containing details about an individual SMTP transaction. A transaction lasts from &quot;MAIL FROM&quot; to the end of the &quot;DATA&quot; marker, or a &quot;RSET&quot; command, whichever comes first, whereas a connection lasts until the client disconnects.</p> <h2>API</h2>
<p>These API docs assume you already have a connection object. See the source code if you need to construct one. You can access the connection object via the &quot;Qpsmtpd&quot; object's &quot;$qp-&gt;connection&quot; method.</p> <h3>new ( )</h3>
<p>Instantiates a new Qpsmtpd::Connection object.</p> <h3>start ( %args )</h3>
<p>Initializes the connection object with %args attribute data.</p> <h3>remote_host( )</h3>
<p>The remote host connecting to the server as looked up via reverse dns.</p> <h3>remote_ip( )</h3>
<p>The remote IP address of the connecting host.</p> <h3>remote_port( )</h3>
<p>The remote port.</p> <h3>remote_info( )</h3>
<p>If your server does an ident lookup on the remote host, this is the identity of the remote client.</p> <h3>local_ip( )</h3>
<p>The local ip.</p> <h3>local_port( )</h3>
<p>The local port.</p> <h3>hello( )</h3>
<p>Either &quot;helo&quot; or &quot;ehlo&quot; depending on how the remote client greeted your server.</p>
<p>NOTE: This field is empty during the helo or ehlo hooks, it is only set after a successful return from those hooks.</p> <h3>hello_host( )</h3>
<p>The host name specified in the &quot;HELO&quot; or &quot;EHLO&quot; command.</p>
<p>NOTE: This field is empty during the helo or ehlo hooks, it is only set after a successful return from those hooks.</p> <h3>notes($key [, $value])</h3>
<p>Get or set a note on the connection. This is a piece of data that you wish to attach to the connection and read somewhere else. For example you can use this to pass data between plugins.</p> <h3>clone([%args])</h3>
<p>Returns a copy of the Qpsmtpd::Connection object. The optional args parameter may contain:</p>
<dl> 
<dt>no_reset (1|0)</dt> 
<dd>If true, do not reset the original connection object, the author has to care about that: only the cloned connection object is reset at the end of the connection</dd>
</dl> <h3>relay_client( )</h3>
<p>True if the client is allowed to relay messages.</p>
