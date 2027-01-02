---
title: "Crypt::SaltedHash(3)"
name: "crypt-saltedhash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-saltedhash/"
description: "Crypt::SaltedHash – Perl interface to functions that assist in working with salted hashes."
---

<p>Crypt::SaltedHash – Perl interface to functions that assist in working with salted hashes.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::SaltedHash;
        my $csh = Crypt::SaltedHash-&gt;new(algorithm =&gt; 'SHA-1');
        $csh-&gt;add('secret');
        my $salted = $csh-&gt;generate;
        my $valid = Crypt::SaltedHash-&gt;validate($salted, 'secret');</code></pre><h2>STATUS</h2>
<p>This module is deprecated.</p>
<p>This module has not had significant updates since 2006. There are newer modules that support more secure algorithms and hashing options, and are extensible, such as Crypt::Passphrase.</p>
<p>You can use the Crypt::Passphrase::SaltedHash validator to migrate to more secure algorithms.</p> <h2>DESCRIPTION</h2>
<p>The &quot;Crypt::SaltedHash&quot; module provides an object oriented interface to create salted (or seeded) hashes of clear text data. The original formalization of this concept comes from RFC-3112 and is extended by the use of different digital algorithms.</p> <h2>ABSTRACT</h2> <h3>Setting the data</h3>
<p>The process starts with 2 elements of data:</p>
<ul> <li>a clear text string (this could represent a password for instance).</li> <li>the salt, a random seed of data. This is the value used to augment a hash in order to ensure that 2 hashes of identical data yield different output.</li>
</ul>
<p>For the purposes of this abstract we will analyze the steps within code that perform the necessary actions to achieve the endresult hashes. Cryptographers call this hash a digest. We will not however go into an explanation of a one-way encryption scheme. Readers of this abstract are encouraged to get information on that subject by their own.</p>
<p>Theoretically, an implementation of a one-way function as an algorithm takes input, and provides output, that are both in binary form; realistically though digests are typically encoded and stored in a database or in a flat text or XML file. Take slappasswd5 for instance, it performs the exact functionality described above. We will use it as a black box compiled piece of code for our analysis.</p>
<p>In pseudocode we generate a salted hash as follows:</p>

<pre>    Get the source string and salt as separate binary objects
    Concatenate the 2 binary values
    Hash the concatenation into SaltedPasswordHash
    Base64Encode(concat(SaltedPasswordHash, Salt))
</pre>
<p>We take a clear text string and hash this into a binary object representing the hashed value of the clear text string plus the random salt. Then we have the Salt value, which are typically 4 bytes of purely random binary data represented as hexadecimal notation (Base16 as 8 bytes).</p>
<p>Using SHA-1 as the hashing algorithm, SaltedPasswordHash is of length 20 (bytes) in raw binary form (40 bytes if we look at it in hex). Salt is then 4 bytes in raw binary form. The SHA-1 algorithm generates a 160 bit hash string. Consider that 8 bits = 1 byte. So 160 bits = 20 bytes, which is exactly what the algorithm gives us.</p>
<p>The Base64 encoding of the binary result looks like:</p>

<pre>    {SSHA}B0O0XSYdsk7g9K229ZEr73Lid7HBD9DX
</pre>
<p>Take note here that the final output is a 32-byte string of data. The Base64 encoding process uses bit shifting, masking, and padding as per RFC-3548.</p>
<p>A couple of examples of salted hashes using on the same exact clear-text string:</p>

<pre>    slappasswd -s testing123
    {SSHA}72uhy5xc1AWOLwmNcXALHBSzp8xt4giL
    slappasswd -s testing123
    {SSHA}zmIAVaKMmTngrUi4UlS0dzYwVAbfBTl7
    slappasswd -s testing123
    {SSHA}Be3F12VVvBf9Sy6MSqpOgAdEj6JCZ+0f
    slappasswd -s testing123
    {SSHA}ncHs4XYmQKJqL+VuyNQzQjwRXfvu6noa
</pre>
<p>4 runs of slappasswd against the same clear text string each yielded unique endresult hashes. The random salt is generated silently and never made visible.</p> <h3>Extracting the data</h3>
<p>One of the keys to note is that the salt is dealt with twice in the process. It is used once for the actual application of randomness to the given clear text string, and then it is stored within the final output as purely Base64 encoded data. In order to perform an authentication query for instance, we must break apart the concatenation that was created for storage of the data. We accomplish this by splitting up the binary data we get after Base64 decoding the stored hash.</p>
<p>In pseudocode we would perform the extraction and verification operations as such:</p>

<pre>    Strip the hash identifier from the Digest
    Base64Decode(Digest, 20)
    Split Digest into 2 byte arrays, one for bytes 0 ï¿½ 20(pwhash), one for bytes 21 ï¿½ 32 (salt)
    Get the target string and salt as separate binary object
    Concatenate the 2 binary values
    SHA hash the concatenation into targetPasswordHash
    Compare targetPasswordHash with pwhash
    Return corresponding Boolean value
