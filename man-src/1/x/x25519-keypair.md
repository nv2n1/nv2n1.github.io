---
title: "x25519-keypair(1)"
name: "x25519-keypair"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x25519-keypair/"
description: "x25519-keypair – Shared-secret generation for Alice:"
---

<h3>NAME</h3>
<p>x25519-cli - command-line interface for the lib25519 implementation of the X25519 encryption system</p> <h3>SYNOPSIS</h3>
<p>Key generation:</p>
<dl> 
 
<dd> <pre>x25519-keypair 5&gt;publickey 9&gt;secretkey
    </pre> </dd>
</dl>
<p>Shared-secret generation for Alice:</p>
<dl> 
 
<dd> <pre>x25519-dh 8&lt;alicesecret 4&lt;bobpublic 7&gt;sharedsecret
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>lib25519 is an implementation of the X25519 encryption system and the Ed25519 signature system. The command-line interface for lib25519 provides two X25519 tools, documented here, and three Ed25519 tools, documented separately.</p>
<p>Each tool exits nonzero on failure (e.g., running out of memory), 0 on success.</p>
<p>These tools allow lib25519 to be easily used from shell scripts. Other languages can also use lib25519 via these tools, but languages typically have good support for FFI and can use the C interface directly.</p> <h3>KEY GENERATION</h3>
<p>Alice runs the x25519-keypair command. This command randomly generates Alice’s secret key and Alice’s corresponding public key. It writes the public key to file descriptor 5, and then writes the secret key to file descriptor 9.</p> <h3>SHARED-SECRET GENERATION</h3>
<p>Alice runs the x25519-dh command. This command reads Alice’s secret key from file descriptor 8. It then reads Bob’s public key from file descriptor 4. It then writes a secret shared between Alice and Bob to file descriptor 7.</p> <h3>SEE ALSO</h3>
<p><b>ed25519-cli</b>(1), <b>lib25519</b>(3)</p>
