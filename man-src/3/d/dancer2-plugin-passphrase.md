---
title: "Dancer2::Plugin::Passphrase(3)"
name: "dancer2-plugin-passphrase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-plugin-passphrase/"
description: "Dancer2::Plugin::Passphrase – Passphrases and Passwords as objects for Dancer2"
---

<p>Dancer2::Plugin::Passphrase – Passphrases and Passwords as objects for Dancer2</p> <h2>DEPRECATION WARNING</h2>
<p><b>NOTE:</b> This module is DEPRECATED, and it is advised that you switch to Dancer2::Plugin::CryptPassphrase if possible.</p> <h2>SYNOPSIS</h2>
<p>This plugin manages the hashing of passwords for Dancer2 apps, allowing developers to follow cryptography best practices without having to become a cryptography expert.</p><p>It uses the bcrypt algorithm as the default, while also supporting any hashing function provided by Digest.</p><h2>USAGE</h2>
<pre>    package MyWebService;
    use Dancer2;
    use Dancer2::Plugin::Passphrase;
    post '/login' =&gt; sub {
        my $phrase = passphrase( param('my password') )-&gt;generate;
        # $phrase is now an object that contains RFC 2307 representation
        # of the hashed passphrase, along with the salt, and other metadata
        
        # You should store $phrase-&gt;rfc2307() for use later
    };
    get '/protected' =&gt; sub {
        # Retrieve $stored_rfc_2307_string, like we created above.
        # IT MUST be a valid RFC 2307 string
        if ( passphrase( param('my password') )-&gt;matches( $stored_rfc_2307 ) ) {
            # Passphrase matches!
        }
    };
    get '/generate_new_password' =&gt; sub {
        return passphrase-&gt;generate_random;
    };
</pre> <h2>NOTE</h2>
<p>This package does no checking about how secure the password is, minimum length or anything, including a length of 0 being valid. You can add extra checks in your &quot;MyWebService&quot;.</p> <h2>AUTO STRINGIFICATION IS REMOVED</h2>
<p>You must use $phrase-&gt;<b>rfc2307()</b> to get a text string.</p> <h2>KEYWORDS</h2> <h3>passphrase</h3>
<p>Given a plaintext password, it returns a Dancer2::Plugin::Passphrase::Core object that you can generate a new hash from, or match against a stored hash.</p> <h2>MAIN METHODS</h2> <h3>generate</h3>
<p>Generates an RFC 2307 representation of the hashed passphrase that is suitable for storage in a database.</p>

<pre>    my $phrase = passphrase('my passphrase')-&gt;generate;
</pre>
<p>It returns a Dancer2::Plugin::Passphrase::Hashed object.</p>
<p>You should store &quot;$phrase-&gt;rfc_2307()&quot; in your database.</p>
<p>Accepts a hashref of options to specify what kind of hash should be generated. All options settable in the config file are valid.</p>
<p>If you specify only the algorithm, the default settings for that algorithm will be used.</p>
<p>A cryptographically random salt is used if salt is not defined. Only if you specify the empty string will an empty salt be used. This is not recommended, and should only be used to upgrade old insecure hashes.</p>

<pre>    my $phrase = passphrase('my password')-&gt;generate(
        {
            algorithm  =&gt; $algo_name,   # override algo from config
            $algo_name =&gt; {
                # override options for this algorithm
                $opt1 =&gt; $value1,
            },
        }
    );
</pre>
<p>So for Bcrypt this might be:</p>

<pre>    my $phrase = passphrase('my password')-&gt;generate(
        {
            algorithm =&gt; 'Bcrypt',
            Bcrypt   =&gt; {
                cost =&gt; 14,
            }
        }
    );
</pre> <h3>matches</h3>
<p>Matches a plaintext password against a stored hash. Returns 1 if the hash of the password matches the stored hash. Returns undef if they don't match or if there was an error Fail-Secure, rather than Fail-Safe.</p>

<pre>    passphrase('my password')-&gt;matches($stored_rfc_2307_string);
</pre>
<p>$stored_rfc_2307_string <b>MUST</b> be a valid RFC 2307 string, as created by <b>generate()</b></p>
<p>An RFC 2307 string is made up of a scheme identifier, followed by a base64 encoded string. The base64 encoded string should contain the password hash and the salt concatenated together - in that order.</p>

