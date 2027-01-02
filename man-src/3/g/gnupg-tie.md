---
title: "GnuPG::Tie(3)"
name: "gnupg-tie"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-tie/"
description: "GnuPG::Tie::Encrypt – Tied filehandle interface to encryption with the GNU Privacy Guard."
---

<p>GnuPG::Tie::Encrypt – Tied filehandle interface to encryption with the GNU Privacy Guard.</p>
<p>GnuPG::Tie::Decrypt - Tied filehandle interface to decryption with the GNU Privacy Guard.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GnuPG::Tie::Encrypt;
    use GnuPG::Tie::Decrypt;
    tie *CIPHER, 'GnuPG::Tie::Encrypt', armor =&gt; 1, recipient =&gt; 'User';
    print CIPHER &lt;&lt;EOF;
This is a secret
EOF
    local $/ = undef;
    my $ciphertext = &lt;CIPHER&gt;;
    close CIPHER;
    untie *CIPHER;
    tie *PLAINTEXT, 'GnuPG::Tie::Decrypt', passphrase =&gt; 'secret';
    print PLAINTEXT $ciphertext;
    my $plaintext = &lt;PLAINTEXT&gt;;
    # $plaintext should now contains 'This is a secret'
    close PLAINTEXT;
    untie *PLAINTEXT;</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::Tie::Encrypt and GnuPG::Tie::Decrypt provides a tied file handle interface to encryption/decryption facilities of the GNU Privacy guard.</p>
<p>With GnuPG::Tie::Encrypt everything you write to the file handle will be encrypted. You can read the ciphertext from the same file handle.</p>
<p>With GnuPG::Tie::Decrypt you may read the plaintext equivalent of a ciphertext. This is one can have been written to file handle.</p>
<p>All options given to the tie constructor will be passed on to the underlying GnuPG object. You can use a mix of options to output directly to a file or to read directly from a file, only remember than once you start reading from the file handle you can't write to it anymore.</p> <h2>AUTHOR</h2>
<p>Francis J. Lacoste &lt;francis.lacoste@Contre.COM&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999, 2000 iNsu Innovations Inc. Copyright (c) 2001 Francis J. Lacoste</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) <b>GnuPG</b>(3)</p>
