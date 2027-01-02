---
title: "File::KDBX::IO::Crypt(3)"
name: "file-kdbx-io-crypt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-io-crypt/"
description: "File::KDBX::IO::Crypt – Encrypter/decrypter IO handle"
---

<p>File::KDBX::IO::Crypt – Encrypter/decrypter IO handle</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::IO::Crypt;
    use File::KDBX::Cipher;
    my $cipher = File::KDBX::Cipher-&gt;new(...);
    open(my $out_fh, '&gt;:raw', 'ciphertext.bin');
    $out_fh = File::KDBX::IO::Crypt-&gt;new($out_fh, cipher =&gt; $cipher);
    print $out_fh $plaintext;
    close($out_fh);
    open(my $in_fh, '&lt;:raw', 'ciphertext.bin');
    $in_fh = File::KDBX::IO::Crypt-&gt;new($in_fh, cipher =&gt; $cipher);
    my $plaintext = do { local $/; &lt;$in_fh&gt; );
    close($in_fh);</code></pre><h2>ATTRIBUTES</h2> <h3>cipher</h3>
<p>A File::KDBX::Cipher instance to do the actual encryption or decryption.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $fh = File::KDBX::IO::Crypt-&gt;new(%attributes);
    $fh = File::KDBX::IO::Crypt-&gt;new($fh, %attributes);
</pre>
<p>Construct a new crypto IO handle.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
