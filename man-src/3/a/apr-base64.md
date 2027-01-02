---
title: "APR::Base64(3)"
name: "apr-base64"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-base64/"
description: "APR::Base64 – Perl API for APR base64 encoding/decoding functionality"
---

<p>APR::Base64 – Perl API for APR base64 encoding/decoding functionality</p> <h2>Synopsis</h2>
<pre><code>  use APR::Base64 ();
  
  my $clear   = "foo"
  my $encoded = APR::Base64::encode($clear);
  my $decoded = APR::Base64::decode($encoded);
  my $len_enc = APR::Base64::encode_len(length $clear);</code></pre><h2>Description</h2>
<p>&quot;APR::Base64&quot; provides the access to APR's base64 encoding and decoding API.</p> <h2>API</h2>
<p>&quot;APR::Base64&quot; provides the following functions and/or methods:</p> <h3>&quot;decode&quot;</h3>
<p>Decode a base64 encoded string</p>

<pre>  $decoded = decode($encoded);
</pre>
<dl> 
<dt>arg1: $encoded ( string )</dt> 
<dd>The encoded string.</dd> 
<dt>ret: $decoded ( string )</dt> 
<dd>The decoded string.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;encode&quot;</h3>
<p>Encode a string to base64</p>

<pre>  $encoded = encode($clear);
</pre>
<dl> 
<dt>arg1: $clear ( string )</dt> 
<dd>The unencoded string.</dd> 
<dt>ret: $encoded ( string )</dt> 
<dd>The encoded string.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;encode_len&quot;</h3>
<p>Given the length of an unencoded string, get the length of the encoded string.</p>

<pre>  $len_enc = encode_len($len_clear);
</pre>
<dl> 
<dt>arg1: $len_clear ( integer )</dt> 
<dd>the length of an unencoded string.</dd> 
<dt>ret: $len_enc ( integer )</dt> 
<dd>the length of the string after it is encoded</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
