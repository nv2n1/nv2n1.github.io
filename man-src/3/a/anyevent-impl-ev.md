---
title: "AnyEvent::Impl::EV(3)"
name: "anyevent-impl-ev"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-ev/"
description: "AnyEvent::Impl::EV – AnyEvent adaptor for EV"
---

<p>AnyEvent::Impl::EV – AnyEvent adaptor for EV</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use EV;
  
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make EV work with AnyEvent except by loading EV before creating the first AnyEvent watcher.</p>
<p>EV is the fastest event library for perl, and best supported by AnyEvent. Most functions from the AE API are implemented as direct aliases to EV functions, so using EV via AE is as fast as using EV directly.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, EV.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
