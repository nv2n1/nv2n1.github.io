---
title: "AnyEvent::Impl::Irssi(3)"
name: "anyevent-impl-irssi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-irssi/"
description: "AnyEvent::Impl::Irssi – AnyEvent adaptor for Irssi"
---

<p>AnyEvent::Impl::Irssi – AnyEvent adaptor for Irssi</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
  
   # this module gets loaded automatically when running under irssi</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make Irssi scripts work with AnyEvent.</p>
<p>Limitations of this backend and implementation details:</p>
<ul> <li>This backend does not support blocking waits. <p>That means you must set a callback on any condvars, or otherwise make sure to never call &quot;recv&quot; on a condvar that hasn't been signalled yet.</p> </li> <li>Child exits will be handled by AnyEvent. <p>AnyEvent will take over child handling, as Irssi only polls for children once/second and cannot handle unspecific child watchers.</p> <p>This <i>should</i> have no negative effect, as AnyEvent will emit a pidwait signal just like irssi itself would.</p> </li> <li>Artificial timer delays. <p>Irssi artificially enforces timers to have at least a 10ms delay (by croaking, even).</p> <p>This means that some applications will be limited to a rate of 100Hz (for example, Coro::AnyEvent thread scheduling).</p> </li> <li>Irssi leaks memory like hell. <p>Yeah.</p> </li>
</ul>
<p>Apart from that, documentation is notoriously wrong (e.g. file handles are not supported by &quot;input_add&quot;, contrary to documentation), hooking into irssi has to be done in... weird... ways, but otherwise, Irssi is surprisingly full-featured (for basically being a hack).</p> <h2>SEE ALSO</h2>
<p>AnyEvent, Irssi.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
