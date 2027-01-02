---
title: "Crypt::Argon2(3)"
name: "crypt-argon2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-argon2/"
description: "Crypt::Argon2 – Perl interface to the Argon2 key derivation functions"
---

<p>Crypt::Argon2 – Perl interface to the Argon2 key derivation functions</p> <h2>VERSION</h2>
<p>version 0.031</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::Argon2 qw/argon2id_pass argon2_verify/;
 sub add_pass {
   my ($user, $password) = @_;
   my $salt = get_random(16);
   my $encoded = argon2id_pass($password, $salt, 3, '32M', 1, 16);
   store_password($user, $encoded);
 }
 sub check_password {
   my ($user, $password) = @_;
   my $encoded = fetch_encoded($user);
   return argon2_verify($encoded, $password);
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Argon2 key derivation function, which is suitable to convert any password into a cryptographic key. This is most often used to for secure storage of passwords but can also be used to derive a encryption key from a password. It offers variable time and memory costs as well as output size.</p>
<p>To find appropriate parameters, the bundled program &quot;argon2-calibrate&quot; can be used.</p> <h2>FUNCTIONS</h2> <h3>argon2_pass($type, $password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3>
<p>This function processes the $password with the given $salt and parameters. It encodes the resulting tag and the parameters as a password string (e.g. &quot;$argon2id$v=19$m=65536,t=2,p=1$c29tZXNhbHQ$wWKIMhR9lyDFvRz9YTZweHKfbftvj+qf+YFY4NeBbtA&quot;).</p>
<ul> <li>$type <p>The argon2 type that is used. This must be one of 'argon2id', 'argon2i' or 'argon2d'.</p> </li> <li>$password <p>This is the password that is to be turned into a cryptographic key.</p> </li> <li>$salt <p>This is the salt that is used. It must be long enough to be unique.</p> </li> <li>$t_cost <p>This is the time-cost factor, typically a small integer that can be derived as explained above.</p> </li> <li>$m_factor <p>This is the memory costs factor. This must be given as a integer followed by an order of magnitude (&quot;k&quot;, &quot;M&quot; or &quot;G&quot; for kilobytes, megabytes or gigabytes respectively), e.g. '64M'.</p> </li> <li>$parallelism <p>This is the number of threads that are used in computing it.</p> </li> <li>$tag_size <p>This is the size of the raw result in bytes. Typical values are 16 or 32.</p> </li>
</ul> <h3>argon2_verify($encoded, $password)</h3>
<p>This verifies that the $password matches $encoded. All parameters and the tag value are extracted from $encoded, so no further arguments are necessary.</p> <h3>argon2_raw($type, $password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3>
<p>This function processes the $password with the given $salt and parameters much like &quot;argon2_pass&quot;, but returns the binary tag instead of a formatted string.</p> <h3>argon2id_pass($password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3> <h3>argon2i_pass($password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3> <h3>argon2d_pass($password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3>
<p>This function processes the $password much like &quot;argon2_pass&quot; does, but the $type argument is set like the function name.</p> <h3>argon2id_verify($encoded, $password)</h3> <h3>argon2i_verify($encoded, $password)</h3> <h3>argon2d_verify($encoded, $password)</h3>
<p>This verifies that the $password matches $encoded and the given type. All parameters and the tag value are extracted from $encoded, so no further arguments are necessary.</p> <h3>argon2id_raw($password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3> <h3>argon2i_raw($password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3> <h3>argon2d_raw($password, $salt, $t_cost, $m_factor, $parallelism, $tag_size)</h3>
<p>This function processes the $password much like &quot;argon2_raw&quot; does, but the $type argument is set like the function name.</p> <h3>argon2_needs_rehash($encoded, $type, $t_cost, $m_cost, $parallelism, $output_length, $salt_length)</h3>
<p>This function checks if a password-encoded string needs a rehash. It will return true if the $type (valid values are &quot;argon2i&quot;, &quot;argon2id&quot; or &quot;argon2d&quot;), $t_cost, $m_cost, $parallelism, $output_length or $salt_length arguments mismatches any of the parameters of the password-encoded hash.</p> <h3>argon2_types</h3>
<p>This returns all supported argon2 subtypes. Currently that's 'argon2id', 'argon2i' and 'argon2d'.</p> <h3>argon2_implementation</h3>
<p>This returns the implementation that is used. Possible values include &quot;avx512&quot;, &quot;avx2&quot;, &quot;sse3&quot;, and &quot;reference&quot;.</p> <h3>ACKNOWLEDGEMENTS</h3>
<p>This module is based on the reference implementation as can be found at &lt;https://github.com/P-H-C/phc-winner-argon2&gt;.</p> <h3>SEE ALSO</h3>
<p>You will also need a good source of randomness to generate good salts. Some possible solutions include:</p>
<ul> <li>Net::SSLeay <p>Its RAND_bytes function is OpenSSL's pseudo-randomness source.</p> </li> <li>Crypt::URandom <p>A minimalistic abstraction around OS-provided non-blocking (pseudo-)randomness.</p> </li> <li>&quot;/dev/random&quot; / &quot;/dev/urandom&quot; <p>A Linux/BSD specific pseudo-file that will allow you to read random bytes.</p> </li>
</ul>
<p>Implementations of other similar algorithms include:</p>
<ul> <li>Crypt::Bcrypt <p>An implementation of bcrypt, a battle-tested algorithm that tries to be CPU but not particularly memory intensive.</p> </li> <li>Crypt::ScryptKDF <p>An implementation of scrypt, a older scheme that also tries to be memory hard.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Daniel Dinu, Dmitry Khovratovich, Jean-Philippe Aumasson, Samuel Neves, Thomas Pornin and Leon Timmermans.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
