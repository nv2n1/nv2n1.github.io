---
title: "BSON::Types(3)"
name: "bson-types"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-types/"
description: "BSON::Types – Helper functions to wrap BSON type classes"
---

<p>BSON::Types – Helper functions to wrap BSON type classes</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    $int32   = bson_int32(42);
    $double  = bson_double(3.14159);
    $decimal = bson_decimal("24.01");
    $time    = bson_time(); # now
    ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides helper functions for BSON type wrappers. Type wrappers use objects corresponding to BSON types to represent data that would have ambiguous type or don't have a native Perl representation</p>
<p>For example, because Perl scalars can represent strings, integers or floating point numbers, the serialization rules depend on various heuristics. By wrapping a Perl scalar with a class, such as BSON::Int32, users can specify exactly how a scalar should serialize to BSON.</p> <h2>FUNCTIONS</h2> <h3>bson_bytes</h3>
<pre>    $bytes = bson_bytes( $byte_string );
    $bytes = bson_bytes( $byte_string, $subtype );
</pre>
<p>This function returns a BSON::Bytes object wrapping the provided string. A numeric subtype may be provided as a second argument, but this is not recommended for new applications.</p> <h3>bson_code</h3>
<pre>    $code = bson_code( $javascript );
    $code = bson_code( $javascript, $hashref );
</pre>
<p>This function returns a BSON::Code object wrapping the provided Javascript code. An optional hashref representing variables in scope for the function may be given as well.</p> <h3>bson_dbref</h3>
<pre>    $dbref = bson_dbref( $object_id, $collection_name );
</pre>
<p>This function returns a BSON::DBRef object wrapping the provided Object ID and collection name.</p> <h3>bson_decimal128</h3>
<pre>    $decimal = bson_decimal128( &quot;0.12&quot; );
    $decimal = bson_decimal128( &quot;1.23456789101112131415116E-412&quot; );
</pre>
<p>This function returns a BSON::Decimal128 object wrapping the provided decimal <b>string</b>. Unlike floating point values, this preserves exact decimal precision.</p> <h3>bson_doc</h3>
<pre>    $doc = bson_doc( first =&gt; &quot;hello, second =&gt; &quot;world&quot; );
</pre>
<p>This function returns a BSON::Doc object, which preserves the order of the provided key-value pairs.</p> <h3>bson_array</h3>
<pre>    $doc = bson_array(...);
</pre>
<p>This function returns a BSON::Array object, which preserves the order of the provided list of elements.</p> <h3>bson_double</h3>
<pre>    $double = bson_double( 1.0 );
</pre>
<p>This function returns a BSON::Double object wrapping a native double value. This ensures it serializes to BSON as a double rather than a string or integer given Perl's lax typing for scalars.</p> <h3>bson_int32</h3>
<pre>    $int32 = bson_int32( 42 );
</pre>
<p>This function returns a BSON::Int32 object wrapping a native integer value. This ensures it serializes to BSON as an Int32 rather than a string or double given Perl's lax typing for scalars.</p> <h3>bson_int64</h3>
<pre>    $int64 = bson_int64( 0 ); # 64-bit zero
</pre>
<p>This function returns a BSON::Int64 object, wrapping a native integer value. This ensures it serializes to BSON as an Int64 rather than a string or double given Perl's lax typing for scalars.</p> <h3>bson_maxkey</h3>
<pre>    $maxkey = bson_maxkey();
</pre>
<p>This function returns a singleton representing the &quot;maximum key&quot; BSON type.</p> <h3>bson_minkey</h3>
<pre>    $minkey = bson_minkey();
</pre>
<p>This function returns a singleton representing the &quot;minimum key&quot; BSON type.</p> <h3>bson_oid</h3>
<pre>    $oid = bson_oid();         # generate a new one
    $oid = bson_oid( $bytes ); # from 12-byte packed OID
    $oid = bson_oid( $hex   ); # from 24 hex characters
</pre>
<p>This function returns a BSON::OID object wrapping a 12-byte MongoDB Object ID. With no arguments, a new, unique Object ID is generated instead. If 24 hexadecimal characters are given, they will be packed into a 12-byte Object ID.</p> <h3>bson_raw</h3>
<pre>    $raw = bson_raw( $bson_encoded );
</pre>
<p>This function returns a BSON::Raw object wrapping an already BSON-encoded document.</p> <h3>bson_regex</h3>
<pre>    $regex = bson_regex( $pattern );
    $regex = bson_regex( $pattern, $flags );
</pre>
<p>This function returns a BSON::Regex object wrapping a PCRE pattern and optional flags.</p> <h3>bson_string</h3>
<pre>    $string = bson_string( &quot;08544&quot; );
</pre>
<p>This function returns a BSON::String object, wrapping a native string value. This ensures it serializes to BSON as a UTF-8 string rather than an integer or double given Perl's lax typing for scalars.</p> <h3>bson_time</h3>
<pre>    $time = bson_time( $seconds_from_epoch );
</pre>
<p>This function returns a BSON::Time object representing a UTC date and time to millisecond precision. The argument must be given as a number of seconds relative to the Unix epoch (positive or negative). The number may be a floating point value for fractional seconds. If no argument is provided, the current time from Time::HiRes is used.</p> <h3>bson_timestamp</h3>
<pre>    $timestamp = bson_timestamp( $seconds_from_epoch, $increment );
</pre>
<p>This function returns a BSON::Timestamp object. It is not recommended for general use.</p> <h3>bson_bool (DISCOURAGED)</h3>
<pre>    # for consistency with other helpers
    $bool = bson_bool( $expression );
    # preferred for efficiency
    use boolean;
    $bool = boolean( $expression );
</pre>
<p>This function returns a boolean object (true or false) based on the provided expression (or false if no expression is provided). It is provided for consistency so that all BSON types have a corresponding helper function.</p>
<p>For efficiency, use boolean::boolean() directly, instead.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
