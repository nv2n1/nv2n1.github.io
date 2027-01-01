---
title: "Crypt::PBKDF2(3)"
name: "crypt-pbkdf2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pbkdf2/"
description: "Crypt::PBKDF2 – The PBKDF2 password hashing algorithm."
---

<p>Crypt::PBKDF2 – The PBKDF2 password hashing algorithm.</p> <h2>VERSION</h2>
<p>version 0.261630</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::PBKDF2;
    my $pbkdf2 = Crypt::PBKDF2-&gt;new(
        hash_class =&gt; 'HMACSHA2', # this is the default (HMAC-SHA256)
        iterations =&gt; 600000,     # so is this
        output_len =&gt; 32,         # and this
        salt_len =&gt; 4,            # and this.
    );
    my $hash = $pbkdf2-&gt;generate("s3kr1t_password");
    if ($pbkdf2-&gt;validate($hash, "s3kr1t_password")) {
        access_granted();
    }</code></pre><h2>DESCRIPTION</h2>
<p>PBKDF2 is a secure password hashing algorithm that uses the techniques of &quot;key strengthening&quot; to make the complexity of a brute-force attack arbitrarily high. PBKDF2 uses any other cryptographic hash or cipher (by convention, usually HMAC-SHA1, but &quot;Crypt::PBKDF2&quot; is fully pluggable), and allows for an arbitrary number of iterations of the hashing function, and a nearly unlimited output hash size (up to 2**32 - 1 times the size of the output of the backend hash). The hash is salted, as any password hash should be, and the salt may also be of arbitrary size.</p> <h2>ATTRIBUTES</h2> <h3>hash_class</h3>
<p><b>Type:</b> String, <b>Default:</b> HMACSHA2</p>
<p>The name of the default class that will provide PBKDF2's Pseudo-Random Function (the backend hash). If the value starts with a &quot;+&quot;, the &quot;+&quot; will be removed and the remainder will be taken as a fully-qualified package name. Otherwise, the value will be appended to &quot;Crypt::PBKDF2::Hash::&quot;.</p>
<p>The default class is &quot;HMACSHA2&quot;, which (with its own default &quot;sha_size&quot; of 256) provides HMAC-SHA256.</p> <h3>hash_args</h3>
<p><b>Type:</b> HashRef, <b>Default:</b> {}</p>
<p>Arguments to be passed to the &quot;hash_class&quot; constructor.</p> <h3>hasher</h3>
<p><b>Type:</b> Object (must fulfill role Crypt::PBKDF2::Hash), <b>Default:</b> None.</p>
<p>It is also possible to provide a hash object directly; in this case the &quot;hash_class&quot; and &quot;hash_args&quot; are ignored.</p> <h3>iterations</h3>
<p><b>Type:</b> Integer, <b>Default:</b> 600000.</p>
<p>The default number of iterations of the hashing function to use for the &quot;generate&quot; and &quot;PBKDF2&quot; methods.</p> <h3>output_len</h3>
<p><b>Type:</b> Integer.</p>
<p>The default size (in bytes, not bits) of the output hash. If a value isn't provided, the output size depends on the &quot;hash_class&quot; / &quot;hasher&quot; selected, and will equal the output size of the backend hash (e.g. 20 bytes for HMACSHA1).</p> <h3>salt_len</h3>
<p><b>Type:</b> Integer, <b>Default:</b> 4</p>
<p>The default salt length (in bytes) for the &quot;generate&quot; method.</p> <h3>encoding</h3>
<p><b>Type:</b> String (either &quot;crypt&quot; or &quot;ldap&quot;), <b>Default:</b> &quot;ldap&quot;</p>
<p>The hash format to generate. The &quot;ldap&quot; format is intended to be compatible with RFC2307, and looks like:</p>

<pre>    {X-PBKDF2}HMACSHA1:AAAD6A:8ODUPA==:1HSdSVVwlWSZhbPGO7GIZ4iUbrk=
</pre>
<p>While the &quot;crypt&quot; format is similar to the format used by the crypt() function, except with more structured information in the second (salt) field. It looks like:</p>

