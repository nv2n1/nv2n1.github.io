---

title: "redis-server(1)"
name: "redis-server"
section: "1"
letter: "r"
url: "/docs/linux/man/1-redis-server/"
description: "redis-server – Persistent key-value database"
---

<p>redis-server – Persistent key-value database</p> <h2>SYNOPSIS</h2>
<pre><code>redis-server configfile</code></pre><h2>DESCRIPTION</h2>
<p>Redis is a key-value database. It is similar to memcached but the dataset is not volatile and other datatypes (such as lists and sets) are natively supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt>configfile</dt> 
<dd>Read options from specified configuration file.</dd>
</dl> <h2>NOTES</h2>
<p>On Debian GNU/Linux systems, <b>redis-server</b> is typically started via the <b>/etc/init.d/redis-server</b> initscript, not manually. This defaults to using <b>/etc/redis/redis.conf</b> as a configuration file.</p> <h2>AUTHOR</h2>
<p><b>redis-server</b> was written by Salvatore Sanfilippo.</p>
<p>This manual page was written by Chris Lamb &lt;lamby@debian.org&gt; for the Debian project (but may be used by others).</p>
