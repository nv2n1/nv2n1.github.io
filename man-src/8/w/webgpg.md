---
title: "webgpg(8)"
name: "webgpg"
section: "8"
letter: "w"
url: "/docs/linux/man/8-webgpg/"
description: "webgpg – initializes maildir subdirectory gpg"
---

<p>webgpg – initializes maildir subdirectory gpg</p> <h2>SYNOPSIS</h2>
<pre><code>webgpg MAILDIR</code></pre><h2>DESCRIPTION</h2>
<p><b>webgpg</b> creates a new subdirectory in the given MAILDIR and initializes it. Once that subdirectory is created, encryption/decryption in SqWebMail will become available for that account.</p>
<p><b>webgpg</b> must be executed by the same UID and GID which owns the MAILDIR.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gpg/">gpg</a>(1), <i>/usr/share/doc/sqwebmail/GPG.html</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt; for the Debian GNU/Linux system.</p>