<pre>    '{'.$scheme.'}'.encode_base64($hash . $salt, '');
</pre>
<p>Where $scheme can be any of the following and their unsalted variants, which have the leading S removed. CRYPT will be Bcrypt.</p>

<pre>    SMD5 SSHA SSHA224 SSHA256 SSHA384 SSHA512 CRYPT
</pre>
<p>A complete RFC2307 string looks like this:</p>

<pre>    {SSHA}K3LAbIjRL5CpLzOlm3/HzS3qt/hUaGVTYWx0
</pre>
<p>This is the format created by <b>generate()</b></p> <h3>generate_random</h3>
<p>Generates and returns any number of cryptographically random characters from the url-safe base64 character set.</p>

<pre>    my $rand_pass = passphrase-&gt;generate_random;
</pre>
<p>The passwords generated are suitable for use as temporary passwords or one-time authentication tokens.</p>
<p>You can configure the length and the character set used by passing a hashref of options.</p>

<pre>    my $rand_pass = passphrase-&gt;generate_random({
        length  =&gt; 32,
        charset =&gt; ['a'..'z', 'A'..'Z'],
    });
</pre> <h2>ADDITIONAL METHODS</h2>
<p>The methods are only applicable once you have called &quot;generate&quot;</p>

<pre>    passphrase( 'my password' )-&gt;generate-&gt;rfc2307; # CORRECT
    passphrase( 'my password' )-&gt;rfc2307;           # INCORRECT, Returns undef
</pre> <h3>rfc2307</h3>
<p>Returns the rfc2307 representation from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;rfc2307;
</pre> <h3>scheme</h3>
<p>Returns the scheme name from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>
<p>This is the scheme name as used in the RFC 2307 representation</p>

<pre>    passphrase('my password')-&gt;generate-&gt;scheme;
</pre>
<p>The scheme name can be any of the following, and will always be capitalized</p>

<pre>    SMD5  SSHA  SSHA224  SSHA256  SSHA384  SSHA512  CRYPT
    MD5   SHA   SHA224   SHA256   SHA384   SHA512
</pre> <h3>algorithm</h3>
<p>Returns the algorithm name from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>
<p>The algorithm name can be anything that is accepted by &quot;Digest-&gt;new($alg)&quot; This includes any modules in the &quot;Digest::&quot; Namespace</p>

<pre>    passphrase('my password')-&gt;generate-&gt;algorithm;
</pre> <h3>cost</h3>
<p>Returns the bcrypt cost from a &quot;Dancer2::Plugin::Passphrase&quot; object. Only works when using the bcrypt algorithm, returns undef for other algorithms</p>

<pre>    passphrase('my password')-&gt;generate-&gt;cost;
</pre> <h3>salt_raw</h3>
<p>Returns the raw salt from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;salt_raw;
</pre>
<p>Can be defined, but false - The empty string is technically a valid salt.</p>
<p>Returns &quot;undef&quot; if there is no salt.</p> <h3>hash_raw</h3>
<p>Returns the raw hash from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;hash_raw;
</pre> <h3>salt_hex</h3>
<p>Returns the hex-encoded salt from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>
<p>Can be defined, but false - The empty string is technically a valid salt. Returns &quot;undef&quot; if there is no salt.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;salt_hex;
</pre> <h3>hash_hex</h3>
<p>Returns the hex-encoded hash from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;hash_hex;
</pre> <h3>salt_base64</h3>
<p>Returns the base64 encoded salt from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>
<p>Can be defined, but false - The empty string is technically a valid salt. Returns &quot;undef&quot; if there is no salt.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;salt_base64;
</pre> <h3>hash_base64</h3>
<p>Returns the base64 encoded hash from a &quot;Dancer2::Plugin::Passphrase&quot; object.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;hash_base64;
</pre> <h3>plaintext</h3>
<p>Returns the plaintext password as originally supplied to the passphrase keyword.</p>

