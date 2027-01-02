---
title: "Convert::PEM::CBC(3)"
name: "convert-pem-cbc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-pem-cbc/"
description: "Convert::PEM::CBC – Cipher Block Chaining Mode implementation"
---

<p>Convert::PEM::CBC – Cipher Block Chaining Mode implementation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Convert::PEM::CBC;
    my $cbc = Convert::PEM::CBC-&gt;new(
                         Cipher     =&gt; 'Crypt::DES_EDE3',
                         Passphrase =&gt; 'foo'
           );
    my $plaintext = 'foo bar baz';
    $cbc-&gt;encrypt($plaintext);</code></pre><h2>DESCRIPTION</h2>
<p><i>Convert::PEM::CBC</i> implements the CBC (Cipher Block Chaining) mode for encryption/decryption ciphers; the CBC is designed for compatibility with OpenSSL and may not be compatible with other implementations (such as SSH).</p> <h2>USAGE</h2> <h3>$cbc = Convert::PEM::CBC-&gt;new(%args)</h3>
<p>Creates a new <i>Convert::PEM::CBC</i> object and initializes it. Returns the new object.</p>
<p><i>%args</i><i></i> can contain:</p>
<ul> <li>Cipher <p>Either the name of an encryption cipher class (eg. <i>Crypt::DES</i>), or an object already blessed into such a class. The class must support the <i>keysize</i>, <i>blocksize</i>, <i>encrypt</i>, and <i>decrypt</i> methods. If the value is a blessed object, it is assumed that the object has already been initialized with a key.</p> <p>This argument is mandatory.</p> </li> <li>Passphrase <p>A passphrase to encrypt/decrypt the content. This is different in implementation from a key (<i>Key</i>), because it is assumed that a passphrase comes directly from a user, and must be munged into the correct form for a key. This &quot;munging&quot; is done by repeatedly computing an MD5 hash of the passphrase, the IV, and the existing hash, until the generated key is longer than the keysize for the cipher (<i>Cipher</i>).</p> <p>Because of this &quot;munging&quot;, this argument can be any length (even an empty string).</p> <p>If you give the <i>Cipher</i> argument an object, this argument is ignored. If the <i>Cipher</i> argument is a cipher class, either this argument or <i>Key</i> must be provided.</p> </li> <li>Key <p>A raw key, to be passed directly to the new cipher object. Because this is passed directly to the cipher itself, the length of the key must be equal to or greater than the keysize for the <i>Cipher</i>.</p> <p>As with the <i>Passphrase</i> argument, if you give the <i>Cipher</i> argument an already-constructed cipher object, this argument is ignored. If the <i>Cipher</i> argument is a cipher class, either this argument or <i>Passphrase</i> must be provided.</p> </li> <li>IV <p>The initialization vector for CBC mode.</p> <p>This argument is optional; if not provided, a random IV will be generated. Obviously, if you're decrypting data, you should provide this argument, because your IV should match the IV used to encrypt the data.</p> </li>
</ul> <h3>$cbc-&gt;encrypt($plaintext)</h3>
<p>Encrypts the plaintext <i>$plaintext</i><i></i> using the underlying cipher implementation in CBC mode, and returns the ciphertext.</p>
<p>If any errors occur, returns <i>undef</i>, and you should check the <i>errstr</i> method to find out what went wrong.</p> <h3>$cbc-&gt;decrypt($ciphertext)</h3>
<p>Decrypts the ciphertext <i>$ciphertext</i><i></i> using the underlying cipher implementation in CBC mode, and returns the plaintext.</p>
<p>If any errors occur, returns <i>undef</i>, and you should check the <i>errstr</i> method to find out what went wrong.</p> <h3>$cbc-&gt;iv</h3>
<p>Returns the current initialization vector. One use for this might be to grab the initial value of the IV if it's created randomly (ie. you haven't provided an <i>IV</i> argument to <i>new</i>):</p>

<pre>    my $cbc = Convert::PEM::CBC-&gt;new( Cipher =&gt; $cipher );
    my $iv = $cbc-&gt;iv;   ## Generated randomly in 'new'.
</pre>
<p><i>Convert::PEM</i> uses this to write the IV to the PEM file when encrypting, so that it can be known when trying to decrypt the file.</p> <h3>$cbc-&gt;errstr</h3>
<p>Returns the value of the last error that occurred. This should only be considered meaningful when you've received <i>undef</i> from one of the functions above; in all other cases its relevance is undefined.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>Please see the Convert::PEM manpage for author, copyright, and license information.</p>
