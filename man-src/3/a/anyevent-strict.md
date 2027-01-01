---
title: "AnyEvent::Strict(3)"
name: "anyevent-strict"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-strict/"
description: "AnyEvent::Strict – force strict mode on for the whole process"
---

<p>AnyEvent::Strict – force strict mode on for the whole process</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::Strict;
   # strict mode now switched on</code></pre><h2>DESCRIPTION</h2>
<p>This module implements AnyEvent's strict mode.</p>
<p>Loading it makes AnyEvent check all arguments to AnyEvent-methods, at the expense of being slower (often the argument checking takes longer than the actual function). It also wraps all callbacks to check for modifications of $_, which indicates a programming bug inside the watcher callback.</p>
<p>Normally, you don't load this module yourself but instead use it indirectly via the &quot;PERL_ANYEVENT_STRICT&quot; environment variable (see AnyEvent). However, this module can be loaded manually at any time.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