<pre>    passphrase('my password')-&gt;generate-&gt;plaintext;
</pre> <h2>MORE INFORMATION</h2> <h3>Purpose</h3>
<p>The aim of this module is to help you store new passwords in a secure manner, whilst still being able to verify and upgrade older passwords.</p>
<p>Cryptography is a vast and complex field. Many people try to roll their own methods for securing user data, but succeed only in coming up with a system that has little real security.</p>
<p>This plugin provides a simple way of managing that complexity, allowing developers to follow crypto best practice without having to become an expert.</p> <h3>Rationale</h3>
<p>The module defaults to hashing passwords using the bcrypt algorithm, returning them in RFC 2307 format.</p>
<p>RFC 2307 describes an encoding system for passphrase hashes, as used in the &quot;userPassword&quot; attribute in LDAP databases. It encodes hashes as ASCII text, and supports several passphrase schemes by starting the encoding with an alphanumeric scheme identifier enclosed in braces.</p>
<p>RFC 2307 only specifies the &quot;MD5&quot;, and &quot;SHA&quot; schemes - however in real-world usage, schemes that are salted are widely supported, and are thus provided by this module.</p>
<p>Bcrypt is an adaptive hashing algorithm that is designed to resist brute force attacks by including a cost (aka work factor). This cost increases the computational effort it takes to compute the hash.</p>
<p>SHA and MD5 are designed to be fast, and modern machines compute a billion hashes a second. With computers getting faster every day, brute forcing SHA hashes is a very real problem that cannot be easily solved.</p>
<p>Increasing the cost of generating a bcrypt hash is a trivial way to make brute forcing ineffective. With a low cost setting, bcrypt is just as secure as a more traditional SHA+salt scheme, and just as fast. Increasing the cost as computers become more powerful keeps you one step ahead</p>
<p>For a more detailed description of why bcrypt is preferred, see this article: &lt;http://codahale.com/how-to-safely-store-a-password/&gt;</p> <h3>Configuration</h3>
<p>In your applications config file, you can set the default hashing algorithm, and the default settings for every supported algorithm. Calls to <b>generate()</b> will use the default settings for that algorithm specified in here.</p>
<p>You can override these defaults when you call <b>generate()</b>.</p>
<p>If you do no configuration at all, the default is to bcrypt with a cost of 4, and a strong psuedo-random salt.</p>

<pre>    plugins:
        Passphrase:
            algorithm: Bcrypt
            cost: 8
</pre> <h3>Storage in a database</h3>
<p>You should be storing the RFC 2307 string in your database, it's the easiest way to use this module. You could store the &quot;raw_salt&quot;, &quot;raw_hash&quot;, and &quot;scheme&quot; separately, but this strongly discouraged. RFC 2307 strings are specifically designed for storing hashed passwords, and should be used wherever possible.</p>
<p>The length of the string produced by <b>generate()</b> can vary dependent on your settings. Below is a table of the lengths generated using default settings.</p>
<p>You will need to make sure your database columns are at least this long. If the string gets truncated, the password can <i>never</i> be validated.</p>

<pre>    ALGORITHM   LENGTH  EXAMPLE RFC 2307 STRING
    
    Bcrypt      67      {CRYPT}$2a$04$MjkMhQxasFQod1qq56DXCOvWu6YTWk9X.EZGnmSSIbbtyEBIAixbS
    SHA-512     117     {SSHA512}lZG4dZ5EU6dPEbJ1kBPPzEcupFloFSIJjiXCwMVxJXOy/x5qhBA5XH8FiUWj7u59onQxa97xYdqje/fwY5TDUcW1Urplf3KHMo9NO8KO47o=
    SHA-384     97      {SSHA384}SqZF5YYyk4NdjIM8YgQVfRieXDxNG0dKH4XBcM40Eblm+ribCzdyf0JV7i2xJvVHZsFSQNcuZPKtiTMzDyOU+w==
    SHA-256     73      {SSHA256}xsJHNzPlNCpOZ41OkTfQOU35ZY+nRyZFaM8lHg5U2pc0xT3DKNlGW2UTY0NPYsxU
    SHA-224     69      {SSHA224}FTHNkvKOdyX1d6f45iKLVxpaXZiHel8pfilUT1dIZ5u+WIUyhDGxLnx72X0=
    SHA-1       54      {SSHA}Qsaao/Xi/bYTRMQnpHuD3y5nj02wbdcw5Cek2y2nLs3pIlPh
    MD5         50      {SMD5}bgfLiUQWgzUm36+nBhFx62bi0xdwTp+UpEeNKDxSLfM=
