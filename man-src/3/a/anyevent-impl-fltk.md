---
title: "AnyEvent::Impl::FLTK(3)"
name: "anyevent-impl-fltk"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-fltk/"
description: "AnyEvent::Impl::FLTK – AnyEvent adaptor for FLTK (Fast Light Toolkit version two)"
---

<p>AnyEvent::Impl::FLTK – AnyEvent adaptor for FLTK (Fast Light Toolkit version two)</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use FLTK;
  
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make FLTK work with AnyEvent except by loading FLTK before creating the first AnyEvent watcher.</p>
<p>This implementation is not to be confused with AnyEvent::Impl::FLTK by Sanko Robinson. That implementation is completely broken, and the author is apparently unreachable.</p>
<p>In any case, FLTK suffers from typical GUI-ToolKit diseases, such as O(n) or worse for every operation (adding a timer, destroying a timer etc.), the typical Not-Well-Tested Perl Interface disases such as non-random memory corruption and the typical Event-Loop-as-an-Afterthrough issues, such as multiple watchers on the same fd silently overwriting the others.</p>
<p>It doesn't have native idle, signal or child watchers, so all of these are emulated.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, FLTK.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
