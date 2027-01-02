---
title: "email-print-mime-structure(1)"
name: "email-print-mime-structure"
section: "1"
letter: "e"
url: "/docs/linux/man/1-email-print-mime-structure/"
description: "email-print-mime-structure – display a tree-like view of the MIME structure of an e-mail"
---

<p>email-print-mime-structure – display a tree-like view of the MIME structure of an e-mail</p> <h2>SYNOPSIS</h2>
<pre><code>email-print-mime-structure &lt;message.eml</code></pre><h2>DESCRIPTION</h2>
<p><b>email-print-mime-structure</b> reads a MIME message from stdin and produces a treelike representation to stdout.</p>
<p>If the user wants the parts numbered, they can feed the output through something like &quot;cat -n&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--pgpkey=</b><i>KEYFILE</i></dt> 
<dd><i>KEYFILE</i> should name an OpenPGP transferable secret key that is not password-protected. If a PGP/MIME-encrypted message is found on standard input, this key will be tried for decryption. May be used multiple times if you want to try decrypting with more than one secret key. <p>OpenPGP secret keys listed in <b>--pgpkey=</b> are used ephemerally, and do not interact with any local GnuPG keyring.</p> </dd> 
<dt><b>--cmskey=</b><i>KEYFILE</i></dt> 
<dd><i>KEYFILE</i> should name a PEM- or DER-encoded X.509 private key that is not password-protected. If an S/MIME-encrypted message that uses CMS is found on standard input, this key will be tried for decryption. May be used multiple times if you want to try decrypting with more than one such key. <p>X.509 private keys listed in <b>--cmskey=</b> are used ephemerally, and do not interact with any local GnuPG keyring.</p> </dd> 
<dt><b>--use-gpg-agent</b></dt> 
<dd>If this flag is present, and <b>email-print-mime-structure</b> encounters a PGP/MIME- or S/MIME-encrypted part, it will try to decrypt the part using the secret keys found in the local installation of GnuPG. <p>If <b>--use-gpg-agent</b> is supplied along with either <b>--pgpkey=</b><i>KEYFILE</i> or <b>--cmskey=</b><i>KEYFILE</i> arguments, the <i>KEYFILE</i> arguments will be tried before falling back to GnuPG.</p> <p>If <b>email-print-mime-structure</b> has been asked to decrypt parts with either <b>--pgpkey=</b><i>KEYFILE</i> or with <b>--use-gpg-agent</b>, and it is unable to decrypt an encrypted part, it will emit a warning to stderr.</p> </dd> 
<dt><b>--no-use-gpg-agent</b></dt> 
<dd>Don't try to decrypt PGP/MIME- or S/MIME-encrypted parts using secret keys found in the local installation of GnuPG. This is the default.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show usage instructions.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    $ email-print-mime-structure &lt;test.eml
    └┬╴multipart/signed 6546 bytes
     ├─╴text/plain inline 895 bytes
     └─╴application/pgp-signature inline [signature.asc] 836 bytes
</pre> <h2>LIMITATIONS</h2>
<p><b>email-print-mime-structure</b>'s output is not stable, and is not intended to be interpreted by machines, so please do not depend on it in scripts!</p>
<p><b>email-print-mime-structure</b> displays some data from within the e-mail, but does not sanitize it before display. Some particularly cleverly-malformed MIME parameters might be able to induce apparent formatting changes or emit arbitrary characters to stdout.</p>
<p><b>email-print-mime-structure</b> expects to be run in a UTF-8-friendly environment.</p> <h2>SEE ALSO</h2>
<p>https://tools.ietf.org/html/rfc2045, https://tools.ietf.org/html/rfc2049, https://tools.ietf.org/html/rfc3156</p> <h2>AUTHOR</h2>
<p><b>email-print-mime-structure</b> and this manpage were written by Daniel Kahn Gillmor and Jameson Graef Rollins, with suggestions and feedback from many others in the community that develops the notmuch mail user agent. It originated in the notmuch source tree.</p>
