---
title: "hashalot(1)"
name: "hashalot"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hashalot/"
description: "hashalot – read a passphrase and print a hash"
---

<p>hashalot – read a passphrase and print a hash</p> <h2>SYNOPSIS</h2>
<pre><code>hashalot [ -s SALT ] [ -x ] [ -n #BYTES ] [ -q ] [ HASHTYPE ]
HASHTYPE [ -s SALT ] [ -x ] [ -n #BYTES ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p><i>hashalot</i> is a small tool that reads a passphrase from standard input, hashes it using the given hash type, and prints the result to standard output.</p>
<p><b>Warning</b>: If you do not use the <b>-x</b> option, the hash is printed in binary. This may wedge your terminal settings, or even force you to log out.</p>
<p>This is not a general purpose hasher, only the first line is used, not even including the final newline. Thus, don't be surprised if the output seems to be different from other tools -- you'd have to hash exactly the same string.</p>
<p>Supported values for <i>HASHTYPE</i>: <br/>
</p>
<p>ripemd160 rmd160 rmd160compat sha256 sha384 sha512</p> <h2>OPTIONS</h2>
<p>The option <b>-s <i>SALT</i></b> specifies an initialization vector to the hashing algorithm. You need this if you want to prevent identical passwords to map to identical hashes, which is a security risk.</p>
<p>If the <b>-x</b> option is given then the hash will be printed as a string of hexadecimal digits.</p>
<p>The <b>-n</b> option can be used to limit (or increase) the number of bytes output. The default is as appropriate for the specified hash algorithm: 20 bytes for RIPEMD160, 32 bytes for SHA256, etc. The default for the &quot;rmd160compat&quot; hash is 16 bytes, for compatibility with the old kerneli.org utilities.</p>
<p>The <b>-q</b> option causes <b>hashalot</b> to be more quiet and not print some warnings which may be superfluous.</p> <h2>AUTHOR</h2>
<p>Ben Slusky &lt;sluskyb@paranoiacs.org&gt;</p>
<p>This manual page was written by Matthias Urlichs &lt;smurf@debian.org&gt;.</p>
