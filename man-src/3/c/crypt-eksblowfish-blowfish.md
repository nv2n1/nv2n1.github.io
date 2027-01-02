---
title: "Crypt::Eksblowfish::Blowfish(3)"
name: "crypt-eksblowfish-blowfish"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-eksblowfish-blowfish/"
description: "Crypt::Eksblowfish::Blowfish – Blowfish block cipher via Eksblowfish engine"
---

<p>Crypt::Eksblowfish::Blowfish – Blowfish block cipher via Eksblowfish engine</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::Eksblowfish::Blowfish;
        $block_size = Crypt::Eksblowfish::Blowfish-&gt;blocksize;
        $key_size = Crypt::Eksblowfish::Blowfish-&gt;keysize;
        $cipher = Crypt::Eksblowfish::Blowfish-&gt;new($key);
        $block_size = $cipher-&gt;blocksize;
        $ciphertext = $cipher-&gt;encrypt($plaintext);
        $plaintext = $cipher-&gt;decrypt($ciphertext);
        $p_array = $cipher-&gt;p_array;
        $s_boxes = $cipher-&gt;s_boxes;
        if($cipher-&gt;is_weak) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this type encapsulates a keyed instance of the Blowfish block cipher, ready to encrypt and decrypt.</p>
<p>Blowfish is a symmetric cipher algorithm designed by Bruce Schneier in 1993. It operates on 64-bit blocks, and takes a variable-length key from 32 bits (4 octets) to 448 bits (56 octets) in increments of 8 bits (1 octet).</p>
<p>This implementation of Blowfish uses an encryption engine that was originally implemented in order to support Eksblowfish, which is a variant of Blowfish modified to make keying particularly expensive. See Crypt::Eksblowfish for that variant; this class implements the original Blowfish.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>Crypt::Eksblowfish::Blowfish-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Blowfish block size of 8 octets. This method may be called on either the class or an instance.</dd> 
<dt>Crypt::Eksblowfish::Blowfish-&gt;keysize</dt> 
<dd>Returns 0, indicating that the key size is variable. This situation is handled specially by &quot;Crypt::CBC&quot;.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Crypt::Eksblowfish::Blowfish-&gt;new(KEY)</dt> 
<dd>Performs key setup on a new instance of the Blowfish algorithm, returning the keyed state. The KEY may be any length from 4 octets to 56 octets inclusive. <p>You may occasionally come across an alleged Blowfish key that is outside this length range, and so is rejected by this constructor. Blowfish can internally process a key of any octet length up to 72 octets, and some implementations don't enforce the official length restrictions. If it is necessary for compatibility, a key of out-of-range length can be processed by Crypt::Eksblowfish::Uklblowfish.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$cipher-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Blowfish block size of 8 octets. This method may be called on either the class or an instance.</dd> 
<dt>$cipher-&gt;encrypt(PLAINTEXT)</dt> 
<dd>PLAINTEXT must be exactly eight octets. The block is encrypted, and the ciphertext is returned.</dd> 
<dt>$cipher-&gt;decrypt(CIPHERTEXT)</dt> 
<dd>CIPHERTEXT must be exactly eight octets. The block is decrypted, and the plaintext is returned.</dd> 
<dt>$cipher-&gt;p_array</dt> 
 
<dt>$cipher-&gt;s_boxes</dt> 
<dd>These methods extract the subkeys from the keyed cipher. This is not required in ordinary operation. See the superclass Crypt::Eksblowfish::Subkeyed for details.</dd> 
<dt>$cipher-&gt;is_weak</dt> 
<dd>This method checks whether the cipher has been keyed with a weak key. It may be desired to avoid using weak keys. See the superclass Crypt::Eksblowfish::Subkeyed for details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Crypt::Eksblowfish, Crypt::Eksblowfish::Subkeyed, Crypt::Eksblowfish::Uklblowfish, &lt;http://www.schneier.com/blowfish.html&gt;</p> <h2>AUTHOR</h2>
<p>Eksblowfish guts originally by Solar Designer (solar at openwall.com).</p>
<p>Modifications and Perl interface by Andrew Main (Zefram) &lt;zefram@fysh.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2009, 2010, 2011 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>The original Eksblowfish code (in the form of <b>crypt()</b>) from which this module is derived is in the public domain. It may be found at &lt;http://www.openwall.com/crypt/&gt;.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
