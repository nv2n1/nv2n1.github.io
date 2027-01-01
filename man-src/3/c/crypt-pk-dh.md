---
title: "Crypt::PK::DH(3)"
name: "crypt-pk-dh"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-dh/"
description: "Crypt::PK::DH – Public key cryptography based on Diffie-Hellman"
---

<p>Crypt::PK::DH – Public key cryptography based on Diffie-Hellman</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 #Shared secret
 my $alice = Crypt::PK::DH-&gt;new();
 $alice-&gt;generate_key('ike2048');
 my $bob = Crypt::PK::DH-&gt;new();
 $bob-&gt;generate_key($alice-&gt;params2hash);
 my $alice_public = $alice-&gt;export_key('public');
 my $bob_public = $bob-&gt;export_key('public');
 my $alice_shared = $alice-&gt;shared_secret(Crypt::PK::DH-&gt;new(\$bob_public));
 my $bob_shared = $bob-&gt;shared_secret(Crypt::PK::DH-&gt;new(\$alice_public));
 #Key generation
 my $pk = Crypt::PK::DH-&gt;new();
 $pk-&gt;generate_key(256);
 my $private = $pk-&gt;export_key('private');
 my $public = $pk-&gt;export_key('public');
 #or use a named IKE group
 my $pk = Crypt::PK::DH-&gt;new();
 $pk-&gt;generate_key('ike2048');
 my $private = $pk-&gt;export_key('private');
 my $public = $pk-&gt;export_key('public');
 #or provide explicit parameters
 my $pk = Crypt::PK::DH-&gt;new();
 $pk-&gt;generate_key({ p =&gt; $p, g =&gt; $g });
 my $private = $pk-&gt;export_key('private');
 my $public = $pk-&gt;export_key('public');</code></pre><h2>DESCRIPTION</h2>
<p>Provides Diffie-Hellman key agreement. Use it to generate a DH private/public key pair and to derive a shared secret from your private key and the peer's public key.</p>
<p>Parameters can come from libtomcrypt's built-in groups, the named IKE groups, an explicit &quot;{ p =&gt; ..., g =&gt; ... }&quot; hash, or a PEM/DER buffer that contains DH parameters.</p>
<p>Legacy function-style wrappers still exist in code for backwards compatibility, but they are intentionally undocumented.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $pk = Crypt::PK::DH-&gt;new();
  $pk-&gt;generate_key('ike2048');
  my $public_blob = $pk-&gt;export_key('public');
  my $pub = Crypt::PK::DH-&gt;new(\$public_blob);
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Uses the bundled &quot;chacha20&quot; PRNG via libtomcrypt's &quot;rng_make_prng&quot;. Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key($groupsize);
 ### $groupsize (in bytes) corresponds to DH parameters (p, g) predefined by libtomcrypt
 # 96   =&gt;  DH-768
 # 128  =&gt;  DH-1024
 # 192  =&gt;  DH-1536
 # 256  =&gt;  DH-2048
 # 384  =&gt;  DH-3072
 # 512  =&gt;  DH-4096
 # 768  =&gt;  DH-6144
 # 1024 =&gt;  DH-8192
</pre>
<p>The following variants are available since CryptX-0.032</p>

<pre> $pk-&gt;generate_key($groupname)
 ### $groupname selects a named IKE/MODP group from RFC 7296 and RFC 3526.
 ### The number suffix is the bit size of the prime (p).
 # 'ike768'  =&gt;  768-bit MODP (IKE Group 1  - RFC 2409)  -- NOT recommended
 # 'ike1024' =&gt; 1024-bit MODP (IKE Group 2  - RFC 2409)  -- NOT recommended
 # 'ike1536' =&gt; 1536-bit MODP (IKE Group 5  - RFC 3526)
 # 'ike2048' =&gt; 2048-bit MODP (IKE Group 14 - RFC 3526)  -- minimum recommended
 # 'ike3072' =&gt; 3072-bit MODP (IKE Group 15 - RFC 3526)
 # 'ike4096' =&gt; 4096-bit MODP (IKE Group 16 - RFC 3526)
 # 'ike6144' =&gt; 6144-bit MODP (IKE Group 17 - RFC 3526)
 # 'ike8192' =&gt; 8192-bit MODP (IKE Group 18 - RFC 3526)
 $pk-&gt;generate_key($param_hash)
 # $param_hash is { g =&gt; $g, p =&gt; $p }
 # where $g is the generator (base) in a hex string and $p is the prime in a hex string
 # practical current limit: custom p/g values must fit into the current XS buffers
 # (roughly up to the built-in 8192-bit group sizes)
 $pk-&gt;generate_key(\$dh_param)
 # $dh_param is the content of DER or PEM file with DH parameters
 # e.g. openssl dhparam 2048
