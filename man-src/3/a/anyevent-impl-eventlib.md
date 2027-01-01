---
title: "AnyEvent::Impl::EventLib(3)"
name: "anyevent-impl-eventlib"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-eventlib/"
description: "AnyEvent::Impl::EventLib – AnyEvent adaptor for Event::Lib"
---

<p>AnyEvent::Impl::EventLib – AnyEvent adaptor for Event::Lib</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use Event::Lib;
  
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make Event work with AnyEvent except by loading Event::Lib before creating the first AnyEvent watcher.</p>
<p>Note: the AnyEvent author has not found recent releases of Event::Lib to be even remotely working (not even the examples from the manpage or the testsuite work), so this event backend should be avoided (or somebody should step up and maintain it, hint, hint).</p>
<p>The Event::Lib module suffers from the same limitations and bugs as libevent, most notably it kills already-installed watchers on a file descriptor and it is unable to support fork. These are not fatal issues, and are worked-around by this module, but the Event::Lib perl module itself has many additional bugs such as taking references to file handles and callbacks instead of making a copy or freeing still-allocated scalars, causing memory corruption and random crashes. Only Tk rivals it in its brokenness.</p>
<p>This adaptor module employs the same workaround around the watcher problems as Tk and should therefore be avoided. (This was done for simplicity, one could in theory work around the problems with lower overhead by managing our own watchers).</p>
<p>Event::Lib also leaks file handles and memory and tends to just exit on problems.</p>
<p>It also doesn't work around the Windows bug of not signalling TCP connection failures.</p>
<p>It also doesn't work with many special devices on Linux (<i>/dev/random</i> works, <i>/dev/urandom</i> fails, <i>/dev/tty</i> works, <i>/dev/null</i> fails and so on).</p>
<p>Event::Lib does not support idle watchers. They could be emulated using low-priority timers but as the priority range (and availability) is not queryable nor guaranteed, and the default priority is likely the lowest one, this module cannot use them.</p>
<p>Avoid Event::Lib if you can.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, Event::Lib.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
