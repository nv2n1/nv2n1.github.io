---
title: "Types::Serialiser(3)"
name: "types-serialiser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-serialiser/"
description: "Types::Serialiser – simple data types for common serialisation formats"
---

<p>Types::Serialiser – simple data types for common serialisation formats</p>  <h2>DESCRIPTION</h2>
<p>This module provides some extra datatypes that are used by common serialisation formats such as JSON or CBOR. The idea is to have a repository of simple/small constants and containers that can be shared by different implementations so they become interoperable between each other.</p> <h2>SIMPLE SCALAR CONSTANTS</h2>
<p>Simple scalar constants are values that are overloaded to act like simple Perl values, but have (class) type to differentiate them from normal Perl scalars. This is necessary because these have different representations in the serialisation formats.</p>
<p>In the following, functions with zero or one arguments have a prototype of &quot;()&quot; and &quot;($)&quot;, respectively, so act as constants and unary operators.</p> <h3>BOOLEANS (Types::Serialiser::Boolean class)</h3>
<p>This type has only two instances, true and false. A natural representation for these in Perl is 1 and 0, but serialisation formats need to be able to differentiate between them and mere numbers.</p>
<dl> 
<dt>$Types::Serialiser::true, Types::Serialiser::true</dt> 
<dd>This value represents the &quot;true&quot; value. In most contexts is acts like the number 1. It is up to you whether you use the variable form ($Types::Serialiser::true) or the constant form (&quot;Types::Serialiser::true&quot;). <p>The constant is represented as a reference to a scalar containing 1 - implementations are allowed to directly test for this.</p> </dd> 
<dt>$Types::Serialiser::false, Types::Serialiser::false</dt> 
<dd>This value represents the &quot;false&quot; value. In most contexts is acts like the number 0. It is up to you whether you use the variable form ($Types::Serialiser::false) or the constant form (&quot;Types::Serialiser::false&quot;). <p>The constant is represented as a reference to a scalar containing 0 - implementations are allowed to directly test for this.</p> </dd> 
<dt>Types::Serialiser::as_bool $value</dt> 
<dd>Converts a Perl scalar into a boolean, which is useful syntactic sugar. Strictly equivalent to:  <pre>   $value ? $Types::Serialiser::true : $Types::Serialiser::false
    </pre> </dd> 
<dt>$is_bool = Types::Serialiser::is_bool $value</dt> 
<dd>Returns true iff the $value is either $Types::Serialiser::true or $Types::Serialiser::false. <p>For example, you could differentiate between a perl true value and a &quot;Types::Serialiser::true&quot; by using this:</p>  <pre>   $value &amp;&amp; Types::Serialiser::is_bool $value
    </pre> </dd> 
