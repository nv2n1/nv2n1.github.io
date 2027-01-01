---
title: "pgp-fixkey(1)"
name: "pgp-fixkey"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgp-fixkey/"
description: "pgp-fixkey – remove broken packets from keys"
---

<p>pgp-fixkey -- remove broken packets from keys</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>pgp-fixkey</b> [<i>keyid</i> [<i>keyid</i> ...]]</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>pgp-fixkey</b> removes broken packets from keys in the GnuPG keyring that make GnuPG spew ugly warnings. It optionally takes a list of keyids on the command line and only cleans those keys.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>keyid</i></dt> 
<dd>Use this key.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>The default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>The gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>The default working directory for gpg. Default: &quot;$HOME/.gnupg&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.gnupg/pubring.gpg - default GnuPG keyring</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>caff</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Peter Palfrader &lt;peter@palfrader.org&gt;</p>
