---
title: "Net::DBus::Test::MockMessage(3)"
name: "net-dbus-test-mockmessage"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-test-mockmessage/"
description: "Net::DBus::Test::MockMessage – Fake a message object when unit testing"
---

<p>Net::DBus::Test::MockMessage – Fake a message object when unit testing</p> <h2>SYNOPSIS</h2>
<p>Sending a message</p><pre><code>  my $msg = new Net::DBus::Test::MockMessage;
  my $iterator = $msg-&gt;iterator;
  $iterator-&gt;append_byte(132);
  $iterator-&gt;append_int32(14241);
  $connection-&gt;send($msg);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a &quot;mock&quot; counterpart to the Net::DBus::Binding::Message class. It is basically a pure Perl fake message object providing the same contract as the real message object. It is intended for use internally by the testing APIs.</p> <h2>METHODS</h2>
<dl> 
<dt>my $call = Net::DBus::Test::MockMessage-&gt;new_method_call( service_name =&gt; $service, object_path =&gt; $object, interface =&gt; $interface, method_name =&gt; $name);</dt> 
<dd>Create a message representing a call on the object located at the path &quot;object_path&quot; within the client owning the well-known name given by &quot;service_name&quot;. The method to be invoked has the name &quot;method_name&quot; within the interface specified by the &quot;interface&quot; parameter.</dd> 
<dt>my $msg = Net::DBus::Test::MockMessage-&gt;new_method_return( replyto =&gt; $method_call);</dt> 
<dd>Create a message representing a reply to the method call passed in the &quot;replyto&quot; parameter.</dd> 
<dt>my $signal = Net::DBus::Test::MockMessage-&gt;new_signal( object_path =&gt; $path, interface =&gt; $interface, signal_name =&gt; $name);</dt> 
<dd>Creates a new message, representing a signal [to be] emitted by the object located under the path given by the &quot;object_path&quot; parameter. The name of the signal is given by the &quot;signal_name&quot; parameter, and is scoped to the interface given by the &quot;interface&quot; parameter.</dd> 
<dt>my $msg = Net::DBus::Test::MockMessage-&gt;new_error( replyto =&gt; $method_call, name =&gt; $name, description =&gt; $description);</dt> 
<dd>Creates a new message, representing an error which occurred during the handling of the method call object passed in as the &quot;replyto&quot; parameter. The &quot;name&quot; parameter is the formal name of the error condition, while the &quot;description&quot; is a short piece of text giving more specific information on the error.</dd> 
<dt>my $type = $msg-&gt;get_type</dt> 
<dd>Retrieves the type code for this message. The returned value corresponds to one of the four &quot;Net::DBus::Test::MockMessage::MESSAGE_TYPE_*&quot; constants.</dd> 
<dt>my $name = $msg-&gt;get_error_name</dt> 
<dd>Returns the formal name of the error, as previously passed in via the &quot;name&quot; parameter in the constructor.</dd> 
<dt>my $interface = $msg-&gt;get_interface</dt> 
<dd>Retrieves the name of the interface targeted by this message, possibly an empty string if there is no applicable interface for this message.</dd> 
<dt>my $path = $msg-&gt;get_path</dt> 
<dd>Retrieves the object path associated with the message, possibly an empty string if there is no applicable object for this message.</dd> 
<dt>my $name = $msg-&gt;get_destination</dt> 
<dd>Retrieves the unique or well-known bus name for client intended to be the recipient of the message. Possibly returns an empty string if the message is being broadcast to all clients.</dd> 
<dt>my $name = $msg-&gt;get_sender</dt> 
<dd>Retireves the unique name of the client sending the message</dd> 
<dt>my $serial = $msg-&gt;get_serial</dt> 
<dd>Retrieves the unique serial number of this message. The number is guaranteed unique for as long as the connection over which the message was sent remains open. May return zero, if the message is yet to be sent.</dd> 
<dt>my $name = $msg-&gt;get_member</dt> 
<dd>For method calls, retrieves the name of the method to be invoked, while for signals, retrieves the name of the signal.</dd> 
<dt>$msg-&gt;set_sender($name)</dt> 
<dd>Set the name of the client sending the message. The name must be the unique name of the client.</dd> 
<dt>$msg-&gt;set_destination($name)</dt> 
<dd>Set the name of the intended recipient of the message. This is typically used for signals to switch them from broadcast to unicast.</dd> 
<dt>my $iterator = $msg-&gt;iterator;</dt> 
<dd>Retrieves an iterator which can be used for reading or writing fields of the message. The returned object is an instance of the &quot;Net::DBus::Binding::Iterator&quot; class.</dd> 
<dt>$boolean = $msg-&gt;<b>get_no_reply()</b></dt> 
<dd>Gets the flag indicating whether the message is expecting a reply to be sent.</dd> 
<dt>$msg-&gt;set_no_reply($boolean)</dt> 
<dd>Toggles the flag indicating whether the message is expecting a reply to be sent. All method call messages expect a reply by default. By toggling this flag the communication latency is reduced by removing the need for the client to wait</dd> 
<dt>my @values = $msg-&gt;get_args_list</dt> 
<dd>De-marshall all the values in the body of the message, using the message signature to identify data types. The values are returned as a list.</dd> 
<dt>$msg-&gt;append_args_list(@values)</dt> 
<dd>Append a set of values to the body of the message. Values will be encoded as either a string, list or dictionary as appropriate to their Perl data type. For more specific data typing needs, the Net::DBus::Binding::Iterator object should be used instead.</dd> 
<dt>my $sig = $msg-&gt;get_signature</dt> 
<dd>Retrieves a string representing the type signature of the values packed into the body of the message.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Message, Net::DBus::Test::MockConnection, Net::DBus::Test::MockIterator</p>
