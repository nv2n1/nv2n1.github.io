---
title: "Digest::MultiHash(3)"
name: "digest-multihash"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-multihash/"
description: "Digest::MultiHash – XOR based, variable width multiplexing of hashes (a generalized Digest::SV1)."
---

<p>Digest::MultiHash – XOR based, variable width multiplexing of hashes (a generalized Digest::SV1).</p> <h2>SYNOPSIS</h2>
<pre><code>        use Digest::MultiHash;
        my $d = Digest::Multihash-&gt;new(
                width =&gt; 16, # bytes
                hashs =&gt; ["SHA-512", "Whirlpool"], # see below for arbitrary arguments
        );
        $d-&gt;add($data);
        print $d-&gt;hexdigest;</code></pre><h2>DESCRIPTION</h2>
<p>This class inherits from Digest::base, and provides generalized digest multiplexing.</p>
<p>It will multiplex all calls to &quot;add&quot; to all of it's sub digest objects. Likewise, when the final digest is extracted the digests will be extracted and then XOR'd over eachother according to &quot;width&quot;.</p>
<p>&quot;width&quot; will default to the width of the first hash if unspecified.</p>
<p>&quot;hashes&quot; defaults to &quot;SHA-1&quot; for compatibility reasons.</p>
<p>This module is useful for generating keys from passphrases, by supplying the desired width and simply making sure there is enough data from the combined hashes.</p> <h2>METHODS</h2>
<p>See Digest for the complete API. This module inherits from Digest::base.</p>
<dl> 
<dt>new</dt> 
<dd>This methods accepts a hash reference or an even sized list of parameters named according to the methods.</dd> 
<dt>add</dt> 
 
<dt>digest</dt> 
<dd>Compute the hash by calling &quot;digest&quot; on all of the subhashes, splitting the result up into &quot;width&quot; sized chunk, and then XORing these together. <p>If the result is not aligned on &quot;width&quot; the result will not be truncated. The shorter string will still be XOR'd with the hash, even if this only affects part of the result.</p> <p>If there are not at least &quot;width&quot; bytes of data in the output of the combined hashes an error is thrown.</p> </dd> 
<dt>clone</dt> 
<dd>Clones the hash.</dd> 
<dt>hashes</dt> 
<dd>Get the array of hashes to use. Array values in this will be dereferenced before the call to &quot;new&quot; in Digest to allow passing of arbitrary arguments. Blessed objects (of any class) will be used verbatim. <p>The list of hashes cannot be changed after construction.</p> </dd> 
<dt>width</dt> 
<dd>Get/set the byte-width to use.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Digest, Digest::SV1, Digest::SHA1</p>
