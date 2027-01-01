---
title: "AnyEvent::Impl::Event(3)"
name: "anyevent-impl-event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-event/"
description: "AnyEvent::Impl::Event – AnyEvent adaptor for Event"
---

<p>AnyEvent::Impl::Event – AnyEvent adaptor for Event</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use Event;
  
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make Event work with AnyEvent except by loading Event before creating the first AnyEvent watcher.</p>
<p>The event module is reasonably efficient and generally works correctly even with many watchers, except that its signal handling is inherently racy and requires the wake-up-frequently workaround.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, Event.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
