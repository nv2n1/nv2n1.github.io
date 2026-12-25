---
title: "Net::DBus::Binding::Message(3)"
name: "net-dbus-binding-message"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-message/"
description: "Net::DBus::Binding::Message – Base class for messages"
---

<p>Net::DBus::Binding::Message – Base class for messages</p> <h2>SYNOPSIS</h2>
<p>Sending a message</p><pre><code>  my $msg = new Net::DBus::Binding::Message::Signal;
  my $iterator = $msg-&gt;iterator;
  $iterator-&gt;append_byte(132);
  $iterator-&gt;append_int32(14241);
  $connection-&gt;send($msg);</code></pre><h2>DESCRIPTION</h2>
<p>Provides a base class for the different kinds of message that can be sent/received. Instances of this class are never instantiated directly, rather one of the four sub-types Net::DBus::Binding::Message::Signal, Net::DBus::Binding::Message::MethodCall, Net::DBus::Binding::Message::MethodReturn, Net::DBus::Binding::Message::Error should be used.</p> <h2>CONSTANTS</h2>
<p>The following constants are defined in this module. They are not exported into the caller's namespace &amp; thus must be referenced with their fully qualified package names</p>
<dl> 
<dt>TYPE_ARRAY</dt> 
<dd>Constant representing the signature value associated with the array data type.</dd> 
<dt>TYPE_BOOLEAN</dt> 
<dd>Constant representing the signature value associated with the boolean data type.</dd> 
<dt>TYPE_BYTE</dt> 
<dd>Constant representing the signature value associated with the byte data type.</dd> 
<dt>TYPE_DICT_ENTRY</dt> 
<dd>Constant representing the signature value associated with the dictionary entry data type.</dd> 
<dt>TYPE_DOUBLE</dt> 
<dd>Constant representing the signature value associated with the IEEE double precision floating point data type.</dd> 
<dt>TYPE_INT16</dt> 
<dd>Constant representing the signature value associated with the signed 16 bit integer data type.</dd> 
<dt>TYPE_INT32</dt> 
<dd>Constant representing the signature value associated with the signed 32 bit integer data type.</dd> 
<dt>TYPE_INT64</dt> 
<dd>Constant representing the signature value associated with the signed 64 bit integer data type.</dd> 
<dt>TYPE_OBJECT_PATH</dt> 
<dd>Constant representing the signature value associated with the object path data type.</dd> 
<dt>TYPE_STRING</dt> 
<dd>Constant representing the signature value associated with the UTF-8 string data type.</dd> 
<dt>TYPE_SIGNATURE</dt> 
<dd>Constant representing the signature value associated with the signature data type.</dd> 
<dt>TYPE_STRUCT</dt> 
<dd>Constant representing the signature value associated with the struct data type.</dd> 
<dt>TYPE_UINT16</dt> 
<dd>Constant representing the signature value associated with the unsigned 16 bit integer data type.</dd> 
<dt>TYPE_UINT32</dt> 
<dd>Constant representing the signature value associated with the unsigned 32 bit integer data type.</dd> 
<dt>TYPE_UINT64</dt> 
<dd>Constant representing the signature value associated with the unsigned 64 bit integer data type.</dd> 
<dt>TYPE_VARIANT</dt> 
<dd>Constant representing the signature value associated with the variant data type.</dd> 
<dt>TYPE_UNIX_FD</dt> 
<dd>Constant representing the signature value associated with the unix file descriptor data type.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>my $msg = Net::DBus::Binding::Message-&gt;new(message =&gt; $rawmessage);</dt> 
<dd>Creates a new message object, initializing it with the underlying C message object given by the &quot;message&quot; object. This constructor is intended for internal use only, instead refer to one of the four sub-types for this class for specific message types</dd> 
<dt>my $type = $msg-&gt;get_type</dt> 
<dd>Retrieves the type code for this message. The returned value corresponds to one of the four &quot;Net::DBus::Binding::Message::MESSAGE_TYPE_*&quot; constants.</dd> 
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
<dt>my $sig = $msg-&gt;get_signature</dt> 
<dd>Retrieves a string representing the type signature of the values packed into the body of the message.</dd> 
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
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Server, Net::DBus::Binding::Connection, Net::DBus::Binding::Message::Signal, Net::DBus::Binding::Message::MethodCall, Net::DBus::Binding::Message::MethodReturn, Net::DBus::Binding::Message::Error</p>
