---
title: "email-extract-openpgp-certs(1)"
name: "email-extract-openpgp-certs"
section: "1"
letter: "e"
url: "/docs/linux/man/1-email-extract-openpgp-certs/"
description: "email-extract-openpgp-certs – extract OpenPGP certificates from an e-mail"
---

<p>email-extract-openpgp-certs – extract OpenPGP certificates from an e-mail</p> <h2>SYNOPSIS</h2>
<pre><code>email-extract-openpgp-certs &lt;message.eml | gpg --import</code></pre><h2>DESCRIPTION</h2>
<p><b>email-extract-openpgp-certs</b> extracts all the things it can find that look like they might be OpenPGP certificates in an e-mail, and produces them on standard output.</p>
<p>It currently knows about how to find OpenPGP certificates as attachments of MIME type application/pgp-keys, and Autocrypt: style headers.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>EXAMPLE</h2>
<pre>    $ notmuch show --format-raw id:b7e48905-842f@example.net &gt;test.eml
    $ email-extract-openpgp-certs &lt;test.eml | gpg --import
</pre> <h2>LIMITATIONS</h2>
<p><b>email-extract-openpgp-certs</b> currently does not try to decrypt encrypted e-mails, so it cannot find certificates that are inside the message's cryptographic envelope.</p>
<p><b>email-extract-openpgp-certs</b> does not attempt to validate the certificates it finds in any way. It does not ensure that they are valid OpenPGP certificates, or even that they are of a sane size. It does not try to establish any relationship between the extracted certificates and the messages in which they are sent. For example, it does not check the Autocrypt addr= attribute against the message's From: header.</p>
<p>Importing certificates extracted from an arbitrary e-mail in this way into a curated keyring is not a good idea. Better to extract into an ephemeral location, inspect, filter, and then selectively import.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), https://autocrypt.org, https://tools.ietf.org/html/rfc4880, https://tools.ietf.org/html/rfc3156</p> <h2>AUTHOR</h2>
<p><b>email-extract-openpgp-certs</b> and this manpage were written by Daniel Kahn Gillmor, with guidance and advice from many others.</p>
