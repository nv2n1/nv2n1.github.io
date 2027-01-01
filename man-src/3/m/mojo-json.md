---
title: "Mojo::JSON(3)"
name: "mojo-json"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-json/"
description: "Mojo::JSON – Minimalistic JSON"
---

<p>Mojo::JSON – Minimalistic JSON</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::JSON qw(decode_json encode_json);
  my $bytes = encode_json {foo =&gt; [1, 2], bar =&gt; 'hello!', baz =&gt; \1};
  my $hash  = decode_json $bytes;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::JSON is a minimalistic and possibly the fastest pure-Perl implementation of RFC 8259 &lt;https://tools.ietf.org/html/rfc8259&gt;.</p>
<p>It supports normal Perl data types like scalar, array reference, hash reference and will try to call the &quot;TO_JSON&quot; method on blessed references, or stringify them if it doesn't exist. Differentiating between strings and numbers in Perl is hard, depending on how it has been used, a scalar can be both at the same time. The string value has a higher precedence unless both representations are equivalent.</p>

<pre>  [1, -2, 3]     -&gt; [1, -2, 3]
  {&quot;foo&quot;: &quot;bar&quot;} -&gt; {foo =&gt; 'bar'}
</pre>
<p>Literal names will be translated to and from Mojo::JSON constants or a similar native Perl value.</p>

<pre>  true  -&gt; Mojo::JSON-&gt;true
  false -&gt; Mojo::JSON-&gt;false
  null  -&gt; undef
</pre>
<p>In addition scalar references will be used to generate booleans, based on if their values are true or false.</p>

<pre>  \1 -&gt; true
  \0 -&gt; false
</pre>
<p>The character &quot;/&quot; will always be escaped to prevent XSS attacks.</p>

<pre>  &quot;&lt;/script&gt;&quot; -&gt; &quot;&lt;\/script&gt;&quot;
</pre>
<p>For better performance the optional module Cpanel::JSON::XS (4.20+) will be used automatically if possible. This can also be disabled with the &quot;MOJO_NO_JSON_XS&quot; environment variable.</p> <h2>FUNCTIONS</h2>
<p>Mojo::JSON implements the following functions, which can be imported individually.</p> <h3>decode_json</h3>
<pre>  my $value = decode_json $bytes;
</pre>
<p>Decode JSON to Perl value and die if decoding fails.</p> <h3>encode_json</h3>
<pre>  my $bytes = encode_json {i =&gt; '♥ mojolicious'};
</pre>
<p>Encode Perl value to JSON.</p> <h3>false</h3>
<pre>  my $false = false;
</pre>
<p>False value, used because Perl has no native equivalent.</p> <h3>from_json</h3>
<pre>  my $value = from_json $chars;
</pre>
<p>Decode JSON text that is not &quot;UTF-8&quot; encoded to Perl value and die if decoding fails.</p> <h3>j</h3>
<pre>  my $bytes = j [1, 2, 3];
  my $bytes = j {i =&gt; '♥ mojolicious'};
  my $value = j $bytes;
</pre>
<p>Encode Perl data structure (which may only be an array reference or hash reference) or decode JSON, an &quot;undef&quot; return value indicates a bare &quot;null&quot; or that decoding failed.</p> <h3>to_json</h3>
<pre>  my $chars = to_json {i =&gt; '♥ mojolicious'};
</pre>
<p>Encode Perl value to JSON text without &quot;UTF-8&quot; encoding it.</p> <h3>true</h3>
<pre>  my $true = true;
</pre>
<p>True value, used because Perl has no native equivalent.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
