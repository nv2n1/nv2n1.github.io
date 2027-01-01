---
title: "AnyEvent::Impl::Cocoa(3)"
name: "anyevent-impl-cocoa"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-cocoa/"
description: "AnyEvent::Impl::Cocoa – AnyEvent adaptor for Cocoa::EventLoop"
---

<p>AnyEvent::Impl::Cocoa – AnyEvent adaptor for Cocoa::EventLoop</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent;
    use Cocoa::EventLoop;
    
    # do something</code></pre><h2>DESCRIPTION</h2>
<p>This module provides NSRunLoop support to AnyEvent.</p>
<p>NSRunLoop is an event loop for Cocoa applications, wrapped by Cocoa::EventLoop. By using this module, you can use Cocoa based API in your AnyEvent application, or AnyEvent within Cocoa applications.</p>
<p>It does not support blocking waits.</p> <h2>BUGS</h2>
<p>Right now, Cocoa::EventLoop (and this module) are in an early development phase and has some shortcomings and likely bugs.</p>
<p>For example, there seems to be no way to just handle a single event with Cocoa (is there nothing they can implement properly?), so this module currently wakes up at least ten times a second when waiting for events. Also, events caused by timers might get delayed by up to 0.1 seconds.</p> <h2>AUTHORS</h2>
<p>Daisuke Murase &lt;typester@cpan.org&gt;, Marc Lehmann &lt;schmorp@schmorp.de&gt;.</p> <h2>COPYRIGHTS</h2>
<pre>   Copyright (c) 2009 by KAYAC Inc.
   Copyright (c) 2010,2011 by Marc Lehmann &lt;schmorp@schmorp.de&gt;
</pre>
