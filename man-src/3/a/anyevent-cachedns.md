---
title: "AnyEvent::CacheDNS(3)"
name: "anyevent-cachedns"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-cachedns/"
description: "AnyEvent::CacheDNS – Simple DNS resolver with caching"
---

<p>AnyEvent::CacheDNS – Simple DNS resolver with caching</p> <h2>SYNOPSIS</h2>
<pre><code>        use AnyEvent;
        use AnyEvent::HTTP;
        
        # Register our DNS resolver as the default resolver
        use AnyEvent::CacheDNS ':register';
        
        # Use AnyEvent as ususal
        my $cond = AnyEvent-&gt;condvar;
        http_get "http://search.cpan.org/", sub { $cond-&gt;send(); };
        $cond-&gt;recv();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a very simple DNS resolver that caches its results and can improve the connection times to remote hosts.</p> <h2>Import</h2>
<p>It's possible to register the this class as AnyEvent's main DNS resolver by passing the tag &quot;:register&quot; in the &quot;use&quot; statement.</p> <h2>METHODS</h2> <h3>register</h3>
<p>Registers a new DNS cache instance as AnyEvent's global DNS resolver.</p> <h3>ENVIRONMENT</h3>
<dl> 
<dt>&quot;PERL_ANYEVENT_DNS_TTL&quot;</dt> 
<dd>The effect of setting this variable differs depending on AnyEvent version.</dd>
</dl> <dl> 
<dt>AnyEvent 5.x</dt> 
<dd>Default DNS response record cache TTL for older AnyEvent versions. AnyEvent::DNS &lt;= 6.x doesn't report record TTL and records get cached for infinite amount of time, therefore running programs won't detect if cached DNS records have changed. <p><b>NOTE</b>: Setting this variable to 0 disables purging records from cache.</p> </dd> 
<dt>AnyEvent 6.x</dt> 
<dd>Newer versions of AnyEvent report DNS record TTL so records will be purged from the cache after <b>their</b> TTL expires. Setting this variable to any positive integer <b>OVERRIDES</b> the TTL for all records to the specified value, setting variable to 0 disables purging records from the cache.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Emmanuel Rodriguez &lt;potyl@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>(C) 2011 Emmanuel Rodriguez - All Rights Reserved.</p>
