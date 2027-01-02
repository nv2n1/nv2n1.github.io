---
title: "mceliece6688128pcf-keypair(1)"
name: "mceliece6688128pcf-keypair"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mceliece6688128pcf-keypair/"
description: "mceliece6688128pcf-keypair – Encapsulation (for, e.g., mceliece6960119):"
---

<h3>NAME</h3>
<p>mceliece - command-line interface for the libmceliece implementation of the Classic McEliece cryptosystem</p> <h3>SYNOPSIS</h3>
<p>Key generation (for, e.g., mceliece6960119):</p>
<dl> 
 
<dd> <pre>mceliece6960119-keypair 5&gt;publickey 9&gt;secretkey
    </pre> </dd>
</dl>
<p>Encapsulation (for, e.g., mceliece6960119):</p>
<dl> 
 
<dd> <pre>mceliece6960119-enc &gt;ciphertext 7&gt;sessionkey 4&lt;publickey
    </pre> </dd>
</dl>
<p>Decapsulation (for, e.g., mceliece6960119):</p>
<dl> 
 
<dd> <pre>mceliece6960119-dec 7&gt;sessionkey &lt;ciphertext 8&lt;secretkey
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>libmceliece is an implementation of the <a href="https://classic.mceliece.org">Classic McEliece</a> cryptosystem. The command-line interface for libmceliece provides the following command-line tools:</p>
<dl> 
 
<dd> <pre>mceliece{6960119,6688128,8192128,460896,348864}-keypair
mceliece{6960119,6688128,8192128,460896,348864}f-keypair
mceliece{6960119,6688128,8192128,460896,348864}-enc
mceliece{6960119,6688128,8192128,460896,348864}-dec
    </pre> </dd>
</dl>
<p>Each tool exits 0 on success, nonzero on failure.</p>
<p>These tools allow libmceliece to be easily used from shell scripts. Other languages can also use libmceliece via these tools, but languages typically have good support for FFI and can use the C interface directly.</p>
<p>The details below use mceliece6960119 as an example.</p> <h3>KEY GENERATION</h3>
<p>Alice runs the mceliece6960119-keypair command. This command randomly generates Alice’s secret key and Alice’s corresponding public key. It writes the public key to file descriptor 5, and then writes the secret key to file descriptor 9.</p>
<p>The mceliece6960119f-keypair command is internally more complicated than the mceliece6960119-keypair command but provides faster key generation. The commands are interoperable.</p> <h3>ENCAPSULATION</h3>
<p>Bob runs the mceliece6960119-enc command. This command reads Alice’s public key from file descriptor 4. It randomly generates a ciphertext and the corresponding session key. It writes the ciphertext to stdout, and then writes the session key to file descriptor 7.</p> <h3>DECAPSULATION</h3>
<p>Alice runs the mceliece6960119-dec command. This command reads Alice’s secret key from file descriptor 8, and then reads a ciphertext from stdin. It computes the corresponding session key, which it writes to file descriptor 7.</p> <h3>SEE ALSO</h3>
<p><b>mceliece</b>(3)</p>
