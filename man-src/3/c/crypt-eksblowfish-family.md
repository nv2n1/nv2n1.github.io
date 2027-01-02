---
title: "Crypt::Eksblowfish::Family(3)"
name: "crypt-eksblowfish-family"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-eksblowfish-family/"
description: "Crypt::Eksblowfish::Family – Eksblowfish cipher family"
---

<p>Crypt::Eksblowfish::Family – Eksblowfish cipher family</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::Eksblowfish::Family;
        $family = Crypt::Eksblowfish::Family-&gt;new_family(8, $salt);
        $cost = $family-&gt;cost;
        $salt = $family-&gt;salt;
        $block_size = $family-&gt;blocksize;
        $key_size = $family-&gt;keysize;
        $cipher = $family-&gt;new($key);</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an Eksblowfish cipher family. It contains the family parameters (cost and salt), and if combined with a key it yields an encryption function. See Crypt::Eksblowfish for discussion of the Eksblowfish algorithm.</p>
<p>It is intended that an object of this class can be used in situations such as the &quot;-cipher&quot; parameter to &quot;Crypt::CBC&quot;. Normally that parameter is the name of a class, such as &quot;Crypt::Rijndael&quot;, where the class implements a block cipher algorithm. The class provides a &quot;new&quot; constructor that accepts a key. In the case of Eksblowfish, the key alone is not sufficient. An Eksblowfish family fills the role of block cipher algorithm. Therefore a family object is used in place of a class name, and it is the family object the provides the &quot;new&quot; constructor.</p> <h3>Crypt::CBC</h3>
<p>&quot;Crypt::CBC&quot; itself has a problem, with the result that this class can no longer be used with it in the manner originally intended.</p>
<p>When this class was originally designed, it worked with &quot;Crypt::CBC&quot; as described above: an object of this class would be accepted by &quot;Crypt::CBC&quot; as a cipher algorithm, and &quot;Crypt::CBC&quot; would happily supply it with a key and encrypt using the resulting cipher object. &quot;Crypt::CBC&quot; didn't realise it was dealing with a family object, however, and there was some risk that a future version might accidentally squash the object into a string, which would be no use. In the course of discussion about regularising the use of cipher family objects, the author of &quot;Crypt::CBC&quot; got hold of the wrong end of the stick, and ended up changing &quot;Crypt::CBC&quot; in a way that totally breaks this usage, rather than putting it on a secure footing.</p>
<p>The present behaviour of &quot;Crypt::CBC&quot; is that if an object (rather than a class name) is supplied as the &quot;-cipher&quot; parameter then it has a completely different meaning from usual. In this case, the object supplied is used as the keyed cipher, rather than as a cipher algorithm which must be given a key. This bypasses all of &quot;Crypt::CBC&quot;'s usual keying logic, which can hash and salt a passphrase to generate the key. It is arguably a useful feature, but it's a gross abuse of the &quot;-cipher&quot; parameter and a severe impediment to the use of family-keyed cipher algorithms.</p>
<p>This class now provides a workaround. For the benefit of &quot;Crypt::CBC&quot;, and any other crypto plumbing that requires a keyable cipher algorithm to look like a Perl class (rather than an object), a family object of this class can in fact be reified as a class of its own. See the method &quot;as_class&quot;.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Crypt::Eksblowfish::Family-&gt;new_family(COST, SALT)</dt> 
<dd>Creates and returns an object representing the Eksblowfish cipher family specified by the parameters. The SALT is a family key, and must be exactly 16 octets. COST is an integer parameter controlling the expense of keying: the number of operations in key setup is proportional to 2^COST.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$family-&gt;cost</dt> 
<dd>Extracts and returns the cost parameter.</dd> 
<dt>$family-&gt;salt</dt> 
<dd>Extracts and returns the salt parameter.</dd> 
<dt>$family-&gt;blocksize</dt> 
<dd>Returns 8, indicating the Eksblowfish block size of 8 octets.</dd> 
<dt>$family-&gt;keysize</dt> 
<dd>Returns 0, indicating that the key size is variable. This situation is handled specially by &quot;Crypt::CBC&quot;.</dd> 
<dt>$family-&gt;new(KEY)</dt> 
<dd>Performs key setup on a new instance of the Eksblowfish algorithm, returning the keyed state. The KEY may be any length from 1 octet to 72 octets inclusive. The object returned is of class &quot;Crypt::Eksblowfish&quot;; see Crypt::Eksblowfish for the encryption and decryption methods. <p>Note that this method is called on a family object, not on the class &quot;Crypt::Eksblowfish::Family&quot;.</p> </dd> 
<dt>$family-&gt;encrypt</dt> 
<dd>This method nominally exists, to satisfy &quot;Crypt::CBC&quot;. It can't really be used: it doesn't make any sense.</dd> 
<dt>$family-&gt;as_class</dt> 
<dd>Generates and returns (the name of) a Perl class that behaves as a keyable cipher algorithm identical to this Eksblowfish cipher family. The same methods that can be called as instance methods on $family can be called as class methods on the generated class. <p>You should prefer to use the family object directly wherever you can. Aside from being a silly indirection, the classes generated by this method cannot be garbage-collected. This method exists only to cater to &quot;Crypt::CBC&quot;, which requires a keyable cipher algorithm to look like a Perl class, and won't operate correctly on one that looks like an object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Crypt::CBC, Crypt::Eksblowfish</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2009, 2010, 2011 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
