---
title: "Crypt::Eksblowfish(3)"
name: "crypt-eksblowfish"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-eksblowfish/"
description: "Crypt::Eksblowfish – the Eksblowfish block cipher"
---

<p>Crypt::Eksblowfish – the Eksblowfish block cipher</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::Eksblowfish;
        $block_size = Crypt::Eksblowfish-&gt;blocksize;
        $cipher = Crypt::Eksblowfish-&gt;new(8, $salt, $key);
        $block_size = $cipher-&gt;blocksize;
        $ciphertext = $cipher-&gt;encrypt($plaintext);
        $plaintext = $cipher-&gt;decrypt($ciphertext);
        $p_array = $cipher-&gt;p_array;
        $s_boxes = $cipher-&gt;s_boxes;
        if($cipher-&gt;is_weak) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this type encapsulates a keyed instance of the Eksblowfish block cipher, ready to encrypt and decrypt.</p>
<p>Eksblowfish is a variant of the Blowfish cipher, modified to make the key setup very expensive. (&quot;Eks&quot; stands for &quot;expensive key schedule&quot;.) This doesn't make it significantly cryptographically stronger, but is intended to hinder brute-force attacks. It also makes it unsuitable for any application requiring key agility. It was designed by Niels Provos and David Mazieres for password hashing in OpenBSD. See Crypt::Eksblowfish::Bcrypt for the hash algorithm. See Crypt::Eksblowfish::Blowfish for the unmodified Blowfish cipher.</p>
<p>Eksblowfish is a parameterised (family-keyed) cipher. It takes a cost parameter that controls how expensive the key scheduling is. It also takes a family key, known as the &quot;salt&quot;. Cost and salt parameters together define a cipher family. Within each family, a key determines an encryption function in the usual way. See Crypt::Eksblowfish::Family for a way to encapsulate an Eksblowfish cipher family.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>Crypt::Eksblowfish-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Eksblowfish block size of 8 octets. This method may be called on either the class or an instance.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Crypt::Eksblowfish-&gt;new(COST, SALT, KEY)</dt> 
<dd>Performs key setup on a new instance of the Eksblowfish algorithm, returning the keyed state. The KEY may be any length from 1 octet to 72 octets inclusive. The SALT is a family key, and must be exactly 16 octets. COST is an integer parameter controlling the expense of keying: the number of operations in key setup is proportional to 2^COST. All three parameters influence all the subkeys; changing any of them produces a different encryption function. <p>Due to the mandatory family-keying parameters (COST and SALT), this constructor does not match the interface expected by &quot;Crypt::CBC&quot; and similar crypto plumbing modules. To use Eksblowfish with them it is necessary to have an object that encapsulates a cipher family and provides a constructor that takes only a key argument. That facility is supplied by &quot;Crypt::Eksblowfish::Family&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$cipher-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Eksblowfish block size of 8 octets. This method may be called on either the class or an instance.</dd> 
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
<p>Crypt::Eksblowfish::Bcrypt, Crypt::Eksblowfish::Blowfish, Crypt::Eksblowfish::Family, Crypt::Eksblowfish::Subkeyed, &lt;http://www.usenix.org/events/usenix99/provos/provos_html/node4.html&gt;</p> <h2>AUTHOR</h2>
<p>Eksblowfish guts originally by Solar Designer (solar at openwall.com).</p>
<p>Modifications and Perl interface by Andrew Main (Zefram) &lt;zefram@fysh.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2009, 2010, 2011 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>The original Eksblowfish code (in the form of <b>crypt()</b>) from which this module is derived is in the public domain. It may be found at &lt;http://www.openwall.com/crypt/&gt;.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
