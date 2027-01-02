---
title: "Redis::Fast::Sentinel(3)"
name: "redis-fast-sentinel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis-fast-sentinel/"
description: "Redis::Fast::Sentinel – This is a subclass of the Redis::Fast module, specialized into connecting to a Sentinel instance."
---

<pre>    Redis::Fast::Sentinel - connect to a Sentinel instance
</pre> <h2>SYNOPSIS</h2>
<pre><code>    my $sentinel = Redis::Fast::Sentinel-&gt;new( ... );
    my $service_address = $sentinel-&gt;get_service_address('mymaster');
    my @masters = $sentinel-&gt;get_masters;</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of the Redis::Fast module, specialized into connecting to a Sentinel instance. Inherits from the &quot;Redis::Fast&quot; package;</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>See &quot;new&quot; in Redis::Fast. All parameters are supported, except &quot;sentinels&quot; and &quot;service&quot;, which are silently ignored.</p> <h2>METHODS</h2>
<p>All the methods of the &quot;Redis::Fast&quot; package are supported, plus the additional following methods:</p> <h3>get_service_address</h3>
<p>Takes the name of a service as parameter, and returns either void (empty list) if the master couldn't be found, the string 'IDONTKNOW' if the service is in the sentinel config but cannot be reached, or the string &quot;$ip:$port&quot; if the service were found.</p> <h3>get_masters</h3>
<p>Returns a list of HashRefs representing all the master redis instances that this sentinel monitors.</p>
