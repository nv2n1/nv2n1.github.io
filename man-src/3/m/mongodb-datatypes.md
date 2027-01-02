---
title: "MongoDB::DataTypes(3)"
name: "mongodb-datatypes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-datatypes/"
description: "MongoDB::DataTypes – Using MongoDB data types with Perl"
---

<p>MongoDB::DataTypes – Using MongoDB data types with Perl</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>DESCRIPTION</h2>
<p>MongoDB stores typed data in a data format called BSON (&lt;http://bsonspec.org/&gt;). This document describes how to work with BSON data types in the MongoDB Perl driver.</p>
<p>As of the MongoDB Perl driver v2.0.0, the driver relies on the external BSON library (and optional BSON::XS library) for converting between Perl data and the MongoDB BSON format.</p> <h3>Additional information</h3>
<p>Additional information about MongoDB documents and types may be found in the following MongoDB manual pages:</p>
<ul> <li>Documents &lt;https://docs.mongodb.com/manual/core/document/&gt;</li> <li>BSON Types &lt;https://docs.mongodb.com/manual/reference/bson-types/&gt;</li>
</ul> <h2>ESSENTIAL CONCEPTS</h2> <h3>MongoDB records are ordered documents</h3>
<p>A MongoDB record (i.e. &quot;row&quot;) is a BSON document -- a list of key-value pairs, like a Perl hash except that the keys in a BSON document are ordered. Keys are always strings. Values can be any of 20+ BSON types.</p>
<p>Queries and update specifications are also expressed as documents.</p> <h3>Type wrapper classes provide non-native and disambiguated types</h3>
<p>In order to represent BSON types that don't natively exist in Perl, we use type wrapper classes from the BSON library, such as BSON::OID and BSON::Time.</p>
<p>Wrappers for native types are available when necessary to address limitations in Perl's type system. For example, one can use BSON::Doc for a ordered hash or BSON::Int64 for a 64-bit integer.</p>
<p>The BSON class has attributes that configure how type wrappers are used during encoding and decoding.</p>
<p>The PERL-BSON Type Mapping documentation has a detailed table of all BSON type conversions.</p> <h3>String/number type conversion heuristics</h3>
<p>Perl's scalar values can have several underlying, internal representations such as double, integer, or string (see perlguts). When encoding to BSON, the default behavior is as follows:</p>
<ul> <li>If the value has a valid double representation, it will be encoded to BSON as a double.</li> <li>Otherwise, if the value has a valid integer interpretation, it will be encoded as either Int32 or Int64; the smallest type that the value fits will be used; a value that overflows will error.</li> <li>Otherwise, the value will be encoded as a UTF-8 string.</li>
</ul>
<p>The BSON library provides the &quot;prefer_numeric&quot; attribute to more aggressively coerce number-like strings that don't already have a numeric representation into a numeric form.</p> <h3>Order sometimes matters a lot</h3>
<p>When writing a query document, the order of <b>top</b> level keys doesn't matter, but the order of keys in any embedded documents does matter.</p>

<pre>    $coll-&gt;insert_one({
        name =&gt; { first =&gt; &quot;John&quot;, last =&gt; &quot;Doe&quot; },
        age =&gt; 42,
        color =&gt; &quot;blue&quot;,
    });
    # Order doesn't matter here
    $coll-&gt;find( { age =&gt; 42, color =&gt; &quot;blue&quot; } );     # MATCH
    $coll-&gt;find( { color =&gt; &quot;blue&quot;, age =&gt; 42 } );     # MATCH
    # Order *does* matter here
    $coll-&gt;find(
        { name =&gt; { first =&gt; &quot;John&quot;, last =&gt; &quot;Doe&quot; } } # MATCH
    );
    $coll-&gt;find(
        { name =&gt; { last =&gt; &quot;Doe&quot;, first =&gt; &quot;John&quot; } } # NO MATCH
    );
</pre>
<p>When specifying a sort order or the order of keys for an index, order matters whenever there is more than one key.</p>
<p>Because of Perl's hash order randomization, be very careful using native hashes with MongoDB. See the &quot;Documents&quot; section below for specific guidance.</p> <h2>THE BSON::TYPES LIBRARY</h2>
<p>BSON::Types is a library with helper subroutines to easily create BSON type wrappers. Use of this library is highly recommended.</p>

<pre>    use BSON::Types ':all';
    $int64   = bson_int64(42);         # force encoding more bits
    $decimal = bson_decimal(&quot;24.01&quot;);  # Decimal128 type
    $time    = bson_time();            # now
</pre>
<p>Examples in the rest of this document assume that all BSON::Types helper functions are loaded.</p> <h2>NOTES ON SPECIFIC TYPES</h2> <h3>Arrays</h3>
<p>BSON arrays encode and decode via Perl array references.</p> <h3>Documents</h3>
<p>Because Perl's hashes guarantee key-order randomness, using hash references as documents will lead to BSON documents with a different key order. For top-level keys, this shouldn't cause problems, but it may cause problems for embedded documents when querying, sorting or indexing on the embedded document.</p>
<p>For sending data to the server, the BSON::Doc class provides a very lightweight wrapper around ordered key-value pairs, but it's opaque.</p>

<pre>    $doc = bson_doc( name =&gt; &quot;Larry&quot;, color =&gt; &quot;purple&quot; );
</pre>
<p>You can also use Tie::IxHash for a more-interactive ordered document, but at the expense of tied-object overhead.</p>
<p>The BSON encoder has an &quot;ordered&quot; attribute that, if enabled, returns all documents as order-preserving tied hashes. This is slow, but is the only way to ensure that documents can roundtrip preserving key order.</p> <h3>Numbers</h3>
<p>By default, the BSON decoder decodes doubles and integers into a Perl-native form. To maximize fidelity during a roundtrip, the decoder supports the wrap_numbers attribute to always decode to a BSON type wrapper class with numeric overloading.</p>
<p><i>32-bit Platforms</i></p>
<p>On a 32-bit platform, the BSON library treats Math::BigInt as the &quot;native&quot; type for integers outside the (signed) 32-bit range. Values that are encoded as 64-bit integers will be decoded as Math::BigInt objects.</p>
<p><i>64-bit Platforms</i></p>
<p>On a 64-bit platform, (signed) Int64 values are supported, but, by default, numbers will be stored in the smallest BSON size needed. To force a 64-bit representation for numbers in the signed 32-bit range, use a type wrapper:</p>

<pre>    $int64 = bson_int64(0); # 64 bits of 0
</pre>
<p><i>Long doubles</i></p>
<p>On a perl compiled with long-double support, floating point number precision will be lost when sending data to MongoDB.</p>
<p><i>Decimal128</i></p>
<p>MongoDB 3.4 adds support for the IEEE 754 Decimal128 type. The BSON::Decimal128 class is used as a proxy for these values for both inserting and querying documents. Be sure to use <b>strings</b> when constructing Decimal128 objects.</p>

<pre>    $item = {
        name =&gt; &quot;widget&quot;,
        price =&gt; bson_decimal128(&quot;4.99&quot;), # 4.99 as a string
        currency =&gt; &quot;USD&quot;,
    };
    $coll-&gt;insert_one($item);
</pre> <h3>Strings</h3>
<p>String values are expected to be character-data (not bytes). They are encoded as UTF-8 before being sent to the database and decoded from UTF-8 when received. If a string can't be decoded, an error will be thrown.</p>
<p>To save or query arbitrary, non-UTF8 bytes, use a binary type wrapper (see &quot;Binary Data&quot;, below).</p> <h3>Booleans</h3>
<p>Boolean values are emulated using the boolean package via the &quot;boolean::true&quot; and &quot;boolean::false&quot; functions. Using boolean objects in documents will ensure the documents have the BSON boolean type in the database. Likewise, BSON boolean types in the database will be returned as boolean objects.</p>
<p>An example of inserting boolean values:</p>

<pre>    use boolean;
    $collection-&gt;insert_one({&quot;okay&quot; =&gt; true, &quot;name&quot; =&gt; &quot;fred&quot;});
</pre>
<p>An example of using boolean values for query operators (only returns documents where the name field exists):</p>

<pre>    $cursor = $collection-&gt;find({&quot;name&quot; =&gt; {'$exists' =&gt; true}});
</pre>
<p>Often, you can just use 1 or 0 in query operations instead of &quot;true&quot; and &quot;false&quot;, but some commands require boolean objects and the database will return an error if integers 1 or 0 are used.</p>
<p>Boolean objects from the following JSON libraries will also be encoded correctly in the database:</p>
<ul> <li>JSON::XS</li> <li>JSON::PP</li> <li>Cpanel::JSON::XS</li> <li>Mojo::JSON</li> <li>JSON::Tiny</li>
</ul> <h3>Object IDs</h3>
<p>The BSON object ID type (aka &quot;OID&quot;) is a 12 byte identifier that ensures uniqueness by mixing a timestamp and counter with host and process-specific bytes.</p>
<p>All MongoDB documents have an &quot;_id&quot; field as a unique identifier. This field does not have to be an object ID, but if the field does not exist, an object ID is created automatically for it when the document is inserted into the database.</p>
<p>The BSON::OID class is the type wrapper for object IDs.</p>
<p>To create a unique id:</p>

<pre>    $oid = bson_oid();
</pre>
<p>To create a BSON::OID from an existing 24-character hexadecimal string:</p>

<pre>    $oid = bson_oid(&quot;123456789012345678901234&quot;);
</pre> <h3>Regular Expressions</h3>
<p>Use &quot;qr/.../&quot; to use a regular expression in a query, but be sure to limit your regular expression to syntax and features supported by PCRE, which are not fully compatible with Perl &lt;https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions#Differences_from_Perl&gt;.</p>

<pre>    $cursor = $collection-&gt;find({&quot;name&quot; =&gt; qr/[Jj]oh?n/});
</pre>
<p>Regular expressions will match strings saved in the database.</p>
<p><b>NOTE</b>: only the following flags are supported: &quot;imsxlu&quot;.</p>
<p>You can also save and retrieve regular expressions themselves, but regular expressions will be retrieved as BSON::Regex objects for safety (these will round-trip correctly).</p>
<p>From that object, you can attempt to compile a reference to a &quot;qr{}&quot; using the &quot;try_compile&quot; method. However, due to PCRE differences, this could fail to compile or could have different match behavior than intended.</p>

<pre>    $collection-&gt;insert_one({&quot;regex&quot; =&gt; qr/foo/i});
    $obj = $collection-&gt;find_one;
    if (&quot;FOO&quot; =~ $obj-&gt;{regex}-&gt;try_compile) { # matches
        print &quot;hooray\n&quot;;
    }
</pre>
<p><b>SECURITY NOTE</b>: A regular expression can evaluate arbitrary code if &quot;use re 'eval'&quot; is in scope. You are strongly advised never to use untrusted input as a regular expression.</p> <h3>Dates</h3>
<p>BSON has a datetime type representing signed Int64 milliseconds relative to the Unix epoch. As of MongoDB v2.0.0, the lightweight BSON::Time wrapper is now the default wrapper for datetime data.</p>
<p>The bson_time() helper function uses fractional epoch seconds, for better integration with the Time::HiRes module:</p>

<pre>    use Time::HiRes 'time';
    $later = bson_time( time() + 60 );
</pre>
<p>For convenience, The default value for the helper is &quot;Time::HiRes::time&quot;:</p>

<pre>    $now = bson_time();
</pre>
<p>BSON::Time has methods for inflating into various popular Perl date classes, including DateTime, Time::Moment and DateTime::Tiny. The BSON encoder can also encode objects of these types, with limitations on precision and timezone based on the underlying class. For example, DateTime::Tiny has no time zone or sub-second precision.</p> <h3>Binary Data</h3>
<p>By default, all database strings are UTF-8. To store images, binaries, and other non-UTF-8 data, one can use the BSON binary data type via the BSON::Bytes wrapper.</p>
<p>The BSON binary type includes the notion of a &quot;subtype&quot; attribute, which can be any integer between 0 and 255. The meaning of subtypes from 0 to 127 are reserved for definition by MongoDB; values 128 to 255 are user-defined. Binary data values will only match in a MongoDB query if both the binary bytes and the subtypes are the same. The default subtype is 0 (a.k.a. &quot;generic binary data&quot;) and generally should not be modified.</p>
<p>To roundtrip binary data, use the BSON::Bytes wrapper:</p>

<pre>    # non-utf8 string
    $bytes = &quot;\xFF\xFE\xFF&quot;;
    $collection-&gt;insert_one({&quot;photo&quot; =&gt; bson_bytes($bytes)});
</pre>
<p>Binary data will be decoded into a BSON::Bytes object. It stringifies as the underlying bytes for convenience.</p>
<p>One can also store binary data by using a string reference.</p>

<pre>    $collection-&gt;insert_one({&quot;photo&quot; =&gt; \$bytes});
</pre> <h3>MinKey and MaxKey</h3>
<p>BSON::MinKey is &quot;less than&quot; any other value of any type. This can be useful for always returning certain documents first.</p>
<p>BSON::MaxKey is &quot;greater than&quot; any other value of any type. This can be useful for always returning certain documents last.</p>
<p>There is a helper function for each:</p>

<pre>    $min = bson_minkey();
    $max = bson_maxkey();
</pre> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
