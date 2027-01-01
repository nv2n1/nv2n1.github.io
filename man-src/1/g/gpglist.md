---
title: "gpglist(1)"
name: "gpglist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpglist/"
description: "gpglist – show who signed which of your UIDs"
---

<p>gpglist -- show who signed which of your UIDs</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>gpglist</b> [<b>--signer=</b><i>keyid</i>] [<b>--show-revoked</b>] <i>keyid</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gpglist</b> takes a keyid and creates a listing showing who signed <i>keyid</i>'s user IDs.</p>

<pre>        $ gpglist 6D8ABE71
        +-----  1 Christoph Berg &lt;cb@df7cb.de&gt;
        |  +--  2 Christoph Berg &lt;cb@cs.uni-sb.de&gt;
        1  2  
        x     7929AB90F7AC3AF0 Martin Helas &lt;mhelas@helas.net&gt;
        x  x  29BE5D2268FD549F Martin Michlmayr &lt;tbm@cyrius.com&gt;
           x  7DDB2B8DB4B462C5 Martin Wanke &lt;mawan@mawan.de&gt;
</pre>
<p>By default only non-revoked identities are listed, but it can be overridden it with <b>--show-revoked</b>.</p>
<p>One or more <b>--signer</b> option can be used to limit signers to the matching keys. See the GnuPG manual for the different ways to specify a key or user ID.</p>
<p>The path to the gpg binary can be specified with the <i>GNUPGBIN</i> environment variable (default: &quot;gpg&quot;).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Uli Martens &lt;uli@youam.net&gt;</dt> 
 
<dt>Peter Palfrader &lt;peter@palfrader.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>gpgsigs</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>caff</b>(1).</p>