<pre>    $PBKDF2$HMACSHA1:1000:4q9OTg==$9Pb6bCRgnct/dga+4v4Lyv8x31s=
</pre>
<p>Versions of this module up to 0.110461 generated the &quot;crypt&quot; format, so set that if you want it. Current versions of this module will read either format, but the &quot;ldap&quot; format is preferred.</p> <h3>length_limit</h3>
<p><b>Type:</b> Integer</p>
<p>The maximum password length to allow, for generate and verify functions. Allowing passwords of unlimited length can allow a denial-of-service attack in which an attacker asks the server to validate very large passwords.</p>
<p>For compatibility this attribute is unset by default, but it is recommended to set it to a reasonably small value like 100 -- large enough that users aren't discouraged from having secure passwords, but small enough to limit the computation needed to validate any one password.</p> <h2>METHODS</h2> <h3>generate ($password, [$salt])</h3>
<p>Generates a hash for the given $password. If $salt is not provided, a random salt with length &quot;salt_len&quot; will be generated.</p>
<p>There are two output formats available, depending on the setting of the &quot;encoding&quot; attribute: &quot;ldap&quot; and &quot;crypt&quot;; see the documentation for &quot;encoding&quot; for more information.</p> <h3>validate ($hashed, $password)</h3>
<p>Validates whether the password $password matches the hash string $hashed. May throw an exception if the format of $hashed is invalid; otherwise, returns true or false. Accepts both formats that the &quot;generate&quot; method can produce.</p> <h3>PBKDF2 ($salt, $password)</h3>
<p>The raw PBKDF2 algorithm. Given the $salt and $password, returns the raw binary hash.</p> <h3>PBKDF2_base64 ($salt, $password)</h3>
<p>As the &quot;PBKDF2&quot; method, only the output is encoded with MIME::Base64.</p> <h3>PBKDF2_hex ($salt, $password)</h3>
<p>As the &quot;PBKDF2&quot; method, only the output is encoded in hexadecimal.</p> <h3>encode_string ($salt, $hash)</h3>
<p>Given a generated salt and hash, hash, generates output in the form generated by &quot;generate&quot; and accepted by &quot;validate&quot;. Unlikely to be of much use to anyone else.</p> <h3>decode_string ($hashed)</h3>
<p>Given a textual hash in the form generated by &quot;generate&quot;, decodes it and returns a HashRef containing:</p>
<ul> <li>&quot;algorithm&quot;: A string representing the hash algorithm used. See &quot;hasher_from_algorithm ($algo_str)&quot;.</li> <li>&quot;iterations&quot;: The number of iterations used.</li> <li>&quot;salt&quot;: The salt, in raw binary form.</li> <li>&quot;hash&quot;: The hash, in raw binary form.</li>
</ul>
<p>This method is mostly for internal use, but it has been left public as it may come in handy. If the input data is invalid, this method may throw an exception.</p> <h3>hasher_from_algorithm ($algo_str)</h3>
<p>Attempts to load and instantiate a &quot;Crypt::PBKDF2::Hash::*&quot; class based on an algorithm string as produced by &quot;encode_string&quot; / &quot;generate&quot;.</p> <h3>clone (%params)</h3>
<p>Create a new object like this one, but with %params changed.</p> <h2>SEE ALSO</h2>
<ul> <li><b>Wikipedia: PBKDF2</b>: &lt;http://en.wikipedia.org/wiki/PBKDF2&gt;</li> <li><b>RFC2898, PKCS#5 version 2.0</b>: &lt;http://tools.ietf.org/html/rfc2898&gt;</li> <li><b>RFC2307, Using LDAP as a Network Information Service</b>: &lt;http://tools.ietf.org/html/rfc2307&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Andrew Rodland &lt;andrew@cleverdomain.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Andrew Rodland.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
