---
title: "Tangence::Object(3)"
name: "tangence-object"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-object/"
description: "\"Tangence::Object\" – base class for accessible objects in a \"Tangence\" server"
---

<p>&quot;Tangence::Object&quot; – base class for accessible objects in a &quot;Tangence&quot; server</p> <h2>DESCRIPTION</h2>
<p>This class acts as a base class for the accessible objects in a Tangence server. All the objects actually created and made accessible to clients will be subclasses of this one, including internally-created objects such as Tangence::Registry.</p>
<p>These objects are not directly constructed by calling the &quot;new&quot; class method; instead the &quot;Tangence::Registry&quot; should be used to construct one.</p> <h2>METHODS</h2> <h3>destroy</h3>
<pre>   $obj-&gt;destroy;
</pre>
<p>Requests that the object destroy itself, informing all clients that are aware of it. Once they all report that they have dropped the object, the object is deconstructed for real.</p>
<p>Not to be confused with Perl's own &quot;DESTROY&quot; method.</p> <h3>id</h3>
<pre>   $id = $obj-&gt;id;
</pre>
<p>Returns the object's &quot;Tangence&quot; ID number</p> <h3>describe</h3>
<pre>   $description = $obj-&gt;describe;
</pre>
<p>Returns a textual description of the object, for internal debugging purposes. Subclasses are encouraged to override this method to return something more descriptive within their domain of interest</p> <h3>registry</h3>
<pre>   $registry = $obj-&gt;registry;
</pre>
<p>Returns the Tangence::Registry that constructed this object.</p> <h3>class</h3>
<pre>   $class = $obj-&gt;class;
</pre>
<p>Returns the Tangence::Meta::Class object representing the class of this object.</p> <h3>can_method</h3>
<pre>   $method = $obj-&gt;can_method( $name );
</pre>
<p>Returns the Tangence::Meta::Method object representing the named method, or &quot;undef&quot; if no such method exists.</p> <h3>can_event</h3>
<pre>   $event = $obj-&gt;can_event( $name );
</pre>
<p>Returns the Tangence::Meta::Event object representing the named event, or &quot;undef&quot; if no such event exists.</p> <h3>can_property</h3>
<pre>   $property = $obj-&gt;can_property( $name );
</pre>
<p>Returns the Tangence::Meta::Property object representing the named property, or &quot;undef&quot; if no such property exists.</p> <h3>fire_event</h3>
<pre>   $obj-&gt;fire_event( $event, @args );
</pre>
<p>Fires the named event on the object. Each event subscription function will be invoked with the given arguments.</p> <h3>subscribe_event</h3>
<pre>   $id = $obj-&gt;subscribe_event( $event, $callback );
</pre>
<p>Subscribes an event-handling callback CODE ref to the named event. When the event is fired by &quot;fire_event&quot; this callback will be invoked, being passed the object reference and the event's arguments.</p>

<pre>   $callback-&gt;( $obj, @args );
</pre>
<p>Returns an opaque ID value that can be used to remove this subscription by calling &quot;unsubscribe_event&quot;.</p> <h3>unsubscribe_event</h3>
<pre>   $obj-&gt;unsubscribe_event( $event, $id );
</pre>
<p>Removes an event-handling callback previously registered with &quot;subscribe_event&quot;.</p> <h3>watch_property</h3>
<pre>   $id = $obj-&gt;watch_property( $prop, %callbacks );
</pre>
<p>Watches a named property for changes, registering a set of callback functions to be invoked when the property changes in certain ways. The set of callbacks required depends on the dimension of the property being watched.</p>
<p>For all property types:</p>

<pre>   $on_set-&gt;( $obj, $value );
</pre>
<p>For hash properties:</p>

<pre>   $on_add-&gt;( $obj, $key, $value );
   $on_del-&gt;( $obj, $key );
</pre>
<p>For queue properties:</p>

<pre>   $on_push-&gt;( $obj, @values );
   $on_shift-&gt;( $obj, $count );
</pre>
<p>For array properties:</p>

<pre>   $on_push-&gt;( $obj, @values );
   $on_shift-&gt;( $obj, $count );
   $on_splice-&gt;( $obj, $index, $count, @values );
   $on_move-&gt;( $obj, $index, $delta );
</pre>
<p>For objset properties:</p>

<pre>   $on_add-&gt;( $obj, $added_object );
   $on_del-&gt;( $obj, $deleted_object_id );
</pre>
<p>Alternatively, a single callback may be installed that is invoked after any change of the property, being passed the new value entirely:</p>

<pre>   $on_updated-&gt;( $obj, $value );
</pre>
<p>Returns an opaque ID value that can be used to remove this watch by calling &quot;unwatch_property&quot;.</p> <h3>unwatch_property</h3>
<pre>   $obj-&gt;unwatch_property( $prop, $id );
</pre>
<p>Removes the set of callback functions previously registered with &quot;watch_property&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