</pre> <h3>import_key</h3>
<p>Loads private or public key (exported by &quot;export_key&quot;).</p>

<pre>  my $source = Crypt::PK::DH-&gt;new();
  $source-&gt;generate_key('ike2048');
  my $public_blob = $source-&gt;export_key('public');
  my $pub = Crypt::PK::DH-&gt;new();
  $pub-&gt;import_key(\$public_blob);
</pre>
<p>The same method also accepts a filename instead of &quot;\$public_blob&quot;.</p> <h3>import_key_raw</h3>
<p><i>Since: CryptX-0.032</i></p>

<pre>  $pk-&gt;import_key_raw($raw_bytes, $type, $params)
  # $raw_bytes .. [binary string] raw key data
  # $type ....... [string] 'private' or 'public'
  # $params ..... [string | hashref] group name (e.g. 'ike2048') or { g =&gt; $g, p =&gt; $p } with hex strings
</pre> <h3>export_key</h3>
<p><b>BEWARE:</b> DH key format change - since v0.049 it is compatible with libtomcrypt 1.18.</p>

<pre> my $private = $pk-&gt;export_key('private');
 #or
 my $public = $pk-&gt;export_key('public');
</pre> <h3>export_key_raw</h3>
<p><i>Since: CryptX-0.032</i></p>
<p>Returns the raw key as a binary string.</p>

<pre> $raw_bytes = $dh-&gt;export_key_raw('public')
 #or
 $raw_bytes = $dh-&gt;export_key_raw('private')
</pre> <h3>shared_secret</h3>
<p>Returns the shared secret as a binary string (raw bytes).</p>

<pre> my $alice = Crypt::PK::DH-&gt;new();
 $alice-&gt;generate_key('ike2048');
 my $bob = Crypt::PK::DH-&gt;new();
 $bob-&gt;generate_key($alice-&gt;params2hash);
 my $alice_public = $alice-&gt;export_key('public');
 my $bob_public = $bob-&gt;export_key('public');
 my $alice_shared = $alice-&gt;shared_secret(Crypt::PK::DH-&gt;new(\$bob_public));
 my $bob_shared = $bob-&gt;shared_secret(Crypt::PK::DH-&gt;new(\$alice_public));
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
 # 1 .. private key loaded
 # 0 .. public key loaded
 # undef .. no key loaded
</pre> <h3>size</h3>
<pre> my $size = $pk-&gt;size;
 # returns key size in bytes or undef if no key loaded
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
 # returns hash like this (or undef if no key loaded):
 {
   type =&gt; 0,   # integer: 1 .. private, 0 .. public
   size =&gt; 256, # integer: key size in bytes
   x =&gt; &quot;FBC1062F73B9A17BB8473A2F5A074911FA7F20D28FB...&quot;, #private key
   y =&gt; &quot;AB9AAA40774D3CD476B52F82E7EE2D8A8D40CD88BF4...&quot;, #public key
   g =&gt; &quot;2&quot;, # generator/base
   p =&gt; &quot;FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80D...&quot;, # prime
 }
</pre> <h3>params2hash</h3>
<p><i>Since: CryptX-0.032</i></p>

<pre> my $params = $pk-&gt;params2hash;
 # returns hash like this (or undef if no key loaded):
 {
   g =&gt; &quot;2&quot;, # generator/base
   p =&gt; &quot;FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80D...&quot;, # prime
 }
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange&gt;</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc3526&gt;</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc7296&gt;</li>
</ul>
