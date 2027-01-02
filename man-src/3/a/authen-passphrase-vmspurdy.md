---
title: "Authen::Passphrase::VMSPurdy(3)"
name: "authen-passphrase-vmspurdy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-vmspurdy/"
description: "Authen::Passphrase::VMSPurdy – passphrases with the VMS Purdy polynomial system"
---

<p>Authen::Passphrase::VMSPurdy – passphrases with the VMS Purdy polynomial system</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::VMSPurdy;
        $ppr = Authen::Passphrase::VMSPurdy-&gt;new(
                        username =&gt; "jrandom", salt =&gt; 25362,
                        hash_hex =&gt; "832a0c270179584a");
        $ppr = Authen::Passphrase::VMSPurdy-&gt;new(
                        username =&gt; "jrandom", salt_random =&gt; 1,
                        passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::VMSPurdy-&gt;from_crypt(
                '$VMS3$1263832A0C270179584AJRANDOM');
        $ppr = Authen::Passphrase::VMSPurdy-&gt;from_rfc2307(
                '{CRYPT}$VMS3$1263832A0C270179584AJRANDOM');
        $algorithm = $ppr-&gt;algorithm;
        $username = $ppr-&gt;username;
        $salt = $ppr-&gt;salt;
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using one of the Purdy polynomial hash functions used in VMS. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The core of the Purdy polynomial hashing algorithm transforms one 64-bit number into another 64-bit number. It was developed by George B. Purdy, and described in the paper &quot;A High Security Log-in Procedure&quot; which can be found at &lt;http://portal.acm.org/citation.cfm?id=361089&amp;dl=GUIDE&amp;coll=ACM&amp;CFID=15151515&amp;CFTOKEN=6184618&gt;.</p>
<p>For practical use in passphrase hashing, the Purdy polynomial must be augmented by a procedure to turn a variable-length passphrase into the initial 64-bit number to be hashed. In VMS this pre-hashing phase also incorporates the username of the account to which access is being controlled, in order to prevent identical passphrases yielding identical hashes. This is a form of salting. Another salt parameter, a 16-bit integer, is also included, this one going under the name &quot;salt&quot;.</p>
<p>There are three variants of the pre-hashing algorithm. The original version, known as &quot;<b>PURDY</b>&quot; and used during field testing of VMS 2.0, truncates or space-pads the username to a fixed length. The second version, known as &quot;<b>PURDY_V</b>&quot; and used from VMS 2.0 up to (but not including) VMS 5.4, properly handles the variable-length nature of the username. The third version, known as &quot;<b>PURDY_S</b>&quot; and used from VMS 5.4 onwards, performs some extra bit rotations to avoid aliasing problems when pre-hashing long strings. All three versions are supported by this module.</p>
<p>VMS heavily restricts the composition of both usernames and passphrases. They may only contain alphanumerics, &quot;<b>$</b>&quot;, and &quot;<b>_</b>&quot;. Case is insignificant. Usernames must be between 1 and 31 characters long, and passphrases must be between 1 and 32 characters long. This module enforces these rules. An invalid passphrase is never accepted as matching.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::VMSPurdy-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the VMS Purdy polynomial algorithm family. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>algorithm</b></dt> 
<dd>A string indicating which variant of the algorithm is to be used. Valid values are &quot;<b>PURDY</b>&quot; (the original), &quot;<b>PURDY_V</b>&quot; (modified to use full length of the username), and &quot;<b>PURDY_S</b>&quot; (extra rotations to avoid aliasing when processing long strings). Default &quot;<b>PURDY_S</b>&quot;.</dd> 
<dt><b>username</b></dt> 
<dd>A string to be used as the `username' salt parameter. It is limited to VMS username syntax.</dd> 
<dt><b>salt</b></dt> 
<dd>The salt, as an integer in the range [0, 65536).</dd> 
<dt><b>salt_hex</b></dt> 
<dd>The salt, as a string of four hexadecimal digits. The first two digits must give the least-significant byte and the last two give the most-significant byte, with most-significant nybble first within each byte.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute is ignored.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of eight bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 16 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted. It is limited to VMS passphrase syntax.</dd>
</dl> <p>The username and salt must be given, and either the hash or the passphrase.</p> <dl> 
<dt>Authen::Passphrase::VMSPurdy-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new passphrase recogniser object using the VMS Purdy polynomial algorithm family, from a crypt string. The string must consist of an algorithm identifier, the salt in hexadecimal, the hash in hexadecimal, then the username. The salt must be given as four hexadecimal digits, the first two giving the least-significant byte and the last two giving the most-significant byte, with most-significant nybble first within each byte. The algorithm identifier must be &quot;<b>$VMS1</b><b>$</b>&quot; for &quot;<b>PURDY</b>&quot;, &quot;<b></b><b>$VMS2</b><b>$</b>&quot; for &quot;<b>PURDY_V</b>&quot;, or &quot;<b></b><b>$VMS3</b><b>$</b>&quot; for &quot;<b>PURDY_S</b>&quot;. The whole crypt string must be uppercase.</dd> 
<dt>Authen::Passphrase::VMSPurdy-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new passphrase recogniser object using the VMS Purdy polynomial algorithm family, from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;algorithm</dt> 
<dd>Returns the algorithm variant identifier string. It may be &quot;<b>PURDY</b>&quot; (the original), &quot;<b>PURDY_V</b>&quot; (modified to use full length of the username), and &quot;<b>PURDY_S</b>&quot; (extra rotations to avoid aliasing when processing long strings).</dd> 
<dt>$ppr-&gt;username</dt> 
<dd>Returns the username string. All alphabetic characters in it are uppercase, which is the canonical form.</dd> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, as an integer.</dd> 
<dt>$ppr-&gt;salt_hex</dt> 
<dd>Returns the salt, as a string of four hexadecimal digits. The first two digits give the least-significant byte and the last two give the most-significant byte, with most-significant nybble first within each byte.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of eight bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 16 uppercase hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::DecHpwd, Authen::Passphrase</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
