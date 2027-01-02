---
title: "File::KDBX::KDF(3)"
name: "file-kdbx-kdf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-kdf/"
description: "File::KDBX::KDF – A key derivation function"
---

<p>File::KDBX::KDF – A key derivation function</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>A KDF (key derivation function) is used in the transformation of a master key (i.e. one or more component keys) to produce the final encryption key protecting a KDBX database. The File::KDBX distribution comes with several pre-registered KDFs ready to go:</p>
<ul> <li>&quot;C9D9F39A-628A-4460-BF74-0D08C18A4FEA&quot; - AES</li> <li>&quot;7C02BB82-79A7-4AC0-927D-114A00648238&quot; - AES (challenge-response variant)</li> <li>&quot;EF636DDF-8C29-444B-91F7-A9A403E30A0C&quot; - Argon2d</li> <li>&quot;9E298B19-56DB-4773-B23D-FC3EC6F0A1E6&quot; - Argon2id</li>
</ul>
<p><b>NOTE:</b> If you want your KDBX file to be readable by other KeePass implementations, you must use a UUID and algorithm that they support. From the list above, all are well-supported except the AES challenge-response variant which is kind of a pseudo KDF and isn't usually written into files. All of these are good. AES has a longer track record, but Argon2 has better ASIC resistance.</p>
<p>You can also &quot;register&quot; your own KDF. Here is a skeleton:</p>

<pre>    package File::KDBX::KDF::MyKDF;
    use parent 'File::KDBX::KDF';
    File::KDBX::KDF-&gt;register(
        # $uuid, $package, %args
        &quot;\x12\x34\x56\x78\x9a\xbc\xde\xfg\x12\x34\x56\x78\x9a\xbc\xde\xfg&quot; =&gt; __PACKAGE__,
    );
    sub init { ... } # optional
    sub _transform { my ($key) = @_; ... }
</pre> <h2>ATTRIBUTES</h2> <h3>uuid</h3>
<pre>    $uuid =&gt; $kdf-&gt;uuid;
</pre>
<p>Get the UUID used to determine which function to use.</p> <h3>seed</h3>
<pre>    $seed = $kdf-&gt;seed;
</pre>
<p>Get the seed (or salt, depending on the function).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $kdf = File::KDBX::KDF-&gt;new(parameters =&gt; \%params);
</pre>
<p>Construct a new KDF.</p> <h3>init</h3>
<pre>    $kdf = $kdf-&gt;init(%attributes);
</pre>
<p>Called by &quot;new&quot; to set attributes. You normally shouldn't call this. Returns itself to allow method chaining.</p> <h3>transform</h3>
<pre>    $transformed_key = $kdf-&gt;transform($key);
    $transformed_key = $kdf-&gt;transform($key, $challenge);
</pre>
<p>Transform a key. The input key can be either a File::KDBX::Key or a raw binary key, and the transformed key will be a raw key.</p>
<p>This can take awhile, depending on the KDF parameters.</p>
<p>If a challenge is provided (and the KDF is AES except for the KeePassXC variant), it will be passed to the key so challenge-response keys can produce raw keys. See &quot;raw_key&quot; in File::KDBX::Key.</p> <h3>randomize_seed</h3>
<pre>    $kdf-&gt;randomize_seed;
</pre>
<p>Generate and set a new random seed/salt.</p> <h3>register</h3>
<pre>    File::KDBX::KDF-&gt;register($uuid =&gt; $package, %args);
</pre>
<p>Register a KDF. Registered KDFs can be used to encrypt and decrypt KDBX databases. A KDF's UUID <b>must</b> be unique and <b>musn't change</b>. A KDF UUID is written into each KDBX file and the associated KDF must be registered with the same UUID in order to decrypt the KDBX file.</p>
<p>$package should be a Perl package relative to &quot;File::KDBX::KDF::&quot; or prefixed with a &quot;+&quot; if it is a fully-qualified package. %args are passed as-is to the KDF's &quot;init&quot; method.</p> <h3>unregister</h3>
<pre>    File::KDBX::KDF-&gt;unregister($uuid);
</pre>
<p>Unregister a KDF. Unregistered KDFs can no longer be used to encrypt and decrypt KDBX databases, until reregistered (see &quot;register&quot;).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
