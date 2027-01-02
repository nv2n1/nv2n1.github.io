---
title: "Mail::MtPolicyd::Connection::Memcached(3)"
name: "mail-mtpolicyd-connection-memcached"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-connection-memcached/"
description: "Mail::MtPolicyd::Connection::Memcached – a memcached connection plugin for mtpolicyd"
---

<p>Mail::MtPolicyd::Connection::Memcached – a memcached connection plugin for mtpolicyd</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Connection memcached&gt;
    module = "Memcached"
    servers = "127.0.0.1:11211"
    # namespace = "mt-"
  &lt;/Connection&gt;</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>servers (default: 127.0.0.1:11211)</dt> 
<dd>Comma separated list for memcached servers to connect.</dd> 
<dt>debug (default: 0)</dt> 
<dd>Enable to debug memcached connection.</dd> 
<dt>namespace (default: '')</dt> 
<dd>Set a prefix used for all keys of this connection.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
