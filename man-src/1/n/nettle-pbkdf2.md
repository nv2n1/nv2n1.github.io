---
title: "nettle-pbkdf2(1)"
name: "nettle-pbkdf2"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nettle-pbkdf2/"
description: "nettle-pbkdf2 – Command-line password-based key derivation tool."
---

<p>nettle-pbkdf2 – Command-line password-based key derivation tool.</p> <h2>SYNOPSIS</h2>
<pre><code>nettle-pbkdf2 [OPTIONS] SALT</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nettle-pbkdf2</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>nettle-pbkdf2</b> is a front-end for Nettle's PBKDF2 (Password-Based Key Derivation Function 2) implementation. PBKDF2 applies a pseudo-random function to a passphrase together with a salt, producing a <i>derived key</i> of arbitrary length. By iterating the process many times, feeding the output of each round as the input of the next, brute-force cracking of the password is made to take correspondingly longer time. The use of a salt makes it harder to use dictionaries or rainbow tables. As computers become more powerful, the number of iterations can be increased without changing the rest of the algorithm.</p>
<p>The pseudo-random function used by this tool is currently HMAC-SHA256.</p>
<p>The password is read from standard input and the resulting derived key is written to standard output in groups of 16 hexadecimal digits, unless the --raw option is used. The salt and number of iterations are not included in the output.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-l, --length=<i>length</i></b></dt> 
<dd>Desired output length in octets.</dd> 
<dt><b>--raw</b></dt> 
<dd>Output derived key in raw binary format.</dd> 
<dt><b>--hex-salt</b></dt> 
<dd>Specifies that <i>SALT</i> is provided in hexadecimal format.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1)<b>,</b> <i>https://en.wikipedia.org/wiki/PBKDF2</i></p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Magnus Holmgren &lt;holmgren@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
