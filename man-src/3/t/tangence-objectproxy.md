---
title: "Tangence::ObjectProxy(3)"
name: "tangence-objectproxy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-objectproxy/"
description: "\"Tangence::ObjectProxy\" – proxy for a \"Tangence\" object in a \"Tangence::Client\""
---

<p>&quot;Tangence::ObjectProxy&quot; – proxy for a &quot;Tangence&quot; object in a &quot;Tangence::Client&quot;</p> <h2>DESCRIPTION</h2>
<p>Instances in this class act as a proxy for an object in the Tangence::Server, allowing methods to be called, events to be subscribed to, and properties to be watched.</p>
<p>These objects are not directly constructed by calling the &quot;new&quot; class method; instead they are returned by methods on Tangence::Client, or by methods on other &quot;Tangence::ObjectProxy&quot; instances. Ultimately every object proxy that a client uses will come from either the proxy to the registry, or the root object.</p> <h2>METHODS</h2>
<p>The following methods documented in an &quot;await&quot; expression return Future instances.</p> <h3>id</h3>
<pre>   $id = $proxy-&gt;id;
</pre>
<p>Returns the object ID for the &quot;Tangence&quot; object being proxied for.</p> <h3>classname</h3>
<pre>   $classname = $proxy-&gt;classname;
</pre>
<p>Returns the name of the class of the &quot;Tangence&quot; object being proxied for.</p> <h3>class</h3>
<pre>   $class = $proxyobj-&gt;class;
</pre>
<p>Returns the Tangence::Meta::Class object representing the class of this object.</p> <h3>can_method</h3>
<pre>   $method = $proxy-&gt;can_method( $name );
</pre>
<p>Returns the Tangence::Meta::Method object representing the named method, or &quot;undef&quot; if no such method exists.</p> <h3>can_event</h3>
<pre>   $event = $proxy-&gt;can_event( $name );
</pre>
<p>Returns the Tangence::Meta::Event object representing the named event, or &quot;undef&quot; if no such event exists.</p> <h3>can_property</h3>
<pre>   $property = $proxy-&gt;can_property( $name );
</pre>
<p>Returns the Tangence::Meta::Property object representing the named property, or &quot;undef&quot; if no such property exists.</p> <h3>call_method</h3>
<pre>   $result = await $proxy-&gt;call_method( $mname, @args );
</pre>
<p>Calls the given method on the server object, passing in the given arguments. Returns a Future that will yield the method's result.</p> <h3>subscribe_event</h3>
<pre>   await $proxy-&gt;subscribe_event( $event, %callbacks );
</pre>
<p>Subscribes to the given event on the server object, installing a callback function which will be invoked whenever the event is fired.</p>
<p>Takes the following named callbacks:</p>
<dl> 
<dt>on_fire =&gt; CODE</dt> 
<dd>Callback function to invoke whenever the event is fired  <pre>   $on_fire-&gt;( @args );
    </pre> <p>The returned &quot;Future&quot; it is guaranteed to be completed before any invocation of the &quot;on_fire&quot; event handler.</p> </dd>
</dl> <h3>unsubscribe_event</h3>
<pre>   $proxy-&gt;unsubscribe_event( $event );
</pre>
<p>Removes an event subscription on the given event on the server object that was previously installed using &quot;subscribe_event&quot;.</p> <h3>get_property</h3>
<pre>   await $value = $proxy-&gt;get_property( $prop );
</pre>
<p>Requests the current value of the property from the server object.</p> <h3>get_property_element</h3>
<pre>   await $value = $proxy-&gt;get_property_element( $property, $index_or_key );
</pre>
<p>Requests the current value of an element of the property from the server object.</p> <h3>prop</h3>
<pre>   $value = $proxy-&gt;prop( $property );
</pre>
<p>Returns the locally-cached value of a smashed property. If the named property is not a smashed property, an exception is thrown.</p> <h3>set_property</h3>
<pre>   await $proxy-&gt;set_property( $prop, $value );
</pre>
<p>Sets the value of the property in the server object.</p> <h3>watch_property</h3>
<pre>   await $proxy-&gt;watch_property( $property, %callbacks );
</pre> <h3>watch_property_with_initial</h3>
<pre>   await $proxy-&gt;watch_property_with_initial( $property, %callbacks );
</pre>
<p>Watches the given property on the server object, installing callback functions which will be invoked whenever the property value changes. The latter form additionally ensures that the server will send the current value of the property as an initial update to the &quot;on_set&quot; event, atomically when it installs the update watches.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>on_updated =&gt; CODE</dt> 
<dd>Optional. Callback function to invoke whenever the property value changes.  <pre>   $on_updated-&gt;( $new_value );
    </pre> <p>If not provided, then individual handlers for individual change types must be provided.</p> </dd>
</dl>
<p>The set of callback functions that are required depends on the type of the property. These are documented in the &quot;watch_property&quot; method of Tangence::Object.</p> <h3>watch_property_with_cursor</h3>
<pre>   ( $cursor, $first_idx, $last_idx ) =
      await $proxy-&gt;watch_property_with_cursor( $property, $from, %callbacks );
</pre>
<p>A variant of &quot;watch_property&quot; that installs a watch on the given property of the server object, and additionally returns an cursor object that can be used to lazily fetch the values stored in it.</p>
<p>The $from value indicates which end of the queue the cursor should start from; &quot;CUSR_FIRST&quot; to start at index 0, or &quot;CUSR_LAST&quot; to start at the highest-numbered index. The cursor is created atomically with installing the watch.</p> <h3>unwatch_property</h3>
<pre>   $proxy-&gt;unwatch_property( $property );
</pre>
<p>Removes a property watches on the given property on the server object that was previously installed using &quot;watch_property&quot;.</p> <h2>CURSOR METHODS</h2>
<p>The following methods are availilable on the property cursor objects returned by the &quot;watch_property_with_cursor&quot; method.</p> <h3>next_forward</h3>
<pre>   ( $index, @more ) = await $cursor-&gt;next_forward( $count );
</pre> <h3>next_backward</h3>
<pre>   ( $index, @more ) = await $cursor-&gt;next_backward( $count );
</pre>
<p>Requests the next items from the cursor. &quot;next_forward&quot; moves forwards towards higher-numbered indices, and &quot;next_backward&quot; moves backwards towards lower-numbered indices. If $count is unspecified, a default of 1 will apply.</p>
<p>The returned future wil yield the index of the first element returned, and the new elements. Note that there may be fewer elements returned than were requested, if the end of the queue was reached. Specifically, there will be no new elements if the cursor is already at the end.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
