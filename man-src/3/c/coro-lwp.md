---
title: "Coro::LWP(3)"
name: "coro-lwp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-lwp/"
description: "Coro::LWP – make LWP non-blocking - as much as possible"
---

<p>Coro::LWP – make LWP non-blocking - as much as possible</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::LWP; # afterwards LWP should not block</code></pre><h2>ALTERNATIVES</h2>
<p>Over the years, a number of less-invasive alternatives have popped up, which you might find more acceptable than this rather invasive and fragile module. All of them only support HTTP (and sometimes HTTPS).</p>
<dl> 
<dt>AnyEvent::HTTP</dt> 
<dd>Works fine without Coro. Requires using a very different API than LWP. Probably the best choice <i>iff</i> you can do with a completely different event-based API.</dd> 
<dt>LWP::Protocol::AnyEvent::http</dt> 
<dd>Makes LWP use AnyEvent::HTTP. Does not make LWP event-based, but allows Coro threads to schedule unimpeded through its AnyEvent integration. <p>Lets you use the LWP API normally.</p> </dd> 
<dt>LWP::Protocol::Coro::http</dt> 
<dd>Basically the same as above, distinction unclear. :)</dd> 
<dt>AnyEvent::HTTP::LWP::UserAgent</dt> 
<dd>A different user agent implementation, not completely transparent to users, requires Coro.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module tries to make LWP non-blocking with respect to other coroutines as much as possible, and with whatever means it takes.</p>
<p>LWP really tries very hard to be blocking (and relies on a lot of undocumented functionality in IO::Socket), so this module had to be very invasive and must be loaded very early to take the proper effect.</p>
<p>Note that the module AnyEvent::HTTP might offer an alternative to the full LWP that is designed to be non-blocking.</p>
<p>Here is what it currently does (future versions of LWP might require different tricks):</p>
<dl> 
<dt>It loads Coro::Select, overwriting the perl &quot;select&quot; builtin <i>globally</i>.</dt> 
<dd>This is necessary because LWP calls select quite often for timeouts and who-knows-what. <p>Impact: everybody else uses this (slower) version of select, too. It should be quite compatible to perls builtin select, though.</p> </dd> 
<dt>It overwrites Socket::inet_aton with Coro::Util::inet_aton.</dt> 
<dd>This is necessary because LWP might (and does) try to resolve hostnames this way. <p>Impact: some code might not expect coroutine semantics, for example, when you fork you might prefer the blocking variant because other coroutines shouldn't actually run.</p> </dd> 
<dt>It replaces the base class of Net::HTTP, Net::FTP, Net::NNTP.</dt> 
<dd>This is necessary because LWP does not always use select to see whether a filehandle can be read/written without blocking, so the base class &quot;IO::Socket::INET&quot; needs to be replaced by &quot;Coro::Socket&quot;. <p>Impact: Coro::Socket is not at all compatible to IO::Socket::INET. While it duplicates some undocumented functionality required by LWP, it does not have all the methods of IO::Socket::INET and might act quite differently in practise. Also, protocols other than the above mentioned will still block, at least some of the time.</p> </dd>
</dl>
<p>All this likely makes other libraries than just LWP not block, but that's just a side effect you cannot rely on.</p>
<p>Increases parallelism is not supported by all libraries, some might cache data globally.</p> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
