---
title: "Event::Distributor(3)"
name: "event-distributor"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-distributor/"
description: "\"Event::Distributor\" – a simple in-process pub/sub mechanism"
---

<p>&quot;Event::Distributor&quot; – a simple in-process pub/sub mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>   use Event::Distributor;
   my $dist = Event::Distributor-&gt;new;
   $dist-&gt;declare_signal( "announce" );
   $dist-&gt;subscribe_sync( announce =&gt; sub {
      my ( $dist, $message ) = @_;
      say $message;
   });
   $dist-&gt;subscribe_async( announce =&gt; sub {
      my ( $dist, $message ) = @_;
      return $async_http-&gt;POST( "http://server/message", $message );
   });
   $dist-&gt;fire_sync( announce =&gt; "Hello, world!" );</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this class provide a simple publish/subscribe mechanism within a single process, for either synchronous or Future-based asynchronous use.</p>
<p>A given instance has a set of named events. Subscribers are &quot;CODE&quot; references attached to a named event. Publishers can declare the existence of a named event, and then later invoke it by passing in arguments, which are distributed to all of the subscribers of that named event.</p>
<p>It is specifically <i>not</i> an error to request to subscribe an event that has not yet been declared, in order to allow multiple modules of code to be loaded and subscribe events the others publish, without introducing loading order dependencies. An event only needs to be declared by the time it is fired.</p>
<p>Natively all of the events provided by the distributor are fully-asynchronous in nature. Each subscriber is expected to return a Future instance which will indicate its completion; the results of these are merged into a single future returned by the fire method itself. However, to support synchronous or semi-synchronous programs using it, both the observe and invoke methods also have a synchronous variant. Note however, that this module does not provide any kind of asynchronous detachment of synchronous functions; using the &quot;subscribe_sync&quot; method to subscribe a long-running blocking function will cause the &quot;fire_*&quot; methods to block until that method returns. To achieve a truely-asynchronous experience the attached code will need to use some kind of asynchronous event system.</p>
<p>This module is very-much a work-in-progress, and many ideas may still be added or changed about it. It is the start of a concrete implementaion of some of the ideas in my &quot;Event-Reflexive Programming&quot; series of blog posts. See the &quot;TODO&quot; and &quot;SEE ALSO&quot; sections for more detail.</p> <h2>EVENTS</h2>
<p>Each of the events known by a distributor has a name. Conceptually each also has a type. Currently there are three types of event, a &quot;signal&quot;, an &quot;action&quot;, and a &quot;query&quot;.</p>
<ul> <li>A signal event simply informs subscribers that some event or condition has occurred. Additional arguments can be passed from the invoker to the subscribers, but subscriptions are not expected to return a meaningful value, nor does firing this event return a value. All subscriber functions are invoked sequentually and synchronously by a &quot;fire_*&quot; method (though, of course, asynchronous subscribers synchronously return a future instance, which allows them to continue working asynchronously).</li> <li>An action event requires a single subscriber, and represents a request from the invoker to the subscriber to perform some activity. This behaves much like a regular (Future-returning) method call, except that the indirection mechanism of the distributor allows a more flexible method of connection between the two sides.</li> <li>A query event invokes subscriber code expecting a successful return, returning the first result that is successful. If a synchronous subscriber returns a result, or if an asynchronous one returns a successful immediate Future, then no further subscribers are invoked, and that result is taken immediately. Any other pending Futures are then cancelled.</li>
</ul> <h2>METHODS</h2> <h3>declare_signal</h3>
<pre>   $distributor-&gt;declare_signal( $name )
</pre>
<p>Declares a new &quot;signal&quot; event of the given name.</p> <h3>declare_action</h3>
<pre>   $distributor-&gt;declare_action( $name )
</pre>
<p><i>Since version 0.04.</i></p>
<p>Declares a new &quot;action&quot; event of the given name.</p> <h3>declare_query</h3>
<pre>   $distributor-&gt;declare_query( $name )
</pre>
<p><i>Since version 0.02.</i></p>
<p>Declares a new &quot;query&quot; event of the given name.</p> <h3>subscribe_async</h3>
<pre>   $distributor-&gt;subscribe_async( $name, $code )
</pre>
<p>Adds a new &quot;CODE&quot; reference to the list of subscribers for the named event. This subscriber is expected to return a Future that will eventually yield its result.</p>
<p>When invoked the code will be passed the distributor object itself and the list of arguments, and is expected to return a Future.</p>

<pre> $f = $code-&gt;( $distributor, @args )
</pre> <h3>subscribe_sync</h3>
<pre>   $distributor-&gt;subscribe_sync( $name, $code )
</pre>
<p>Adds a new &quot;CODE&quot; reference to the list of subscribers for the named event. This subscriber is expected to perform its work synchronously and return its result immediately.</p>
<p>In non-blocking or asynchronous applications, this method should only be used for simple subscribers which can immediately return having completed their work. If the work is likely to take some time by blocking on external factors, consider instead using the &quot;subscribe_async&quot; method.</p>
<p>When invoked the code will be passed the distributor object itself and the list of arguments.</p>

<pre>   $code-&gt;( $distributor, @args )
</pre> <h3>fire_async</h3>
<pre>   $f = $distributor-&gt;fire_async( $name, @args )
</pre>
<p>Invokes the named event, passing the arguments to the subscriber functions. This function returns as soon as all the subscriber functions have been invoked, returning a Future that will eventually complete when all the futures returned by the subscriber functions have completed.</p> <h3>fire_sync</h3>
<pre>   $distributor-&gt;fire_sync( $name, @args )
</pre>
<p>Invokes the named event, passing the arguments to the subscriber functions. This function synchronously waits until all the subscriber futures have completed, and will return once they have all done so.</p>
<p>Note that since this method calls the &quot;get&quot; method on the Future instance returned by &quot;fire_async&quot;, it is required that this either be an immediate, or be some subclass that can actually perform the await operation. This should be the case if it is provided by an event framework or similar, or custom application logic.</p> <h2>TODO</h2>
<p>Some of these ideas appear in the &quot;Event-Reflexive Progamming&quot; series of blog posts, and may be suitable for implementation here. All of these ideas are simply for consideration; there is no explicit promise that any of these will actually be implemented.</p>
<ul> <li>Unsubscription from events.</li> <li>Define (or document the lack of) ordering between subscriptions of a given event.</li> <li>Refine the failure-handling semantics of signals.</li> <li>Ability to invoke signals after the current one is finished, by deferring the &quot;fire&quot; method. Should this be a new &quot;fire_*&quot; method, or a property of the signal itself?</li> <li>More control over the semantics of value-returning events - scatter/map/gather pattern.</li> <li>Sub-heirarchies of events.</li> <li>Subclasses for specific event frameworks (IO::Async).</li> <li>Subclasses (or other behaviours) for out-of-process event serialisation and subscribers.</li> <li>Event parameter filtering mechanics - allows parametric heirarchies, instrumentation logging, efficient out-of-process subscribers.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>Event-Reflexive Programming &lt;http://leonerds-code.blogspot.co.uk/search/label/event-reflexive&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
