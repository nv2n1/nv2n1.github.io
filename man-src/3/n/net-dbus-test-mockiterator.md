---
title: "Net::DBus::Test::MockIterator(3)"
name: "net-dbus-test-mockiterator"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-test-mockiterator/"
description: "Net::DBus::Test::MockIterator – Iterator over a mock message"
---

<p>Net::DBus::Test::MockIterator – Iterator over a mock message</p> <h2>SYNOPSIS</h2>
<p>Creating a new message</p><pre><code>  my $msg = new Net::DBus::Test::MockMessage
  my $iterator = $msg-&gt;iterator;
  $iterator-&gt;append_boolean(1);
  $iterator-&gt;append_byte(123);</code></pre><p>Reading from a message</p><pre><code>  my $msg = ...get it from somewhere...
  my $iter = $msg-&gt;iterator();
  my $i = 0;
  while ($iter-&gt;has_next()) {
    $iter-&gt;next();
    $i++;
    if ($i == 1) {
       my $val = $iter-&gt;get_boolean();
    } elsif ($i == 2) {
       my $val = $iter-&gt;get_byte();
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a &quot;mock&quot; counterpart to the Net::DBus::Binding::Iterator object which is capable of iterating over mock message objects. Instances of this module are not created directly, instead they are obtained via the &quot;iterator&quot; method on the Net::DBus::Test::MockMessage module.</p> <h2>METHODS</h2>
<dl> 
<dt>$res = $iter-&gt;<b>has_next()</b></dt> 
<dd>Determines if there are any more fields in the message itertor to be read. Returns a positive value if there are more fields, zero otherwise.</dd> 
<dt>$success = $iter-&gt;<b>next()</b></dt> 
<dd>Skips the iterator onto the next field in the message. Returns a positive value if the current field pointer was successfully advanced, zero otherwise.</dd> 
<dt>my $val = $iter-&gt;<b>get_boolean()</b></dt> 
 
<dt>$iter-&gt;append_boolean($val);</dt> 
<dd>Read or write a boolean value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_byte()</b></dt> 
 
<dt>$iter-&gt;append_byte($val);</dt> 
<dd>Read or write a single byte value from/to the message iterator.</dd> 
<dt>my $val = $iter-&gt;<b>get_string()</b></dt> 
 
<dt>$iter-&gt;append_string($val);</dt> 
<dd>Read or write a UTF-8 string value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_object_path()</b></dt> 
 
<dt>$iter-&gt;append_object_path($val);</dt> 
<dd>Read or write a UTF-8 string value, whose contents is a valid object path, from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_signature()</b></dt> 
 
<dt>$iter-&gt;append_signature($val);</dt> 
<dd>Read or write a UTF-8 string, whose contents is a valid type signature, value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_int16()</b></dt> 
 
<dt>$iter-&gt;append_int16($val);</dt> 
<dd>Read or write a signed 16 bit value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_uint16()</b></dt> 
 
<dt>$iter-&gt;append_uint16($val);</dt> 
<dd>Read or write an unsigned 16 bit value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_int32()</b></dt> 
 
<dt>$iter-&gt;append_int32($val);</dt> 
<dd>Read or write a signed 32 bit value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_uint32()</b></dt> 
 
<dt>$iter-&gt;append_uint32($val);</dt> 
<dd>Read or write an unsigned 32 bit value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_int64()</b></dt> 
 
<dt>$iter-&gt;append_int64($val);</dt> 
<dd>Read or write a signed 64 bit value from/to the message iterator. An error will be raised if this build of Perl does not support 64 bit integers</dd> 
<dt>my $val = $iter-&gt;<b>get_uint64()</b></dt> 
 
<dt>$iter-&gt;append_uint64($val);</dt> 
<dd>Read or write an unsigned 64 bit value from/to the message iterator. An error will be raised if this build of Perl does not support 64 bit integers</dd> 
<dt>my $val = $iter-&gt;<b>get_double()</b></dt> 
 
<dt>$iter-&gt;append_double($val);</dt> 
<dd>Read or write a double precision floating point value from/to the message iterator</dd> 
<dt>my $val = $iter-&gt;<b>get_unix_fd()</b></dt> 
 
<dt>$iter-&gt;append_unix_fd($val);</dt> 
<dd>Read or write a unix_fd value from/to the message iterator</dd> 
<dt>my $value = $iter-&gt;<b>get()</b></dt> 
 
<dt>my $value = $iter-&gt;get($type);</dt> 
<dd>Get the current value pointed to by this iterator. If the optional $type parameter is supplied, the wire type will be compared with the desired type &amp; a warning output if their differ. The $type value must be one of the &quot;Net::DBus::Binding::Message::TYPE*&quot; constants.</dd> 
<dt>my $hashref = $iter-&gt;<b>get_dict()</b></dt> 
<dd>If the iterator currently points to a dictionary value, unmarshalls and returns the value as a hash reference.</dd> 
<dt>my $hashref = $iter-&gt;<b>get_array()</b></dt> 
<dd>If the iterator currently points to an array value, unmarshalls and returns the value as a array reference.</dd> 
<dt>my $hashref = $iter-&gt;<b>get_variant()</b></dt> 
<dd>If the iterator currently points to a variant value, unmarshalls and returns the value contained in the variant.</dd> 
<dt>my $hashref = $iter-&gt;<b>get_struct()</b></dt> 
<dd>If the iterator currently points to an struct value, unmarshalls and returns the value as a array reference. The values in the array correspond to members of the struct.</dd> 
<dt>$iter-&gt;append($value)</dt> 
 
<dt>$iter-&gt;append($value, $type)</dt> 
<dd>Appends a value to the message associated with this iterator. The value is marshalled into wire format, according to the following rules. <p>If the $value is an instance of Net::DBus::Binding::Value, the embedded data type is used.</p> <p>If the $type parameter is supplied, that is taken to represent the data type. The type must be one of the &quot;Net::DBus::Binding::Message::TYPE_*&quot; constants.</p> <p>Otherwise, the data type is chosen to be a string, dict or array according to the perl data types SCALAR, HASH or ARRAY.</p> </dd> 
<dt>my $type = $iter-&gt;guess_type($value)</dt> 
<dd>Make a best guess at the on the wire data type to use for marshalling $value. If the value is a hash reference, the dictionary type is returned; if the value is an array reference the array type is returned; otherwise the string type is returned.</dd> 
<dt>my $sig = $iter-&gt;format_signature($type)</dt> 
<dd>Given a data type representation, construct a corresponding signature string</dd> 
<dt>$iter-&gt;append_array($value, $type)</dt> 
<dd>Append an array of values to the message. The $value parameter must be an array reference, whose elements all have the same data type specified by the $type parameter.</dd> 
<dt>$iter-&gt;append_struct($value, $type)</dt> 
<dd>Append a struct to the message. The $value parameter must be an array reference, whose elements correspond to members of the structure. The $type parameter encodes the type of each member of the struct.</dd> 
<dt>$iter-&gt;append_dict($value, $type)</dt> 
<dd>Append a dictionary to the message. The $value parameter must be an hash reference.The $type parameter encodes the type of the key and value of the hash.</dd> 
<dt>$iter-&gt;append_variant($value)</dt> 
<dd>Append a value to the message, encoded as a variant type. The $value can be of any type, however, the variant will be encoded as either a string, dictionary or array according to the rules of the &quot;guess_type&quot; method.</dd> 
<dt>my $type = $iter-&gt;get_arg_type</dt> 
<dd>Retrieves the type code of the value pointing to by this iterator. The returned code will correspond to one of the constants &quot;Net::DBus::Binding::Message::TYPE_*&quot;</dd> 
<dt>my $type = $iter-&gt;get_element_type</dt> 
<dd>If the iterator points to an array, retrieves the type code of array elements. The returned code will correspond to one of the constants &quot;Net::DBus::Binding::Message::TYPE_*&quot;</dd>
</dl> <h2>BUGS</h2>
<p>It doesn't completely replicate the API of Net::DBus::Binding::Iterator, merely enough to make the high level bindings work in a test scenario.</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Test::MockMessage, Net::DBus::Binding::Iterator, &lt;http://www.mockobjects.com/Faq.html&gt;</p>
