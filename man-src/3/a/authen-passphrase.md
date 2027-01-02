---
title: "Authen::Passphrase(3)"
name: "authen-passphrase"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase/"
description: "Authen::Passphrase – hashed passwords/passphrases as objects"
---

<p>Authen::Passphrase – hashed passwords/passphrases as objects</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase;
        $ppr = Authen::Passphrase-&gt;from_crypt($passwd);
        $ppr = Authen::Passphrase-&gt;from_rfc2307($userPassword);
        if($ppr-&gt;match($passphrase)) { ...
        $passphrase = $ppr-&gt;passphrase;
        $crypt = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p><b>THIS MODULE IS DEPRECATED</b>. For a module that's more extensible, and less held-back by legacy algorithms, you may want to use Crypt::Passphrase instead.</p>
<p>This is the base class for a system of objects that encapsulate passphrases. An object of this type is a passphrase recogniser: its job is to recognise whether an offered passphrase is the right one. For security, such passphrase recognisers usually do not themselves know the passphrase they are looking for; they can merely recognise it when they see it. There are many schemes in use to achieve this effect, and the intent of this class is to provide a consistent interface to them all, hiding the details.</p>
<p>The CPAN package Authen-Passphrase contains implementations of several specific passphrase schemes in addition to the base class. See the specific classes for notes on the security properties of each scheme. In new systems, if there is a choice of which passphrase algorithm to use, it is recommended to use Authen::Passphrase::SaltedDigest or Authen::Passphrase::BlowfishCrypt. Most other schemes are too weak for new applications, and should be used only for backward compatibility.</p> <h3>Side-channel cryptanalysis</h3>
<p>Both the Authen-Passphrase framework and most of the underlying cryptographic algorithm implementations are vulnerable to side-channel cryptanalytic attacks. However, the impact of this is quite limited.</p>
<p>Unlike the case of symmetric encryption, where a side-channel attack can extract the plaintext directly, the cryptographic operations involved in passphrase recognition don't directly process the correct passphrase. A sophisticated side-channel attack, applied when offering incorrect passphrases for checking, could potentially extract salt (from the operation of the hashing algorithm) and the target hash value (from the comparison of hash values). This would enable a cryptanalytic or brute-force attack on the passphrase recogniser to be performed offline. This is not a disaster; the very intent of storing only a hash of the correct passphrase is that leakage of these stored values doesn't compromise the passphrase.</p>
<p>In a typical usage scenario for this framework, the side-channel attacks that can be mounted are very restricted. If authenticating network users, typically an attacker has no access at all to power consumption, electromagnetic emanation, and other such side channels. The only side channel that is readily available is timing, and the precision of timing measurements is significantly blunted by the normal processes of network communication. For example, it would not normally be feasible to mount a timing attack against hash value comparison (to see how far through the values the first mismatch was).</p>
<p>Perl as a whole has not been built as a platform for side-channel-resistant cryptography, so hardening Authen-Passphrase and its underlying algorithms is not feasible. In any serious use of Perl for cryptography, including for authentication using Authen-Passphrase, an analysis should be made of the exposure to side-channel attacks, and if necessary efforts made to further blunt the timing channel.</p>
<p>One timing attack that is very obviously feasible over the network is to determine which of several passphrase hashing algorithms is being used. This can potentially distinguish between classes of user accounts, or distinguish between existing and non-existing user accounts when an attacker is guessing usernames. To obscure this information requires an extreme restriction of the timing channel, most likely by explicitly pausing to standardise the amount of time spent on authentication. This defence also rules out essentially all other timing attacks.</p> <h2>PASSPHRASE ENCODINGS</h2>
<p>Because hashed passphrases frequently need to be stored, various encodings of them have been devised. This class has constructors and methods to support these.</p> <h3>crypt encoding</h3>
<p>The Unix <b>crypt()</b> function, which performs passphrase hashing, returns hashes in a textual format intended to be stored in a text file. In particular, such hashes are stored in /etc/passwd (and now /etc/shadow) to control access to Unix user accounts. The same textual format has been adopted and extended by other passphrase-handling software such as password crackers.</p>
<p>For historical reasons, there are several different syntaxes used in this format. The original DES-based password scheme represents its hashes simply as a string of thirteen base 64 digits. An extended variant of this scheme uses nineteen base 64 digits, preceded by an &quot;<b>_</b>&quot; marker. A more general syntax was developed later, which starts the string with &quot;<b>$</b>&quot;, an alphanumeric scheme identifier, and another &quot;<b>$</b>&quot;.</p>
<p>In addition to actual passphrase hashes, the crypt format can also represent a couple of special cases. The empty string indicates that there is no access control; it is possible to login without giving a passphrase. Finally, any string that is not a possible output of <b>crypt()</b> may be used to prevent login completely; &quot;<b>*</b>&quot; is the usual choice, but other strings are used too.</p>
<p>crypt strings are intended to be used in text files that use colon and newline characters as delimiters. This module treats the crypt string syntax as being limited to ASCII graphic characters excluding colon.</p> <h3>RFC 2307 encoding</h3>
<p>RFC 2307 describes an encoding system for passphrase hashes, to be used in the &quot;<b>userPassword</b>&quot; attribute in LDAP databases. It encodes hashes as ASCII text, and supports several passphrase schemes in an extensible way by starting the encoding with an alphanumeric scheme identifier enclosed in braces. There are several standard scheme identifiers. The &quot;<b>{CRYPT}</b>&quot; scheme allows the use of any crypt encoding.</p>
<p>This module treats the RFC 2307 string syntax as being limited to ASCII graphic characters.</p>
<p>The RFC 2307 encoding is a good one, and is recommended for storage and exchange of passphrase hashes.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase-&gt;from_crypt(PASSWD)</dt> 
<dd>Returns a passphrase recogniser object matching the supplied crypt encoding. This constructor may only be called on the base class, not any subclass. <p>The specific passphrase recogniser class is loaded at runtime, so successfully loading &quot;Authen::Passphrase&quot; does not guarantee that it will be possible to use a specific type of passphrase recogniser. If necessary, check separately for presence and loadability of the recogniser class.</p> <p>Known scheme identifiers:</p> </dd>
</dl> <dl> 
<dt><b>$1</b><b>$</b></dt> 
<dd>A baroque passphrase scheme based on MD5, designed by Poul-Henning Kamp and originally implemented in FreeBSD. See Authen::Passphrase::MD5Crypt.</dd> 
<dt><b>$2</b><b>$</b></dt> 
 
<dt><b>$2a</b><b>$</b></dt> 
<dd>Two versions of a passphrase scheme based on Blowfish, designed by Niels Provos and David Mazieres for OpenBSD. See Authen::Passphrase::BlowfishCrypt.</dd> 
<dt><b>$3</b><b>$</b></dt> 
<dd>The NT-Hash scheme, which stores the MD4 hash of the passphrase expressed in Unicode. See Authen::Passphrase::NTHash.</dd> 
<dt><b>$IPB2</b><b>$</b></dt> 
<dd>Invision Power Board 2.x salted MD5</dd> 
<dt><b>$K4</b><b>$</b></dt> 
<dd>Kerberos AFS DES</dd> 
<dt><b>$LM</b><b>$</b></dt> 
<dd>Half of the Microsoft LAN Manager hash scheme. The two halves of a LAN Manager hash can be separated and manipulated independently; this represents such an isolated half. See Authen::Passphrase::LANManagerHalf.</dd> 
<dt><b>$NT</b><b>$</b></dt> 
<dd>The NT-Hash scheme, which stores the MD4 hash of the passphrase expressed in Unicode. See Authen::Passphrase::NTHash. <p>The <b>$3</b><b>$</b> identifier refers to the same hash algorithm, but has a slightly different textual format (an extra &quot;<b>$</b>&quot;).</p> </dd> 
<dt><b>$P</b><b>$</b></dt> 
<dd>Portable PHP password hash (phpass), based on MD5. See Authen::Passphrase::PHPass.</dd> 
<dt><b>$VMS1</b><b>$</b></dt> 
 
<dt><b>$VMS2</b><b>$</b></dt> 
 
<dt><b>$VMS3</b><b>$</b></dt> 
<dd>Three variants of the Purdy polynomial system used in VMS. See Authen::Passphrase::VMSPurdy.</dd> 
<dt><b>$af</b><b>$</b></dt> 
<dd>Kerberos v4 TGT</dd> 
<dt><b>$apr1</b><b>$</b></dt> 
<dd>A variant of the <b>$1</b><b>$</b> scheme, used by Apache.</dd> 
<dt><b>$krb5</b><b>$</b></dt> 
<dd>Kerberos v5 TGT</dd>
</dl> <p>The historical formats supported are:</p>
<dl> 
<dt>&quot;<i>bbbbbbbbbbbbb</i>&quot;</dt> 
<dd>(&quot;<i>b</i>&quot; represents a base 64 digit.) The original DES-based Unix password hash scheme. See Authen::Passphrase::DESCrypt.</dd> 
<dt>&quot;<b>_</b><i>bbbbbbbbbbbbbbbbbbb</i>&quot;</dt> 
<dd>(&quot;<i>b</i>&quot; represents a base 64 digit.) Extended DES-based passphrase hash scheme from BSDi. See Authen::Passphrase::DESCrypt.</dd> 
<dt>&quot;&quot;</dt> 
<dd>Accept any passphrase. See Authen::Passphrase::AcceptAll.</dd> 
<dt>&quot;<b>*</b>&quot;</dt> 
<dd>To handle historical practice, anything non-empty but shorter than 13 characters and not starting with &quot;<b>$</b>&quot; is treated as deliberately rejecting all passphrases. (See Authen::Passphrase::RejectAll.) Anything 13 characters or longer, or starting with &quot;<b>$</b>&quot;, that is not recognised as a hash is treated as an error.</dd>
</dl> <p>There are also two different passphrase schemes that use a crypt string consisting of 24 base 64 digits. One is named &quot;bigcrypt&quot; and appears in HP-UX, Digital Unix, and OSF/1 (see Authen::Passphrase::BigCrypt). The other is named &quot;crypt16&quot; and appears in Ultrix and Tru64 (see Authen::Passphrase::Crypt16). These schemes conflict. Neither of them is accepted as a crypt string by this constructor; such strings are regarded as invalid encodings.</p> <dl> 
<dt>Authen::Passphrase-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Returns a passphrase recogniser object matching the supplied RFC 2307 encoding. This constructor may only be called on the base class, not any subclass. <p>The specific passphrase recogniser class is loaded at runtime. See the note about this for the &quot;from_crypt&quot; constructor above.</p> <p>Known scheme identifiers:</p> </dd>
</dl> <dl> 
<dt><b>{CLEARTEXT}</b></dt> 
<dd>Passphrase stored in cleartext. See Authen::Passphrase::Clear.</dd> 
<dt><b>{CRYPT}</b></dt> 
<dd>The scheme identifier is followed by a crypt string.</dd> 
<dt><b>{CRYPT16}</b></dt> 
<dd>Used ambiguously by Exim, to refer to either crypt16 (see Authen::Passphrase::Crypt16) or bigcrypt (see Authen::Passphrase::BigCrypt) depending on compilation options. This is a bug, resulting from a confusion between the two algorithms. This module does not support any meaning for this scheme identifier.</dd> 
<dt><b>{K5KEY}</b></dt> 
<dd>Not a real passphrase scheme, but a placeholder to indicate that a Kerberos key stored separately should be checked against. No data follows the scheme identifier.</dd> 
<dt><b>{KERBEROS}</b></dt> 
<dd>Not a real passphrase scheme, but a placeholder to indicate that Kerberos should be invoked to check against a user's passphrase. The scheme identifier is followed by the user's username, in the form &quot;<i>name</i><b>@</b><i>realm</i>&quot;.</dd> 
<dt><b>{LANM}</b></dt> 
<dd>Synonym for <b>{LANMAN}</b>, used by CommuniGate Pro.</dd> 
<dt><b>{LANMAN}</b></dt> 
<dd>The Microsoft LAN Manager hash scheme. See Authen::Passphrase::LANManager.</dd> 
<dt><b>{MD4}</b></dt> 
<dd>The MD4 digest of the passphrase is stored. See Authen::Passphrase::SaltedDigest.</dd> 
<dt><b>{MD5}</b></dt> 
<dd>The MD5 digest of the passphrase is stored. See Authen::Passphrase::SaltedDigest.</dd> 
<dt><b>{MSNT}</b></dt> 
<dd>The NT-Hash scheme, which stores the MD4 hash of the passphrase expressed in Unicode. See Authen::Passphrase::NTHash.</dd> 
<dt><b>{NS-MTA-MD5}</b></dt> 
<dd>An MD5-based scheme used by Netscape Mail Server. See Authen::Passphrase::NetscapeMail.</dd> 
<dt><b>{RMD160}</b></dt> 
<dd>The RIPEMD-160 digest of the passphrase is stored. See Authen::Passphrase::SaltedDigest.</dd> 
<dt><b>{SASL}</b></dt> 
<dd>Not a real passphrase scheme, but a placeholder to indicate that SASL should be invoked to check against a user's passphrase. The scheme identifier is followed by the user's username.</dd> 
<dt><b>{SHA}</b></dt> 
<dd>The SHA-1 digest of the passphrase is stored. See Authen::Passphrase::SaltedDigest.</dd> 
<dt><b>{SMD5}</b></dt> 
<dd>The MD5 digest of the passphrase plus a salt is stored. See Authen::Passphrase::SaltedDigest.</dd> 
<dt><b>{SSHA}</b></dt> 
<dd>The SHA-1 digest of the passphrase plus a salt is stored. See Authen::Passphrase::SaltedDigest.</dd> 
<dt><b>{UNIX}</b></dt> 
<dd>Not a real passphrase scheme, but a placeholder to indicate that Unix mechanisms should be used to check against a Unix user's login passphrase. The scheme identifier is followed by the user's username.</dd> 
<dt><b>{WM-CRY}</b></dt> 
<dd>Synonym for <b>{CRYPT}</b>, used by CommuniGate Pro.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
<dd>Checks whether the supplied passphrase is correct. Returns a truth value. <p>The passphrase is expected to be octets, not characters.</p> </dd> 
<dt>$ppr-&gt;passphrase</dt> 
<dd>If a matching passphrase can be easily determined by the passphrase recogniser then this method will return it. This is only feasible for very weak passphrase schemes. The method &quot;die&quot;s if it is infeasible.</dd> 
<dt>$ppr-&gt;as_crypt</dt> 
<dd>Encodes the passphrase recogniser in crypt format and returns the encoded result. &quot;die&quot;s if the passphrase recogniser cannot be represented in this form.</dd> 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>Encodes the passphrase recogniser in RFC 2307 format and returns the encoded result. &quot;die&quot;s if the passphrase recogniser cannot be represented in this form.</dd>
</dl> <h2>SUBCLASSING</h2>
<p>This class is designed to be subclassed, and cannot be instantiated alone. Any subclass must implement the &quot;match&quot; method. That is the minimum required.</p>
<p>Subclasses should implement the &quot;as_crypt&quot; and &quot;as_rfc2307&quot; methods and the &quot;from_crypt&quot; and &quot;from_rfc2307&quot; constructors wherever appropriate, with the following exception. If a passphrase scheme has a crypt encoding but no native RFC 2307 encoding, so it can be RFC 2307 encoded only by using the &quot;<b>{CRYPT}</b>&quot; scheme, then &quot;as_rfc2307&quot; and &quot;from_rfc2307&quot; should <i>not</i> be implemented by the class. There is a default implementation of the &quot;as_rfc2307&quot; method that uses &quot;<b>{CRYPT}</b>&quot; and &quot;as_crypt&quot;, and a default implementation of the &quot;from_rfc2307&quot; method that recognises &quot;<b>{CRYPT}</b>&quot; and passes the embedded crypt string to the &quot;from_crypt&quot; constructor.</p>
<p>Implementation of the &quot;passphrase&quot; method is entirely optional. It should be attempted only for schemes that are so ludicrously weak as to allow passphrases to be cracked reliably in a short time. Dictionary attacks are not appropriate implementations.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types::Authen::Passphrase, <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), RFC 2307</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
