---
title: "Net::DBus::Binding::Introspector(3)"
name: "net-dbus-binding-introspector"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-introspector/"
description: "Net::DBus::Binding::Introspector – Handler for object introspection data"
---

<p>Net::DBus::Binding::Introspector – Handler for object introspection data</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create an object populating with info from an
  # XML doc containing introspection data.
  my $ins = Net::DBus::Binding::Introspector-&gt;new(xml =&gt; $data);
  # Create an object, defining introspection data
  # programmatically
  my $ins = Net::DBus::Binding::Introspector-&gt;new(object_path =&gt; $object-&gt;get_object_path);
  $ins-&gt;add_method("DoSomething", ["string"], [], "org.example.MyObject");
  $ins-&gt;add_method("TestSomething", ["int32"], [], "org.example.MyObject");</code></pre><h2>DESCRIPTION</h2>
<p>This class is responsible for managing introspection data, and answering questions about it. This is not intended for use by application developers, whom should instead consult the higher level API in Net::DBus::Exporter.</p> <h2>METHODS</h2>
<dl> 
<dt>my $ins = Net::DBus::Binding::Introspector-&gt;new(object_path =&gt; $object_path, xml =&gt; $xml);</dt> 
<dd>Creates a new introspection data manager for the object registered at the path specified for the &quot;object_path&quot; parameter. The optional &quot;xml&quot; parameter can be used to pre-load the manager with introspection metadata from an XML document.</dd> 
<dt>$ins-&gt;add_interface($name)</dt> 
<dd>Register the object as providing an interface with the name $name</dd> 
<dt>my $bool = $ins-&gt;has_interface($name)</dt> 
<dd>Return a true value if the object is registered as providing an interface with the name $name; returns false otherwise.</dd> 
<dt>my @interfaces = $ins-&gt;has_method($name, [$interface])</dt> 
<dd>Return a list of all interfaces provided by the object, which contain a method called $name. This may be an empty list. The optional $interface parameter can restrict the check to just that one interface.</dd> 
<dt>my $boolean = $ins-&gt;is_method_allowed($name[, $interface])</dt> 
<dd>Checks according to whether the remote caller is allowed to invoke the method $name on the object associated with this introspector. If this object has 'strict exports' enabled, then only explicitly exported methods will be allowed. The optional $interface parameter can restrict the check to just that one interface. Returns a non-zero value if the method should be allowed.</dd> 
<dt>my @interfaces = $ins-&gt;has_signal($name)</dt> 
<dd>Return a list of all interfaces provided by the object, which contain a signal called $name. This may be an empty list.</dd> 
<dt>my @interfaces = $ins-&gt;has_property($name)</dt> 
<dd>Return a list of all interfaces provided by the object, which contain a property called $name. This may be an empty list. The optional $interface parameter can restrict the check to just that one interface.</dd> 
<dt>$ins-&gt;add_method($name, $params, $returns, $interface, $attributes, $paramnames, $returnnames);</dt> 
<dd>Register the object as providing a method called $name accepting parameters whose types are declared by $params and returning values whose type are declared by $returns. The method will be scoped to the interface named by $interface. The $attributes parameter is a hash reference for annotating the method. The $paramnames and $returnames parameters are a list of argument and return value names.</dd> 
<dt>$ins-&gt;add_signal($name, $params, $interface, $attributes);</dt> 
<dd>Register the object as providing a signal called $name with parameters whose types are declared by $params. The signal will be scoped to the interface named by $interface. The $attributes parameter is a hash reference for annotating the signal.</dd> 
<dt>$ins-&gt;add_property($name, $type, $access, $interface, $attributes);</dt> 
<dd>Register the object as providing a property called $name with a type of $type. The $access parameter can be one of &quot;read&quot;, &quot;write&quot;, or &quot;readwrite&quot;. The property will be scoped to the interface named by $interface. The $attributes parameter is a hash reference for annotating the signal.</dd> 
<dt>my $boolean = $ins-&gt;is_method_deprecated($name, $interface)</dt> 
<dd>Returns a true value if the method called $name in the interface $interface is marked as deprecated</dd> 
<dt>my $boolean = $ins-&gt;is_signal_deprecated($name, $interface)</dt> 
<dd>Returns a true value if the signal called $name in the interface $interface is marked as deprecated</dd> 
<dt>my $boolean = $ins-&gt;is_property_deprecated($name, $interface)</dt> 
<dd>Returns a true value if the property called $name in the interface $interface is marked as deprecated</dd> 
<dt>my $boolean = $ins-&gt;does_method_reply($name, $interface)</dt> 
<dd>Returns a true value if the method called $name in the interface $interface will generate a reply. Returns a false value otherwise.</dd> 
<dt>my $boolean = $ins-&gt;method_has_strict_exceptions($name, $interface)</dt> 
<dd>Returns true if the method called $name in the interface $interface has the strict_exceptions attribute; that is any exceptions which aren't Net::DBus::Error objects should not be caught and allowed to travel up the stack.</dd> 
<dt>my @names = $ins-&gt;list_interfaces</dt> 
<dd>Returns a list of all interfaces registered as being provided by the object.</dd> 
<dt>my @names = $ins-&gt;list_methods($interface)</dt> 
<dd>Returns a list of all methods registered as being provided by the object, within the interface $interface.</dd> 
<dt>my @names = $ins-&gt;list_signals($interface)</dt> 
<dd>Returns a list of all signals registered as being provided by the object, within the interface $interface.</dd> 
<dt>my @names = $ins-&gt;list_properties($interface)</dt> 
<dd>Returns a list of all properties registered as being provided by the object, within the interface $interface.</dd> 
<dt>my @paths = $self-&gt;list_children;</dt> 
<dd>Returns a list of object paths representing all the children of this node.</dd> 
<dt>my $path = $ins-&gt;get_object_path</dt> 
<dd>Returns the path of the object associated with this introspection data</dd> 
<dt>my @types = $ins-&gt;get_method_params($interface, $name)</dt> 
<dd>Returns a list of declared data types for parameters of the method called $name within the interface $interface.</dd> 
<dt>my @types = $ins-&gt;get_method_param_names($interface, $name)</dt> 
<dd>Returns a list of declared names for parameters of the method called $name within the interface $interface.</dd> 
<dt>my @types = $ins-&gt;get_method_returns($interface, $name)</dt> 
<dd>Returns a list of declared data types for return values of the method called $name within the interface $interface.</dd> 
<dt>my @types = $ins-&gt;get_method_return_names($interface, $name)</dt> 
<dd>Returns a list of declared names for return values of the method called $name within the interface $interface.</dd> 
<dt>my @types = $ins-&gt;get_signal_params($interface, $name)</dt> 
<dd>Returns a list of declared data types for values associated with the signal called $name within the interface $interface.</dd> 
<dt>my @types = $ins-&gt;get_signal_param_names($interface, $name)</dt> 
<dd>Returns a list of declared names for values associated with the signal called $name within the interface $interface.</dd> 
<dt>my $type = $ins-&gt;get_property_type($interface, $name)</dt> 
<dd>Returns the declared data type for property called $name within the interface $interface.</dd> 
<dt>my $bool = $ins-&gt;is_property_readable($interface, $name);</dt> 
<dd>Returns a true value if the property called $name within the interface $interface can have its value read.</dd> 
<dt>my $bool = $ins-&gt;is_property_writable($interface, $name);</dt> 
<dd>Returns a true value if the property called $name within the interface $interface can have its value written to.</dd> 
<dt>my $xml = $ins-&gt;format([$obj])</dt> 
<dd>Return a string containing an XML document representing the state of the introspection data. The optional $obj parameter can be an instance of Net::DBus::Object to include object specific information in the XML (eg child nodes).</dd> 
<dt>my $xml_fragment = $ins-&gt;to_xml</dt> 
<dd>Returns a string containing an XML fragment representing the state of the introspection data. This is basically the same as the &quot;format&quot; method, but without the leading doctype declaration.</dd> 
<dt>$type = $ins-&gt;to_xml_type($type)</dt> 
<dd>Takes a text-based representation of a data type and returns the compact representation used in XML introspection data.</dd> 
<dt>$ins-&gt;encode($message, $type, $name, $direction, @args)</dt> 
<dd>Append a set of values &lt;@args&gt; to a message object $message. The $type parameter is either &quot;signal&quot; or &quot;method&quot; and $direction is either &quot;params&quot; or &quot;returns&quot;. The introspection data will be queried to obtain the declared data types &amp; the argument marshalling accordingly.</dd> 
<dt>my @args = $ins-&gt;decode($message, $type, $name, $direction)</dt> 
<dd>Unmarshalls the contents of a message object $message. The $type parameter is either &quot;signal&quot; or &quot;method&quot; and $direction is either &quot;params&quot; or &quot;returns&quot;. The introspection data will be queried to obtain the declared data types &amp; the arguments unmarshalled accordingly.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Exporter, Net::DBus::Binding::Message</p>
