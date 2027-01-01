---
title: "keyart(1)"
name: "keyart"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keyart/"
description: "keyart – Create ASCII art of an OpenPGP key."
---

<p><b>keyart</b> - Create ASCII art of an OpenPGP key.</p> <h2>SYNOPSIS</h2>
<pre><code>keyart [-c|--color] [-l|--longid] [-f|--fingerprint HEX [-f|--fingerprint HEX ...]] [-k|--keyring KEYRING [-k|--keyring KEYRING ...]] [KEYID ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>keyart</b> creates an ASCII art representation of public OpenPGP keys. The art is an implementation of the Drunken Bishop by Dirk Loss. Documentation about the algorithm can be found in /usr/share/doc/signing-party/keyart/, or as appropriate for your distribution.</p>
<p><b>keyart</b> supports printing the ASCII art in both plain text (default) and ANSI color. ANSI color uses a &quot;heat map&quot;, where cold (blue) represents squares in the room the drunk bishop has rarely visited, and hot (red) represents squares in the room the drunk bishop has frequently visited. There is a 1:1 ratio of color to printed character.</p>
<p>The <i>KEYID</i>s are key identifiers (fingerprint, keyid, user ID, etc. see <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) for details). If no <i>KEYID</i> is given, <b>keyart</b> creates an ASCII art representation for all keys found.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c | --color</b></dt> 
<dd>Print the ASCII art using ANSI color to the terminal.</dd> 
<dt><b>-l | --longid</b></dt> 
<dd>Print the 16-character long ID of a on OpenPGP key in the footer badge. Default is to print the 8-character short ID. Silently ignored if &quot;<b>-f |</b> <b>--fingerprint </b><i>HEX</i>&quot; is passed.</dd> 
<dt><b>-f | --fingerprint <i>HEX</i></b></dt> 
<dd>Any arbitrary hexadecimal string of any length. Could be an MD5, SHA1, SHA2, or SHA3 hexadecimal checksum. Useful for comparing and analyzing potential collisions with existing keys. This option can be repeated multiple times.</dd> 
<dt><b>-k | --keyring <i>KEYRING</i></b></dt> 
<dd>An OpenPGP public key file or keyring, from which the <i>KEYID</i>s are to be found. If this option is not present, the <i>KEYID</i>s are found from GnuPG's default keyring (usually ~/.gnupg/pubring.gpg); if it is repeated multiple times, the provided <i>KEYRING</i>s are used as successive sources.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Print the help message and quit.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>Set the default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>Set the gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>Set the default working directory for gpg. Default: &quot;~/.gnupg&quot;.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd><b>keyart</b> was executed successfully.</dd> 
<dt><b>1</b></dt> 
<dd><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) or <b><a href="/docs/linux/man/1-gpg2/">gpg2</a></b>(1) are not installed.</dd> 
<dt><b>2</b></dt> 
<dd>The supplied hexadecimal string is not a multiple of 8 bytes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>keyart</b> and its documentation is written by Aaron Toponce &lt;aaron.toponce@gmail.com&gt;.</p>
