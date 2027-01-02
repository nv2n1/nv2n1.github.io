---
title: "Event::generic(3)"
name: "event-generic"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-generic/"
description: "Event::generic – generic event handling"
---

<p>Event::generic – generic event handling</p> <h2>SYNOPSIS</h2>
<pre><code> use Event::generic;
 $source = Event::generic::Source-&gt;new;
 $w = Event-&gt;generic(source =&gt; $source, ...);
 $w = $source-&gt;watch(...);
 $source = $w-&gt;source;
 $w-&gt;source($source);
 $source-&gt;event;
 $source-&gt;event($data);
 $data = $event-&gt;data;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a watcher type within the &quot;Event&quot; framework. You must understand the architecture of the &quot;Event&quot; system in order to understand this document.</p>
<p>This module provides a system of reified event sources and watchers watching those sources. Events are generated solely by a method on the event source object. The events may carry arbitrary data to the event handler callbacks. This module is intended for situations where the events of interest are best determined by Perl code.</p> <h2>CLASSES</h2>
<dl> 
<dt>Event::generic::Source</dt> 
<dd>A reified event source.</dd> 
<dt>Event::generic</dt> 
<dd>A watcher that can watch &quot;Event::generic::Source&quot; event sources.</dd> 
<dt>Event::Event::Dataful</dt> 
<dd>A (target) event that can carry arbitrary data.</dd>
</dl> <h2>EVENT SOURCE CLASS</h2> <h3>Constructor</h3>
<dl> 
<dt>Event::generic::Source-&gt;new</dt> 
<dd>Creates and returns a new event source.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>$source-&gt;event</dt> 
 
<dt>$source-&gt;event(DATA)</dt> 
<dd>The invocation of this method is a source event for watchers of the event source. When this method is called, each active watcher of the event source generates a target event. The <i>DATA</i>, if supplied, is copied into the target event objects, from which it can be retrieved using the data() method.</dd> 
<dt>$source-&gt;watch(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates and returns a new watcher, configured to watch this event source. The standard watcher attributes may be specified as arguments. The watcher returned is an ordinary &quot;Event::generic&quot;, and may be reconfigured to watch a different event source.</dd>
</dl> <h2>WATCHER CLASS</h2> <h3>Type-specific attributes</h3>
<dl> 
<dt>source =&gt; $source</dt> 
<dd>The event source to watch. This must be either an &quot;Event::generic::Source&quot; object or &quot;undef&quot;. When set to &quot;undef&quot;, no source is being watched, and the watcher cannot be started.</dd>
</dl> <h2>EVENT CLASS</h2> <h3>Type-specific methods</h3>
<dl> 
<dt>$event-&gt;data</dt> 
<dd>Returns the data associated with the event, which may be any scalar. This is read-only, and is set by the event source.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Event</p>
