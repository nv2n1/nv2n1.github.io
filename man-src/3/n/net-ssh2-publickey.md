---
title: "Net::SSH2::PublicKey(3)"
name: "net-ssh2-publickey"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh2-publickey/"
description: "Net::SSH2::PublicKey – SSH 2 public key object"
---

<p>Net::SSH2::PublicKey – SSH 2 public key object</p> <h2>DESCRIPTION</h2>
<pre>   *** WARNING: public key functionality in libssh2 is experimental
   *** and mostly abandoned. Don't expect anything on this module to
   *** work correctly.
</pre>
<p>A public key object is created by the Net::SSH2 &quot;public_key&quot; method.</p> <h2>METHODS</h2> <h3>add ( name, blob, overwrite flag, attributes... )</h3>
<p>Adds a new public key; attributes is a list of hashes with &quot;name&quot;, &quot;value&quot;, and &quot;mandatory&quot; keys; mandatory defaults to false and value to empty.</p> <h3>remove ( name, blob )</h3>
<p>Remove the given public key.</p> <h3>fetch</h3>
<p>Returns a list of public keys in array context (count in scalar context); each item is a hash with keys &quot;name&quot;, &quot;blob&quot;, and &quot;attr&quot;, with the latter being a hash with &quot;name&quot;, &quot;value&quot;, and &quot;mandatory&quot; keys.</p> <h2>SEE ALSO</h2>
<p>Net::SSH2.</p>
