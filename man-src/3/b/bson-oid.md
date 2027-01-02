---
title: "BSON::OID(3)"
name: "bson-oid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-oid/"
description: "BSON::OID – BSON type wrapper for Object IDs"
---

<p>BSON::OID – BSON type wrapper for Object IDs</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    my $oid  = bson_oid();
    my $oid  = bson_oid-&gt;from_epoch(1467543496, 0); # for queries only
    my $bytes = $oid-&gt;oid;
    my $hex   = $oid-&gt;hex;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a wrapper around a BSON Object ID &lt;https://docs.mongodb.com/manual/reference/method/ObjectId/&gt;.</p> <h2>ATTRIBUTES</h2> <h3>oid</h3>
<p>A 12-byte (packed) Object ID (OID) string. If not provided, a new OID will be generated.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $oid = BSON::OID-&gt;new;
    my $oid = BSON::OID-&gt;new( oid =&gt; $twelve_bytes );
</pre>
<p>This is the preferred way to generate an OID. Without arguments, a unique OID will be generated. With a 12-byte string, an object can be created around an existing OID byte-string.</p> <h3>from_epoch</h3>
<pre>    # generate a new OID
    my $oid = BSON::OID-&gt;from_epoch( $epoch, 0); # other bytes zeroed
    my $oid = BSON::OID-&gt;from_epoch( $epoch, $eight_more_bytes );
    # reset an existing OID
    $oid-&gt;from_epoch( $new_epoch, 0 );
    $oid-&gt;from_epoch( $new_epoch, $eight_more_bytes );
</pre>
<p><b>Warning!</b> You should not rely on this method for a source of unique IDs. Use this method for query boundaries, only.</p>
<p>An OID is a twelve-byte string. Typically, the first four bytes represent integer seconds since the Unix epoch in big-endian format. The remaining bytes ensure uniqueness.</p>
<p>With this method, the first argument to this method is an epoch time (in integer seconds). The second argument is the remaining eight-bytes to append to the string.</p>
<p>When called as a class method, it returns a new BSON::OID object. When called as an object method, it mutates the existing internal OID value.</p>
<p>As a special case, if the second argument is <b>defined</b> and zero (&quot;0&quot;), then the remaining bytes will be zeroed.</p>

<pre>    my $oid = BSON::OID-&gt;from_epoch(1467545180, 0);
</pre>
<p>This is particularly useful when looking for documents by their insertion date: you can simply look for OIDs which are greater or lower than the one generated with this method.</p>
<p>For backwards compatibility with Mango, if called without a second argument, the method generates the remainder of the fields &quot;like usual&quot;. This is equivalent to calling &quot;BSON::OID-&gt;new&quot; and replacing the first four bytes with the packed epoch value.</p>

<pre>    # UNSAFE: don't do this unless you have to
    my $oid = BSON::OID-&gt;from_epoch(1467545180);
</pre>
<p>If you insist on creating a unique OID with &quot;from_epoch&quot;, set the remaining eight bytes in a way that guarantees thread-safe uniqueness, such as from a reliable source of randomness (see Crypt::URandom).</p>

<pre>  use Crypt::Random 'urandom';
  my $oid = BSON::OID-&gt;from_epoch(1467545180, urandom(8));
</pre> <h3>hex</h3>
<p>Returns the &quot;oid&quot; attributes as 24-byte hexadecimal value</p> <h3>get_time</h3>
<p>Returns a number corresponding to the portion of the &quot;oid&quot; value that represents seconds since the epoch.</p> <h3>TO_JSON</h3>
<p>Returns a string for this OID, with the OID given as 24 hex digits.</p>
<p>If the &quot;BSON_EXTJSON&quot; option is true, it will instead be compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$oid&quot; : &quot;012345678901234567890123&quot;}
</pre> <h2>OVERLOAD</h2>
<p>The string operator is overloaded so any string operations will actually use the 24-character hex value of the OID. Fallback overloading is enabled.</p>
<p>Both numeric comparison (&quot;&lt;=&gt;&quot;) and string comparison (&quot;cmp&quot;) are overloaded to do string comparison of the 24-character hex value of the OID. If used with a non-BSON::OID object, be sure to provide a 24-character hex string or the results are undefined.</p> <h2>THREADS</h2>
<p>This module is thread safe.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
