---
title: "Event::Distributor::_Event(3)"
name: "event-distributor-_event"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-distributor-_event/"
description: "\"Event::Distributor::_Event\" – base class for Event::Distributor events"
---

<p>&quot;Event::Distributor::_Event&quot; – base class for Event::Distributor events</p> <h2>DESCRIPTION</h2>
<p>This class is the base from which the following actual classes are derived:</p>
<ul> <li>Event::Distributor::Signal</li> <li>Event::Distributor::Query</li>
</ul>
<p>Instances of this class shouldn't be directly created by end-user code, but it is documented here in order to list the shared methods available on all the subclasses.</p> <h2>METHODS</h2> <h3>subscribe</h3>
<pre>   $event-&gt;subscribe( $code )
</pre>
<p>Adds a new &quot;CODE&quot; reference that subscribes to the event. This code is expected to return a Future instance.</p> <h3>subscribers</h3>
<pre>   @codes = $event-&gt;subscribers
</pre>
<p>Returns a list of &quot;CODE&quot; references previously subscribed.</p> <h2>EXPECTED METHODS</h2>
<p>Subclasses are expected to implement the following methods:</p> <h3>fire</h3>
<pre>   $f = $event-&gt;fire( @args )
</pre>
<p>Invoked by Event::Distributor to actually run the signal. This is expected to invoke any or all subscribers in whatever manner it implements, passing arguments as required, and collecting results in some way to provide as the eventual answer of the Future it returns.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
