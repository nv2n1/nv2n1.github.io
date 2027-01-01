---
title: "AnyEvent::Impl::Glib(3)"
name: "anyevent-impl-glib"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-glib/"
description: "AnyEvent::Impl::Glib – AnyEvent adaptor for Glib"
---

<p>AnyEvent::Impl::Glib – AnyEvent adaptor for Glib</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use Glib;
  
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make Glib work with AnyEvent except by loading Glib before creating the first AnyEvent watcher.</p>
<p>Glib is probably the most inefficient event loop that has ever seen the light of the world: Glib not only scans all its watchers (really, ALL of them, whether I/O-related, timer-related or what not) during each loop iteration, it also does so multiple times and rebuilds the poll list for the kernel each time again, dynamically even. Newer versions of libglib fortunately do not call malloc/free on every single watcher invocation, though.</p>
<p>Glib also enforces certain undocumented behaviours, for example, you cannot always remove active child watchers, and the conditions on when it is valid to do so are not documented. Of course, if you get it wrong, you get &quot;GLib-CRITICAL&quot; messages. This makes it extremely hard to write &quot;correct&quot; glib programs, as you have to study the source code to get it right, and hope future versions don't change any internals.</p>
<p>AnyEvent implements the necessary workarounds, at a small performance cost.</p>
<p>On the positive side, and most importantly, when it works, Glib generally works correctly, no quarrels there.</p>
<p>If you create many watchers (as in: more than two), you might consider one of the Glib::EV, EV::Glib or Glib::Event modules that map Glib to other, more efficient, event loops.</p>
<p>This module uses the default Glib main context for all its watchers.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, Glib.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
