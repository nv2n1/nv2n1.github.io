---
title: "Glib::Object(3)"
name: "glib-object"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-object/"
description: "Glib::Object – Bindings for GObject"
---

<p>Glib::Object – Bindings for GObject</p> <h2>DESCRIPTION</h2>
<p>GObject is the base object class provided by the gobject library. It provides object properties with a notification system, and emittable signals.</p>
<p>Glib::Object is the corresponding Perl object class. Glib::Objects are represented by blessed hash references, with a magical connection to the underlying C object.</p> <h3>get and set</h3>
<p>Some subclasses of &quot;Glib::Object&quot; override &quot;get&quot; and &quot;set&quot; with methods more useful to the subclass, for example &quot;Gtk2::TreeModel&quot; getting and setting row contents.</p>
<p>This is usually done when the subclass has no object properties. Any object properties it or a further subclass does have can always be accessed with &quot;get_property&quot; and &quot;set_property&quot; (together with &quot;find_property&quot; and &quot;list_properties&quot; to enquire about them).</p>
<p>Generic code for any object subclass can use the names &quot;get_property&quot; and &quot;set_property&quot; to be sure of getting the object properties as such.</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
</pre> <h2>METHODS</h2> <h3>object = $class-&gt;<b>new</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list) key/value pairs, property values to set on creation</dd>
</dl>
<p>Instantiate a Glib::Object of type <i>$class</i><i></i>. Any key/value pairs in <i>...</i> are used to set properties on the new object; see &quot;set&quot;. This is designed to be inherited by Perl-derived subclasses (see Glib::Object::Subclass), but you can actually use it to create any GObject-derived type.</p> <h3>scalar = Glib::Object-&gt;<b>new_from_pointer</b> ($pointer, $noinc=FALSE)</h3>
<ul> <li>$pointer (unsigned) a C pointer value as an integer.</li> <li>$noinc (boolean) if true, do not increase the GObject's reference count when creating the Perl wrapper. this typically means that when the Perl wrapper will own the object. in general you don't want to do that, so the default is false.</li>
</ul>
<p>Create a Perl Glib::Object reference for the C object pointed to by <i>$pointer</i><i></i>. You should need this <i>very</i> rarely; it's intended to support foreign objects.</p>
<p>NOTE: the cast from arbitrary integer to GObject may result in a core dump without warning, because the type-checking macro <b>G_OBJECT()</b> attempts to dereference the pointer to find a GTypeClass structure, and there is no portable way to validate the pointer.</p> <h3>unsigned = $object-&gt;<b>get_data</b> ($key)</h3>
<dl> 
<dt>•</dt> 
<dd>$key (string)</dd>
</dl>
<p>Fetch the integer stored under the object data key <i>$key</i><i></i>. These values do not have types; type conversions must be done manually. See &quot;set_data&quot;.</p> <h3>$object-&gt;<b>set_data</b> ($key, $data)</h3>
<ul> <li>$key (string)</li> <li>$data (scalar)</li>
</ul>
<p>GObject provides an arbitrary data mechanism that assigns unsigned integers to key names. Functionality overlaps with the hash used as the Perl object instance, so we strongly recommend you use hash keys for your data storage. The GObject data values cannot store type information, so they are not safe to use for anything but integer values, and you really should use this method only if you know what you are doing.</p> <h3>pspec or undef = $object_or_class_name-&gt;<b>find_property</b> ($name)</h3>
<dl> 
<dt>•</dt> 
<dd>$name (string)</dd>
</dl>
<p>Find the definition of object property <i>$name</i><i></i> for <i></i><i>$object_or_class_name</i><i></i>. Return &quot;undef&quot; if no such property. For the returned data see Glib::Object::list_properties.</p> <h3>$object-&gt;<b>freeze_notify</b></h3>
<p>Stops emission of &quot;notify&quot; signals on <i>$object</i><i></i>. The signals are queued until &quot;thaw_notify&quot; is called on <i></i><i>$object</i><i></i>.</p> <h3>$object-&gt;<b>get</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list) list of property names</dd>
</dl>
<p>Alias for &quot;get_property&quot; (see &quot;get and set&quot; above).</p> <h3>$object-&gt;<b>set</b> (key =&gt; $value, ...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list) key/value pairs</dd>
</dl>
<p>Alias for &quot;set_property&quot; (see &quot;get and set&quot; above).</p> <h3>list = $object_or_class_name-&gt;<b>list_properties</b></h3>
<p>List all the object properties for <i>$object_or_class_name</i><i></i>; returns them as a list of hashes, containing these keys:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the property</dd> 
<dt>type</dt> 
<dd>The type of the property</dd> 
<dt>owner_type</dt> 
<dd>The type that owns the property</dd> 
<dt>descr</dt> 
<dd>The description of the property</dd> 
<dt>flags</dt> 
<dd>The Glib::ParamFlags of the property</dd>
</dl> <h3>$object-&gt;<b>notify</b> ($property_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$property_name (string)</dd>
</dl>
<p>Emits a &quot;notify&quot; signal for the property <i>$property</i><i></i> on <i></i><i>$object</i><i></i>.</p> <h3>gpointer = $object-&gt;<b>get_pointer</b></h3>
<p>Complement of &quot;new_from_pointer&quot;.</p> <h3>$object-&gt;<b>get_property</b> (...)</h3>
<p>Fetch and return the values for the object properties named in <i>...</i>.</p> <h3>$object-&gt;<b>set_property</b> (key =&gt; $value, ...)</h3>
<p>Set object properties.</p> <h3>unsigned = $object_or_class_name-&gt;<b>signal_add_emission_hook</b> ($detailed_signal, $hook_func, $hook_data=undef)</h3>
<ul> <li>$detailed_signal (string) of the form &quot;signal-name::detail&quot;</li> <li>$hook_func (subroutine)</li> <li>$hook_data (scalar)</li>
</ul>
<p>Add an emission hook for a signal. The hook will be called for any emission of that signal, independent of the instance. This is possible only for signals which don't have the &quot;G_SIGNAL_NO_HOOKS&quot; flag set.</p>
<p>The <i>$hook_func</i><i></i> should be reference to a subroutine that looks something like this:</p>

<pre>  sub emission_hook {
      my ($invocation_hint, $parameters, $hook_data) = @_;
      # $parameters is a reference to the @_ to be passed to
      # signal handlers, including the instance as $parameters-&gt;[0].
      return $stay_connected;  # boolean
  }
</pre>
<p>This function returns an id that can be used with &quot;remove_emission_hook&quot;.</p>
<p>Since 1.100.</p> <h3>list = $instance-&gt;<b>signal_chain_from_overridden</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl>
<p>Chain up to an overridden class closure; it is only valid to call this from a class closure override.</p>
<p>Translation: because of various details in how GObjects are implemented, the way to override a virtual method on a GObject is to provide a new &quot;class closure&quot;, or default handler for a signal. This happens when a class is registered with the type system (see Glib::Type::register and Glib::Object::Subclass). When called from inside such an override, this method runs the overridden class closure. This is equivalent to calling $self-&gt;SUPER::$method (@_) in normal Perl objects.</p> <h3>unsigned = $instance-&gt;<b>signal_connect</b> ($detailed_signal, $callback, $data=undef)</h3>
<ul> <li>$detailed_signal (string)</li> <li>$callback (subroutine)</li> <li>$data (scalar) arbitrary data to be passed to each invocation of <i>callback</i></li>
</ul>
<p>Register <i>callback</i> to be called on each emission of <i>$detailed_signal</i><i></i>. Returns an identifier that may be used to remove this handler with &quot;$object-&gt;signal_handler_disconnect&quot;.</p> <h3>unsigned = $instance-&gt;<b>signal_connect_after</b> ($detailed_signal, $callback, $data=undef)</h3>
<ul> <li>$detailed_signal (string)</li> <li>$callback (scalar)</li> <li>$data (scalar)</li>
</ul>
<p>Like &quot;signal_connect&quot;, except that <i>$callback</i><i></i> will be run after the default handler.</p> <h3>unsigned = $instance-&gt;<b>signal_connect_swapped</b> ($detailed_signal, $callback, $data=undef)</h3>
<ul> <li>$detailed_signal (string)</li> <li>$callback (scalar)</li> <li>$data (scalar)</li>
</ul>
<p>Like &quot;signal_connect&quot;, except that <i>$data</i><i></i> and <i></i><i>$object</i><i></i> will be swapped on invocation of <i></i><i>$callback</i><i></i>.</p> <h3>retval = $object-&gt;<b>signal_emit</b> ($name, ...)</h3>
<ul> <li>$name (string) the name of the signal</li> <li>... (list) any arguments to pass to handlers.</li>
</ul>
<p>Emit the signal <i>name</i> on <i>$object</i><i></i>. The number and types of additional arguments in <i>...</i> are determined by the signal; similarly, the presence and type of return value depends on the signal being emitted.</p> <h3>$ihint = $instance-&gt;<b>signal_get_invocation_hint</b></h3>
<p>Get a reference to a hash describing the innermost signal currently active on $instance. Returns undef if no signal emission is active. This invocation hint is the same object passed to signal emission hooks, and contains these keys:</p>
<dl> 
<dt>signal_name</dt> 
<dd>The name of the signal being emitted.</dd> 
<dt>detail</dt> 
<dd>The detail passed on for this emission. For example, a &quot;notify&quot; signal will have the property name as the detail.</dd> 
<dt>run_type</dt> 
<dd>The current stage of signal emission, one of &quot;run-first&quot;, &quot;run-last&quot;, or &quot;run-cleanup&quot;.</dd>
</dl> <h3>$object-&gt;<b>signal_handler_block</b> ($handler_id)</h3>
<dl> 
<dt>•</dt> 
<dd>$handler_id (unsigned)</dd>
</dl> <h3>$object-&gt;<b>signal_handler_disconnect</b> ($handler_id)</h3>
<dl> 
<dt>•</dt> 
<dd>$handler_id (unsigned)</dd>
</dl> <h3>boolean = $object-&gt;<b>signal_handler_is_connected</b> ($handler_id)</h3>
<dl> 
<dt>•</dt> 
<dd>$handler_id (unsigned)</dd>
</dl> <h3>$object-&gt;<b>signal_handler_unblock</b> ($handler_id)</h3>
<dl> 
<dt>•</dt> 
<dd>$handler_id (unsigned)</dd>
</dl> <h3>integer = $instance-&gt;<b>signal_handlers_block_by_func</b> ($func, $data=undef)</h3>
<ul> <li>$func (subroutine) function to block</li> <li>$data (scalar) data to match, ignored if undef</li>
</ul> <h3>integer = $instance-&gt;<b>signal_handlers_disconnect_by_func</b> ($func, $data=undef)</h3>
<ul> <li>$func (subroutine) function to block</li> <li>$data (scalar) data to match, ignored if undef</li>
</ul> <h3>integer = $instance-&gt;<b>signal_handlers_unblock_by_func</b> ($func, $data=undef)</h3>
<ul> <li>$func (subroutine) function to block</li> <li>$data (scalar) data to match, ignored if undef</li>
</ul> <h3>scalar = $object_or_class_name-&gt;<b>signal_query</b> ($name)</h3>
<dl> 
<dt>•</dt> 
<dd>$name (string)</dd>
</dl>
<p>Look up information about the signal <i>$name</i><i></i> on the instance type <i></i><i>$object_or_class_name</i><i></i>, which may be either a Glib::Object or a package name.</p>
<p>See also &quot;Glib::Type::list_signals&quot;, which returns the same kind of hash refs as this does.</p>
<p>Since 1.080.</p> <h3>$object_or_class_name-&gt;<b>signal_remove_emission_hook</b> ($signal_name, $hook_id)</h3>
<ul> <li>$signal_name (string)</li> <li>$hook_id (unsigned)</li>
</ul>
<p>Remove a hook that was installed by &quot;add_emission_hook&quot;.</p>
<p>Since 1.100.</p> <h3>$instance-&gt;<b>signal_stop_emission_by_name</b> ($detailed_signal)</h3>
<dl> 
<dt>•</dt> 
<dd>$detailed_signal (string)</dd>
</dl> <h3>$object-&gt;<b>thaw_notify</b></h3>
<p>Reverts the effect of a previous call to &quot;freeze_notify&quot;. This causes all queued &quot;notify&quot; signals on <i>$object</i><i></i> to be emitted.</p> <h3>boolean = Glib::Object-&gt;<b>set_threadsafe</b> ($threadsafe)</h3>
<dl> 
<dt>•</dt> 
<dd>$threadsafe (boolean)</dd>
</dl>
<p>Enables/disables threadsafe gobject tracking. Returns whether or not tracking will be successful and thus whether using perl ithreads will be possible.</p> <h3>$object-&gt;<b>tie_properties</b> ($all=FALSE)</h3>
<dl> 
<dt>•</dt> 
<dd>$all (boolean) if FALSE (or omitted) tie only properties for this object's class, if TRUE tie the properties of this and all parent classes.</dd>
</dl>
<p>A special method available to Glib::Object derivatives, it uses perl's tie facilities to associate hash keys with the properties of the object. For example:</p>

<pre>  $button-&gt;tie_properties;
  # equivilent to $button-&gt;set (label =&gt; 'Hello World');
  $button-&gt;{label} = 'Hello World';
  print &quot;the label is: &quot;.$button-&gt;{label}.&quot;\n&quot;;
</pre>
<p>Attempts to write to read-only properties will croak, reading a write-only property will return '[write-only]'.</p>
<p>Care must be taken when using tie_properties with objects of types created with Glib::Object::Subclass as there may be clashes with existing hash keys that could cause infinite loops. The solution is to use custom property get/set functions to alter the storage locations of the properties.</p> <h2>SIGNALS</h2>
<dl> 
<dt><b>notify</b> (Glib::Object, Glib::ParamSpec)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
