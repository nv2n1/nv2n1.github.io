---
title: "AnyEvent::Impl::Perl(3)"
name: "anyevent-impl-perl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-perl/"
description: "AnyEvent::Impl::Perl – AnyEvent adaptor for AnyEvent's pure perl AnyEvent::Loop"
---

<p>AnyEvent::Impl::Perl – AnyEvent adaptor for AnyEvent's pure perl AnyEvent::Loop</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use AnyEvent::Loop;
   # this module gets loaded automatically as required</code></pre><h2>DESCRIPTION</h2>
<p>This module provides transparent support for AnyEvent in case no other event loop could be found or loaded.</p>
<p>If you want to use this module instead of autoloading another event loop you can simply load AnyEvent::Loop before creating the first watcher.</p>
<p>Naturally, it supports all features of AnyEvent.</p>
<p>See AnyEvent::Loop for more details on performance characteristics.</p> <h2>SEE ALSO</h2>
<p>AnyEvent.</p> <h2>AUTHOR</h2>
<pre>   Marc Lehmann &lt;schmorp@schmorp.de&gt;
   http://anyevent.schmorp.de
</pre>
