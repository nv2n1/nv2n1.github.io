---
title: "Redis::Sentinel(3)"
name: "redis-sentinel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis-sentinel/"
description: "Redis::Sentinel – Redis Sentinel interface"
---

<p>Redis::Sentinel – Redis Sentinel interface</p> <h2>VERSION</h2>
<p>version 2.000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $sentinel = Redis::Sentinel-&gt;new( ... );
    my $service_address = $sentinel-&gt;get_service_address('mymaster');
    my @masters = $sentinel-&gt;get_masters;</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of the Redis module, specialized into connecting to a Sentinel instance. Inherits from the &quot;Redis&quot; package;</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>See &quot;new&quot; in Redis.pm. All parameters are supported, except &quot;sentinels&quot; and &quot;service&quot;, which are silently ignored.</p> <h2>METHODS</h2>
<p>All the methods of the &quot;Redis&quot; package are supported, plus the additional following methods:</p> <h3>get_service_address</h3>
<p>Takes the name of a service as parameter, and returns either void (emptly list) if the master couldn't be found, the string 'IDONTKNOW' if the service is in the sentinel config but cannot be reached, or the string &quot;$ip:$port&quot; if the service were found.</p> <h3>get_masters</h3>
<p>Returns a list of HashRefs representing all the master redis instances that this sentinel monitors.</p> <h2>AUTHORS</h2>
<ul> <li>Pedro Melo &lt;melo@cpan.org&gt;</li> <li>Damien Krotkine &lt;dams@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Pedro Melo, Damien Krotkine.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
