---
title: "Mango::BSON(3)"
name: "mango-bson"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson/"
description: "Mango::BSON – BSON"
---

<p>Mango::BSON – BSON</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON ':bson';
  my $bson = bson_encode {
    foo       =&gt; 'bar',
    baz       =&gt; 0.42,
    unordered =&gt; {one =&gt; [1, 2, 3], two =&gt; bson_time},
    ordered   =&gt; bson_doc(one =&gt; qr/test/i, two =&gt; bson_true)
  };
  my $doc = bson_decode $bson;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON is a minimalistic implementation of &lt;http://bsonspec.org&gt;.</p>
<p>In addition to a bunch of custom BSON data types it supports normal Perl data types like scalar, regular expression, &quot;undef&quot;, array reference, hash reference and will try to call the &quot;TO_BSON&quot; and &quot;TO_JSON&quot; methods on blessed references, or stringify them if it doesn't exist. Scalar references will be used to generate booleans, based on if their values are true or false.</p> <h2>FUNCTIONS</h2>
<p>Mango::BSON implements the following functions, which can be imported individually or at once with the &quot;:bson&quot; flag.</p> <h3>bson_bin</h3>
<pre>  my $bin = bson_bin $bytes;
</pre>
<p>Create new BSON element of the binary type with Mango::BSON::Binary, defaults to the &quot;generic&quot; binary subtype.</p>

<pre>  # Function
  bson_bin($bytes)-&gt;type('function');
  # MD5
  bson_bin($bytes)-&gt;type('md5');
  # UUID
  bson_bin($bytes)-&gt;type('uuid');
  # User defined
  bson_bin($bytes)-&gt;type('user_defined');
</pre> <h3>bson_code</h3>
<pre>  my $code = bson_code 'function () {}';
</pre>
<p>Create new BSON element of the code type with Mango::BSON::Code.</p>

<pre>  # With scope
  bson_code('function () {}')-&gt;scope({foo =&gt; 'bar'});
</pre> <h3>bson_dbref</h3>
<pre>  my $dbref = bson_dbref 'test', $oid;
</pre>
<p>Create a new database reference.</p>

<pre>  # Longer version
  my $dbref = {'$ref' =&gt; 'test', '$id' =&gt; $oid};
</pre> <h3>bson_decode</h3>
<pre>  my $doc = bson_decode $bson;
</pre>
<p>Decode BSON into Perl data structures.</p> <h3>bson_doc</h3>
<pre>  my $doc = bson_doc;
  my $doc = bson_doc foo =&gt; 'bar', baz =&gt; 0.42, yada =&gt; {yada =&gt; [1, 2, 3]};
</pre>
<p>Create new BSON document with Mango::BSON::Document, which can also be used as a generic ordered hash.</p>

<pre>  # Order is preserved
  my $hash = bson_doc one =&gt; 1, two =&gt; 2, three =&gt; 3;
  $hash-&gt;{four} = 4;
  delete $hash-&gt;{two};
  say for keys %$hash;
</pre> <h3>bson_double</h3>
<pre>  my $doc = { foo =&gt; bson_double(13.0) };
</pre>
<p>Force a scalar value to be encoded as a double in MongoDB. Croaks if the value is incompatible with the double type.</p> <h3>bson_encode</h3>
<pre>  my $bson = bson_encode $doc;
  my $bson = bson_encode {};
</pre>
<p>Encode Perl data structures into BSON.</p> <h3>bson_false</h3>
<pre>  my $false = bson_false;
</pre>
<p>Create new BSON element of the boolean type false.</p> <h3>bson_int32</h3>
<pre>  my $doc = { foo =&gt; bson_int32(13) };
  # This will die (integer is too big)
  my $doc = { foo =&gt; bson_int32(2147483648) };
</pre>
<p>Force a scalar value to be encoded as a 32 bit integer in MongoDB. Croaks if the value is incompatible with the int32 type.</p> <h3>bson_int64</h3>
<pre>  my $doc = { foo =&gt; bson_int64(666) };
</pre>
<p>Force a scalar value to be encoded as a 64 bit integer in MongoDB. Croaks if the value is incompatible with the int64 type.</p> <h3>bson_length</h3>
<pre>  my $len = bson_length $bson;
</pre>
<p>Check BSON length prefix.</p> <h3>bson_max</h3>
<pre>  my $max_key = bson_max;
</pre>
<p>Create new BSON element of the max key type.</p> <h3>bson_min</h3>
<pre>  my $min_key = bson_min;
</pre>
<p>Create new BSON element of the min key type.</p> <h3>bson_oid</h3>
<pre>  my $oid = bson_oid;
  my $oid = bson_oid '1a2b3c4e5f60718293a4b5c6';
</pre>
<p>Create new BSON element of the object id type with Mango::BSON::ObjectID, defaults to generating a new unique object id.</p>

<pre>  # Generate object id with specific epoch time
  my $oid = bson_oid-&gt;from_epoch(1359840145);
</pre> <h3>bson_raw</h3>
<pre>  my $raw = bson_raw $bson;
</pre>
<p>Pre-encoded BSON document.</p>

<pre>  # Longer version
  my $raw = {'$bson' =&gt; $bson};
  # Embed pre-encoded BSON document
  my $first  = bson_encode {foo =&gt; 'bar'};
  my $second = bson_encode {test =&gt; bson_raw $first};
</pre> <h3>bson_time</h3>
<pre>  my $now  = bson_time;
  my $time = bson_time time * 1000;
</pre>
<p>Create new BSON element of the UTC datetime type with Mango::BSON::Time, defaults to milliseconds since the UNIX epoch.</p>

<pre>  # &quot;1360626536.748&quot;
  bson_time(1360626536748)-&gt;to_epoch;
  # &quot;2013-02-11T23:48:56.748Z&quot;
  bson_time(1360626536748)-&gt;to_datetime;
</pre> <h3>bson_true</h3>
<pre>  my $true = bson_true;
</pre>
<p>Create new BSON element of the boolean type true.</p> <h3>bson_ts</h3>
<pre>  my $timestamp = bson_ts 23, 24;
</pre>
<p>Create new BSON element of the timestamp type with Mango::BSON::Timestamp.</p> <h3>encode_cstring</h3>
<pre>  my $bytes = encode_cstring $cstring;
</pre>
<p>Encode cstring.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