</pre> <h3>Common Mistakes</h3>
<p>Common mistakes people make when creating their own solution. If any of these seem familiar, you should probably be using this module</p>
<dl> 
<dt>Passwords are stored as plain text for a reason</dt> 
<dd>There is never a valid reason to store a password as plain text. Passwords should be reset and not emailed to customers when they forget. Support people should be able to login as a user without knowing the users password. No-one except the user should know the password - that is the point of authentication.</dd> 
<dt>No-one will ever guess our super secret algorithm!</dt> 
<dd>Unless you're a cryptography expert with many years spent studying super-complex maths, your algorithm is almost certainly not as secure as you think. Just because it's hard for you to break doesn't mean it's difficult for a computer.</dd> 
<dt>Our application-wide salt is &quot;Sup3r_S3cret_L0ng_Word&quot; - No-one will ever guess that.</dt> 
<dd>This is common misunderstanding of what a salt is meant to do. The purpose of a salt is to make sure the same password doesn't always generate the same hash. A fresh salt needs to be created each time you hash a password. It isn't meant to be a secret key.</dd> 
<dt>We generate our random salt using &quot;rand&quot;.</dt> 
<dd>&quot;rand&quot; isn't actually random, it's a non-unform pseudo-random number generator, and not suitable for cryptographic applications. Whilst this module also defaults to a PRNG, it is better than the one provided by &quot;rand&quot;. Using a true RNG is a config option away, but is not the default as it it could potentially block output if the system does not have enough entropy to generate a truly random number</dd> 
<dt>We use &quot;md5(pass.salt)&quot;, and the salt is from &quot;/dev/random&quot;</dt> 
<dd>MD5 has been broken for many years. Commodity hardware can find a hash collision in seconds, meaning an attacker can easily generate the correct MD5 hash without using the correct password.</dd> 
<dt>We use &quot;sha(pass.salt)&quot;, and the salt is from &quot;/dev/random&quot;</dt> 
<dd>SHA isn't quite as broken as MD5, but it shares the same theoretical weaknesses. Even without hash collisions, it is vulnerable to brute forcing. Modern hardware is so powerful it can try around a billion hashes a second. That means every 7 character password in the range [A-Za-z0-9] can be cracked in one hour on your average desktop computer.</dd> 
<dt>If the only way to break the hash is to brute-force it, it's secure enough</dt> 
<dd>It is unlikely that your database will be hacked and your hashes brute forced. However, in the event that it does happen, or SHA512 is broken, using this module gives you an easy way to change to a different algorithm, while still allowing you to validate old passphrases</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>If you see errors like this</p>

<pre>    Wide character in subroutine entry
</pre>
<p>or</p>

<pre>    Input must contain only octets
</pre>
<p>The &quot;MD5&quot;, &quot;bcrypt&quot;, and &quot;SHA&quot; algorithms can't handle characters with an ordinal value above 255, producing errors like this if they encounter them. It is not possible for this plugin to automagically work out the correct encoding for a given string.</p>
<p>If you see errors like this, then you probably need to use the Encode module to encode your text as UTF-8 (or whatever encoding it is) before giving it to &quot;passphrase&quot;.</p>
<p>Text encoding is a bag of hurt, and errors like this are probably indicitive of deeper problems within your app's code.</p>
<p>You will save yourself a lot of trouble if you read up on the Encode module sooner rather than later.</p>
<p>For further reading on UTF-8, unicode, and text encoding in perl, see &lt;http://training.perl.com/OSCON2011/index.html&gt;</p> <h2>SEE ALSO</h2>
<p>Dancer2, Digest, Crypt::Eksblowfish::Bcrypt</p> <h2>ACKNOWLEDGMENTS</h2>
<dl> 
<dt>James Aitken for his D1 version.</dt> 
 
<dt>Sawyer X for his D2 magic.</dt> 
 
<dt>Mohammad S Anwar (GH#4, typo fixes)</dt> 
 
<dt>Jim Davis (GH#5)</dt> 
 
<dt>Peter Mottram (GH#11)</dt> 
 
<dt>Nuno Carvalho (GH#12)</dt> 
 
<dt>Tom Adams (fix generate docs)</dt> 
 
<dt>Jeremi M. Gosney (GH #2)</dt> 
 
<dt>Sergiy Borodych (GH #3)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2016-2018 Peter Mottram &lt;peter@sysnix.com&gt;. Copyright (c) 2016 Henk van Oers &lt;hvo.pm@xs4all.nl&gt;. Copyright (c) 2012-2016 James Aitken.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
