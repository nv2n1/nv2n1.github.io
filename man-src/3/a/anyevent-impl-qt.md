---
title: "AnyEvent::Impl::Qt(3)"
name: "anyevent-impl-qt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-qt/"
description: "AnyEvent::Impl::Qt – AnyEvent adaptor for Qt"
---

<p>AnyEvent::Impl::Qt – AnyEvent adaptor for Qt</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use Qt;
  
   my $app = Qt::Application \@ARGV; # REQUIRED!
  
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent. You don't have to do anything to make Qt work with AnyEvent except by loading Qt before creating the first AnyEvent watcher <i>and instantiating the</i> <i>Qt::Application object</i>. Failure to do so will result in segfaults, which is why this model doesn't work as a default model and will not be autoprobed (but it will be autodetected when the main program uses Qt).</p>
<p>Qt suffers from the same limitations as Event::Lib and Tk, the workaround is also the same (duplicating file descriptors).</p>
<p>Qt doesn't support idle events, so they are being emulated.</p>
<p>Avoid Qt if you can.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, Qt.</p> <h2>AUTHOR</h2>
<pre>   Marc Lehmann &lt;schmorp@schmorp.de&gt;
   http://anyevent.schmorp.de
</pre>
