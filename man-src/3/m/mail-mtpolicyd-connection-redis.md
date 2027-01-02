---
title: "Mail::MtPolicyd::Connection::Redis(3)"
name: "mail-mtpolicyd-connection-redis"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-connection-redis/"
description: "Mail::MtPolicyd::Connection::Redis – a mtpolicy connection for redis databases"
---

<p>Mail::MtPolicyd::Connection::Redis – a mtpolicy connection for redis databases</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Connection redis&gt;
    server = "127.0.0.1:6379"
    # or
    # sock = "/path/to/sock"
    # or
    # sentinels = "127.0.0.1:12345,127.0.0.1:23456"
    # service = "mymaster"
    db = 0
    # password = "secret"
  &lt;/Connection&gt;</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>server (default: '127.0.0.1:6379')</dt> 
<dd>Connect to redis server with TCP/IP. <p>Format: &lt;host&gt;:&lt;port&gt;</p> </dd> 
<dt>sock (default: undef)</dt> 
<dd>Connect to redis server UNIX domain socket. <p>Specify the path to the UNIX domain socket.</p> </dd> 
<dt>sentinels (default: undef)</dt> 
<dd>Specify a comma separated list of sentinel instances to contact for finding the master for the service specified by &quot;service&quot; below.</dd> 
<dt>service (default: undef)</dt> 
<dd>Specify the service to ask the sentinel servers for.</dd> 
<dt>debug (default: 0)</dt> 
<dd>Set to 1 to enable debugging of redis connection.</dd> 
<dt>password (default: undef)</dt> 
<dd>Set password if required for redis connection.</dd> 
<dt>db (default: 0)</dt> 
<dd>Select a redis database to use.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