</pre>
<p>Our job is to split the original digest up into 2 distinct byte arrays, one of the left 20 (0 - 20 including the null terminator) bytes and the other for the rest of the data. The left 0 ï¿½ 20 bytes will represent the salted binary value we will use for a byte-by-byte data match against the new clear text presented for verification. The string presented for verification will have to be salted as well. The rest of the bytes (21 ï¿½ 32) represent the random salt which when decoded will show the exact hex characters that make up the once randomly generated seed.</p>
<p>We are now ready to verify some data. Let's start with the 4 hashes presented earlier. We will run them through our code to extract the random salt and then using that verify the clear text string hashed by slappasswd. First, let's do a verification test with an erroneous password; this should fail the matching test:</p>

<pre>    {SSHA}72uhy5xc1AWOLwmNcXALHBSzp8xt4giL Test123
    Hash extracted (in hex): ef6ba1cb9c5cd4058e2f098d71700b1c14b3a7cc
    Salt extracted (in hex): 6de2088b
    Hash length is: 20 Salt length is: 4
    Hash presented in hex: 256bc48def0ce04b0af90dfd2808c42588bf9542
    Hashes DON'T match: Test123
</pre>
<p>The match failure test was successful as expected. Now let's use known valid data through the same exact code:</p>

<pre>    {SSHA}72uhy5xc1AWOLwmNcXALHBSzp8xt4giL testing123
    Hash extracted (in hex): ef6ba1cb9c5cd4058e2f098d71700b1c14b3a7cc
    Salt extracted (in hex): 6de2088b
    Hash length is: 20 Salt length is: 4
    Hash presented in hex: ef6ba1cb9c5cd4058e2f098d71700b1c14b3a7cc
    Hashes match: testing123
</pre>
<p>The process used for salted passwords should now be clear. We see that salting hashed data does indeed add another layer of security to the clear text one-way hashing process. But we also see that salted hashes should also be protected just as if the data was in clear text form. Now that we have seen salted hashes actually work you should also realize that in code it is possible to extract salt values and use them for various purposes. Obviously the usage can be on either side of the colored hat line, but the data is there.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new( [%options] )</b></dt> 
<dd>Returns a new Crypt::SaltedHash object. Possible keys for <i>%options</i><i></i> are:</dd>
</dl> <ul> <li><i>algorithm</i>: It's also possible to use common string representations of the algorithm (e.g. &quot;sha256&quot;, &quot;SHA-384&quot;). If the argument is missing, SHA-1 will be used by default.</li> <li><i>salt</i>: You can specify your on salt. You can either specify it as a sequence of characters or as a hex encoded string of the form &quot;HEX{...}&quot;. If the argument is missing, a random seed is provided for you (recommended).</li> <li><i>salt_len</i>: By default, the module assumes a salt length of 4 bytes (or 8, if it is encoded in hex). If you choose a different length, you have to tell the <i>validate</i> function how long your seed was.</li>
</ul> 
<dl> 
<dt><b>add( </b><b>$data</b><b>, ... )</b></dt> 
<dd>Logically joins the arguments into a single string, and uses it to update the current digest state. For more details see Digest.</dd> 
<dt><b>clear()</b></dt> 
<dd>Resets the digest.</dd> 
<dt><b>salt_bin()</b></dt> 
<dd>Returns the salt in binary form.</dd> 
<dt><b>salt_hex()</b></dt> 
<dd>Returns the salt in hexadecimal form ('HEX{...}')</dd> 
<dt><b>generate()</b></dt> 
<dd>Generates the seeded hash. Uses the <i>clone</i>-method of Digest before actually performing the digest calculation, so adding more cleardata after a call of <i>generate</i> to an instance of <i>Crypt::SaltedHash</i> has the same effect as adding the data before the call of <i>generate</i>.</dd> 
<dt><b>validate( </b><b>$hasheddata</b><b>, </b><b>$cleardata</b><b>, [$salt_len] )</b></dt> 
<dd>Validates a hasheddata previously generated against cleardata. <i>$salt_len</i><i></i> defaults to 4 if not set. Returns 1 if the validation is successful, 0 otherwise.</dd> 
<dt><b>obj()</b></dt> 
<dd>Returns a handle to Digest object.</dd>
</dl> <h2>FUNCTIONS</h2>
<p><i>none yet.</i></p> <h2>SEE ALSO</h2>
<p>Digest, MIME::Base64</p> <h2>AUTHOR</h2>
<p>Sascha Kiefer, &lt;esskar@cpan.org&gt;</p>
<p>The current maintainer is Robert Rothenberg &lt;perl@rhizomnic.com&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<p>The author is particularly grateful to Andres Andreu for his article: Salted hashes demystified - A Primer (&lt;http://www.securitydocs.com/library/3439&gt;)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2006, 2010, 2013, 2026 Sascha Kiefer</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