<dt>$is_true = Types::Serialiser::is_true $value</dt> 
<dd>Returns true iff $value is $Types::Serialiser::true.</dd> 
<dt>$is_false = Types::Serialiser::is_false $value</dt> 
<dd>Returns false iff $value is $Types::Serialiser::false.</dd>
</dl> <h3>ERROR (Types::Serialiser::Error class)</h3>
<p>This class has only a single instance, &quot;error&quot;. It is used to signal an encoding or decoding error. In CBOR for example, and object that couldn't be encoded will be represented by a CBOR undefined value, which is represented by the error value in Perl.</p>
<dl> 
<dt>$Types::Serialiser::error, Types::Serialiser::error</dt> 
<dd>This value represents the &quot;error&quot; value. Accessing values of this type will throw an exception. <p>The constant is represented as a reference to a scalar containing &quot;undef&quot; - implementations are allowed to directly test for this.</p> </dd> 
<dt>$is_error = Types::Serialiser::is_error $value</dt> 
<dd>Returns false iff $value is $Types::Serialiser::error.</dd>
</dl> <h2>NOTES FOR XS USERS</h2>
<p>The recommended way to detect whether a scalar is one of these objects is to check whether the stash is the &quot;Types::Serialiser::Boolean&quot; or &quot;Types::Serialiser::Error&quot; stash, and then follow the scalar reference to see if it's 1 (true), 0 (false) or &quot;undef&quot; (error).</p>
<p>While it is possible to use an isa test, directly comparing stash pointers is faster and guaranteed to work.</p>
<p>For historical reasons, the &quot;Types::Serialiser::Boolean&quot; stash is just an alias for &quot;JSON::PP::Boolean&quot;. When printed, the classname with usually be &quot;JSON::PP::Boolean&quot;, but isa tests and stash pointer comparison will normally work correctly (i.e. Types::Serialiser::true ISA JSON::PP::Boolean, but also ISA Types::Serialiser::Boolean).</p> <h2>A GENERIC OBJECT SERIALIATION PROTOCOL</h2>
<p>This section explains the object serialisation protocol used by CBOR::XS. It is meant to be generic enough to support any kind of generic object serialiser.</p>
<p>This protocol is called &quot;the Types::Serialiser object serialisation protocol&quot;.</p> <h3>ENCODING</h3>
<p>When the encoder encounters an object that it cannot otherwise encode (for example, CBOR::XS can encode a few special types itself, and will first attempt to use the special &quot;TO_CBOR&quot; serialisation protocol), it will look up the &quot;FREEZE&quot; method on the object.</p>
<p>Note that the &quot;FREEZE&quot; method will normally be called <i>during</i> encoding, and <i>MUST NOT</i> change the data structure that is being encoded in any way, or it might cause memory corruption or worse.</p>
<p>If it exists, it will call it with two arguments: the object to serialise, and a constant string that indicates the name of the data model. For example CBOR::XS uses &quot;CBOR&quot;, and the JSON and JSON::XS modules (or any other JSON serialiser), would use &quot;JSON&quot; as second argument.</p>
<p>The &quot;FREEZE&quot; method can then return zero or more values to identify the object instance. The serialiser is then supposed to encode the class name and all of these return values (which must be encodable in the format) using the relevant form for Perl objects. In CBOR for example, there is a registered tag number for encoded perl objects.</p>
<p>The values that &quot;FREEZE&quot; returns must be serialisable with the serialiser that calls it. Therefore, it is recommended to use simple types such as strings and numbers, and maybe array references and hashes (basically, the JSON data model). You can always use a more complex format for a specific data model by checking the second argument, the data model.</p>
<p>The &quot;data model&quot; is not the same as the &quot;data format&quot; - the data model indicates what types and kinds of return values can be returned from &quot;FREEZE&quot;. For example, in &quot;CBOR&quot; it is permissible to return tagged CBOR values, while JSON does not support these at all, so &quot;JSON&quot; would be a valid (but too limited) data model name for &quot;CBOR::XS&quot;. similarly, a serialising format that supports more or less the same data model as JSON could use &quot;JSON&quot; as data model without losing anything.</p> <h3>DECODING</h3>
<p>When the decoder then encounters such an encoded perl object, it should look up the &quot;THAW&quot; method on the stored classname, and invoke it with the classname, the constant string to identify the data model/data format, and all the return values returned by &quot;FREEZE&quot;.</p> <h3>EXAMPLES</h3>
<p>See the &quot;OBJECT SERIALISATION&quot; section in the CBOR::XS manpage for more details, an example implementation, and code examples.</p>
<p>Here is an example &quot;FREEZE&quot;/&quot;THAW&quot; method pair:</p>

<pre>   sub My::Object::FREEZE {
      my ($self, $model) = @_;
      ($self-&gt;{type}, $self-&gt;{id}, $self-&gt;{variant})
   }
   sub My::Object::THAW {
      my ($class, $model, $type, $id, $variant) = @_;
      $class-&gt;new (type =&gt; $type, id =&gt; $id, variant =&gt; $variant)
   }
</pre> <h2>BUGS</h2>
<p>The use of overload makes this module much heavier than it should be (on my system, this module: 4kB RSS, overload: 260kB RSS).</p> <h2>SEE ALSO</h2>
<p>Currently, JSON::XS and CBOR::XS use these types.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
