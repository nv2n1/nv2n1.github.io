---
title: "File::KDBX::Cipher(3)"
name: "file-kdbx-cipher"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-cipher/"
description: "File::KDBX::Cipher – A block cipher mode or cipher stream"
---

<p>File::KDBX::Cipher – A block cipher mode or cipher stream</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Cipher;
    my $cipher = File::KDBX::Cipher-&gt;new(uuid =&gt; $uuid, key =&gt; $key, iv =&gt; $iv);
    my $ciphertext = $cipher-&gt;encrypt('plaintext');
    $ciphertext .= $cipher-&gt;encrypt('more plaintext');
    $ciphertext .= $cipher-&gt;finish;
    my $plaintext = $cipher-&gt;decrypt('ciphertext');
    $plaintext .= $cipher-&gt;decrypt('more ciphertext');
    $plaintext .= $cipher-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>A cipher is used to encrypt and decrypt KDBX files. The File::KDBX distribution comes with several pre-registered ciphers ready to go:</p>
<ul> <li>&quot;61AB05A1-9464-41C3-8D74-3A563DF8DD35&quot; - AES128 (legacy)</li> <li>&quot;31C1F2E6-BF71-4350-BE58-05216AFC5AFF&quot; - AES256</li> <li>&quot;D6038A2B-8B6F-4CB5-A524-339A31DBB59A&quot; - ChaCha20</li> <li>&quot;716E1C8A-EE17-4BDC-93AE-A977B882833A&quot; - Salsa20</li> <li>&quot;098563FF-DDF7-4F98-8619-8079F6DB897A&quot; - Serpent</li> <li>&quot;AD68F29F-576F-4BB9-A36A-D47AF965346C&quot; - Twofish</li>
</ul>
<p><b>NOTE:</b> If you want your KDBX file to be readable by other KeePass implementations, you must use a UUID and algorithm that they support. From the list above, AES256 and ChaCha20 are well-supported. You should avoid AES128 for new databases.</p>
<p>You can also &quot;register&quot; your own cipher. Here is a skeleton:</p>

<pre>    package File::KDBX::Cipher::MyCipher;
    use parent 'File::KDBX::Cipher';
    File::KDBX::Cipher-&gt;register(
        # $uuid, $package, %args
        &quot;\x12\x34\x56\x78\x9a\xbc\xde\xfg\x12\x34\x56\x78\x9a\xbc\xde\xfg&quot; =&gt; __PACKAGE__,
    );
    sub init { ... } # optional
    sub encrypt { ... }
    sub decrypt { ... }
    sub finish  { ... }
    sub key_size   { ... }
    sub iv_size    { ... }
    sub block_size { ... }
</pre> <h2>ATTRIBUTES</h2> <h3>uuid</h3>
<pre>    $uuid = $cipher-&gt;uuid;
</pre>
<p>Get the UUID if the cipher was constructed with one.</p> <h3>stream_id</h3>
<pre>    $stream_id = $cipher-&gt;stream_id;
</pre>
<p>Get the stream ID if the cipher was constructed with one.</p> <h3>key</h3>
<pre>    $key = $cipher-&gt;key;
</pre>
<p>Get the raw encryption key.</p> <h3>iv</h3>
<pre>    $iv = $cipher-&gt;iv;
</pre>
<p>Get the initialization vector.</p> <h3>iv_size</h3>
<pre>    $size = $cipher-&gt;iv_size;
</pre>
<p>Get the expected size of the initialization vector, in bytes.</p> <h3>key_size</h3>
<pre>    $size = $cipher-&gt;key_size;
</pre>
<p>Get the size the mode or stream expects the key to be, in bytes.</p> <h3>block_size</h3>
<pre>    $size = $cipher-&gt;block_size;
</pre>
<p>Get the block size, in bytes.</p> <h3>algorithm</h3>
<p>Get the symmetric cipher algorithm.</p> <h2>METHODS</h2> <h3>new</h3> <h3>new_from_uuid</h3> <h3>new_from_stream_id</h3>
<pre>    $cipher = File::KDBX::Cipher-&gt;new(uuid =&gt; $uuid, key =&gt; $key, iv =&gt; $iv);
    # OR
    $cipher = File::KDBX::Cipher-&gt;new_from_uuid($uuid, key =&gt; $key, iv =&gt; $iv);
    $cipher = File::KDBX::Cipher-&gt;new(stream_id =&gt; $id, key =&gt; $key);
    # OR
    $cipher = File::KDBX::Cipher-&gt;new_from_stream_id($id, key =&gt; $key);
</pre>
<p>Construct a new File::KDBX::Cipher.</p>
<p>This is a factory method which returns a subclass.</p> <h3>init</h3>
<pre>    $self-&gt;init;
</pre>
<p>Called by &quot;new&quot; to set attributes. You normally shouldn't call this. Returns itself to allow method chaining.</p> <h3>encrypt</h3>
<pre>    $ciphertext = $cipher-&gt;encrypt($plaintext, ...);
</pre>
<p>Encrypt some data.</p> <h3>decrypt</h3>
<pre>    $plaintext = $cipher-&gt;decrypt($ciphertext, ...);
</pre>
<p>Decrypt some data.</p> <h3>finish</h3>
<pre>    $ciphertext .= $cipher-&gt;finish; # if encrypting
    $plaintext  .= $cipher-&gt;finish; # if decrypting
</pre>
<p>Finish the stream.</p> <h3>encrypt_finish</h3>
<pre>    $ciphertext = $cipher-&gt;encrypt_finish($plaintext, ...);
</pre>
<p>Encrypt and finish a stream in one call.</p> <h3>decrypt_finish</h3>
<pre>    $plaintext = $cipher-&gt;decrypt_finish($ciphertext, ...);
</pre>
<p>Decrypt and finish a stream in one call.</p> <h3>register</h3>
<pre>    File::KDBX::Cipher-&gt;register($uuid =&gt; $package, %args);
</pre>
<p>Register a cipher. Registered ciphers can be used to encrypt and decrypt KDBX databases. A cipher's UUID <b>must</b> be unique and <b>musn't change</b>. A cipher UUID is written into each KDBX file and the associated cipher must be registered with the same UUID in order to decrypt the KDBX file.</p>
<p>$package should be a Perl package relative to &quot;File::KDBX::Cipher::&quot; or prefixed with a &quot;+&quot; if it is a fully-qualified package. %args are passed as-is to the cipher's &quot;init&quot; method.</p> <h3>unregister</h3>
<pre>    File::KDBX::Cipher-&gt;unregister($uuid);
</pre>
<p>Unregister a cipher. Unregistered ciphers can no longer be used to encrypt and decrypt KDBX databases, until reregistered (see &quot;register&quot;).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
