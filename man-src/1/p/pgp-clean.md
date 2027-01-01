---
title: "pgp-clean(1)"
name: "pgp-clean"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgp-clean/"
description: "pgp-clean – remove all non-self signatures from key"
---

<p>pgp-clean -- remove all non-self signatures from key</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>pgp-clean</b> [<b>-s</b>] <i>keyid</i> [<i>keyid</i> ...]</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>pgp-clean</b> takes a list of keyids on the command line and outputs an ascii-armored keyring on stdout for each key with all signatures except self-signatures stripped. Its use is to reduce the size of keys sent out after signing (e.g. with <b>caff</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> <b>--export-subkeys</b></dt> 
<dd>Do not remove subkeys. (Pruned by default.)</dd> 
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
<p>This manpage was written in POD by Christoph Berg &lt;cb@df7cb.de&gt;.</p>
