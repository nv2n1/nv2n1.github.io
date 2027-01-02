---
title: "Crypt::Eksblowfish::Subkeyed(3)"
name: "crypt-eksblowfish-subkeyed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-eksblowfish-subkeyed/"
description: "Crypt::Eksblowfish::Subkeyed – Blowfish/Eksblowfish with access to subkeys"
---

<p>Crypt::Eksblowfish::Subkeyed – Blowfish/Eksblowfish with access to subkeys</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::Eksblowfish::Subkeyed;
        $block_size = Crypt::Eksblowfish::Subkeyed-&gt;blocksize;
        $cipher = Crypt::Eksblowfish::Subkeyed
                        -&gt;new_from_subkeys(\@p_array, \@s_boxes);
        $cipher = Crypt::Eksblowfish::Subkeyed-&gt;new_initial;
        $block_size = $cipher-&gt;blocksize;
        $ciphertext = $cipher-&gt;encrypt($plaintext);
        $plaintext = $cipher-&gt;decrypt($ciphertext);
        $p_array = $cipher-&gt;p_array;
        $s_boxes = $cipher-&gt;s_boxes;
        if($cipher-&gt;is_weak) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a keyed instance of the Blowfish or Eksblowfish block cipher, ready to encrypt and decrypt. Normally this class will not be used directly, but through subclasses such as Crypt::Eksblowfish.</p>
<p>Eksblowfish is a variant of the Blowfish cipher with a modified key setup algorithm. This class doesn't implement either form of key setup, but only provides the actual encryption and decryption parts of the ciphers. This part is shared between Blowfish and Eksblowfish, and also any other cipher that uses the core of Blowfish but supplies its own key setup. This class has &quot;Eksblowfish&quot; in its name rather than &quot;Blowfish&quot; merely due to the historical accident that it is derived from the encryption engine that was used to implement Eksblowfish.</p>
<p>The key setup phase of a block cipher, also known as the &quot;key schedule&quot;, produces a set of &quot;subkeys&quot;, which are somewhat like ordinary cryptographic keys (which are the input to the key setup algorithm) but are much larger. In some block ciphers the subkeys also have special interrelationships. In Blowfish the subkeys consist of a &quot;P-array&quot; of 18 32-bit entries (one per encryption round plus two more) and four &quot;S-boxes&quot; (&quot;S&quot; is for &quot;substitution&quot;) each of which consists of 256 32-bit entries. There is no special relationship between the values of the subkeys.</p>
<p>Methods in this class allow a cipher object to be constructed from a full set of subkeys, and for the subkeys to be extracted from a cipher object. Normal users don't need to do either of these things. It's mainly useful when devising a new key schedule to stick onto the Blowfish core, or when performing cryptanalysis of the cipher algorithm.</p>
<p>Generating subkeys directly by a strong random process, rather than by expansion of a smaller random key, is an expensive and slightly bizarre way to get greater cryptographic strength from a cipher algorithm. It eliminates attacks on the key schedule, and yields the full strength of the core algorithm. However, this is always a lot less strength than the amount of subkey material, whereas a normal key schedule is designed to yield strength equal to the length of the (much shorter) key. Also, any non-randomness in the source of the subkey material is likely to lead to a cryptographic weakness, whereas a key schedule conceals any non-randomness in the choice of the key.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>Crypt::Eksblowfish::Subkeyed-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Eksblowfish block size of 8 octets. This method may be called on either the class or an instance.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Crypt::Eksblowfish::Subkeyed-&gt;new_from_subkeys(ROUND_KEYS, SBOXES)</dt> 
<dd>Creates a new Blowfish cipher object encapsulating the supplied subkeys. ROUND_KEYS must be a reference to an array of 18 32-bit integers. SBOXES must be a reference to an array of four references to 256-element arrays of 32-bit integers. These subkeys are used in the standard order for Blowfish.</dd> 
<dt>Crypt::Eksblowfish::Subkeyed-&gt;new_initial</dt> 
<dd>The standard Blowfish key schedule is an iterative process, which uses the cipher algorithm to progressively replace subkeys, thus mutating the cipher for subsequent iterations of keying. The Eksblowfish key schedule works similarly, but with a lot more iterations. In both cases, the key setup algorithm begins with a standard set of subkeys, consisting of the initial bits of the fractional part of pi. This constructor creates and returns a Blowfish block cipher object with that standard initial set of subkeys. This is probably useful only to designers of novel key schedules.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$cipher-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Eksblowfish block size of 8 octets. This method may be called on either the class or an instance.</dd> 
<dt>$cipher-&gt;encrypt(PLAINTEXT)</dt> 
<dd>PLAINTEXT must be exactly eight octets. The block is encrypted, and the ciphertext is returned.</dd> 
<dt>$cipher-&gt;decrypt(CIPHERTEXT)</dt> 
<dd>CIPHERTEXT must be exactly eight octets. The block is decrypted, and the plaintext is returned.</dd> 
<dt>$cipher-&gt;p_array</dt> 
<dd>Returns a reference to an 18-element array containing the 32-bit round keys used in this cipher object.</dd> 
<dt>$cipher-&gt;s_boxes</dt> 
<dd>Returns a reference to a 4-element array containing the S-boxes used in this cipher object. Each S-box is a 256-element array of 32-bit entries.</dd> 
<dt>$cipher-&gt;is_weak</dt> 
<dd>Returns a truth value indicating whether this is a weak key. A key is considered weak if any S-box contains a pair of identical entries (in any positions). When Blowfish is used with such an S-box, certain cryptographic attacks are possible that are not possible against most keys. The current (as of 2007) cryptanalytic results on Blowfish do not include an actual break of the algorithm when weak keys are used, but if a break is ever developed then it is likely to be achieved for weak keys before it is achieved for the general case. <p>About one key in every 2^15 is weak (if the keys are randomly selected). Because of the complicated key schedule in standard Blowfish it is not possible to predict which keys will be weak without first performing the full key setup, which is why this is a method on the keyed cipher object. In some uses of Blowfish it may be desired to avoid weak keys; if so, check using this method and generate a new random key when a weak key is detected. Bruce Schneier, the designer of Blowfish, says it is probably not worth avoiding weak keys.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Crypt::Eksblowfish, Crypt::Eksblowfish::Blowfish, &lt;http://www.schneier.com/paper-blowfish-fse.html&gt;</p> <h2>AUTHOR</h2>
<p>Eksblowfish guts originally by Solar Designer (solar at openwall.com).</p>
<p>Modifications and Perl interface by Andrew Main (Zefram) &lt;zefram@fysh.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2009, 2010, 2011 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>The original Eksblowfish code (in the form of <b>crypt()</b>) from which this module is derived is in the public domain. It may be found at &lt;http://www.openwall.com/crypt/&gt;.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
