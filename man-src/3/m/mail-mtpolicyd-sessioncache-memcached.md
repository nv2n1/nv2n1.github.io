---
title: "Mail::MtPolicyd::SessionCache::Memcached(3)"
name: "mail-mtpolicyd-sessioncache-memcached"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-sessioncache-memcached/"
description: "Mail::MtPolicyd::SessionCache::Memcached – session cache adapter for memcached"
---

<p>Mail::MtPolicyd::SessionCache::Memcached – session cache adapter for memcached</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;SessionCache&gt;
    module = "Memcached"
    #memcached = "memcached"
    # expire session cache entries
    expire = "300"
    # wait timeout will be increased each time 50,100,150,... (usec)
    lock_wait=50
    # abort after n retries
    lock_max_retry=50
    # session lock times out after (sec)
    lock_timeout=10
  &lt;/SessionCache&gt;</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>memcached (default: memcached)</dt> 
<dd>Name of the database connection to use. <p>You have to define this connection first.</p> <p>see Mail::MtPolicyd::Connection::Memcached</p> </dd> 
<dt>expire (default: 5*60)</dt> 
<dd>Timeout in seconds for sessions.</dd> 
<dt>lock_wait (default: 50)</dt> 
<dd>Timeout for retry when session is locked in milliseconds. <p>The retry will be done in multiples of this timeout.</p> <p>When set to 50 retry will be done in 50, 100, 150ms...</p> </dd> 
<dt>lock_max_retry (default: 50)</dt> 
<dd>Maximum number of retries before giving up to obtain lock on a session.</dd> 
<dt>lock_timeout (default: 10)</dt> 
<dd>Timeout of session locks in seconds.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
