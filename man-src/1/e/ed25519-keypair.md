---
title: "ed25519-keypair(1)"
name: "ed25519-keypair"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ed25519-keypair/"
description: "ed25519-keypair – Signature generation:"
---

<h3>NAME</h3>
<p>ed25519-cli - command-line interface for the lib25519 implementation of the Ed25519 signature system</p> <h3>SYNOPSIS</h3>
<p>Key generation:</p>
<dl> 
 
<dd> <pre>ed25519-keypair 5&gt;publickey 9&gt;secretkey
    </pre> </dd>
</dl>
<p>Signature generation:</p>
<dl> 
 
<dd> <pre>ed25519-sign 8&lt;secretkey &lt;message &gt;signedmessage
    </pre> </dd>
</dl>
<p>Signature verification and message recovery:</p>
<dl> 
 
<dd> <pre>ed25519-open 4&lt;publickey &lt;signedmessage &gt;message
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>lib25519 is an implementation of the X25519 encryption system and the Ed25519 signature system. The command-line interface for lib25519 provides three Ed25519 tools, documented here, and two X25519 tools, documented separately.</p>
<p>Each tool exits nonzero on failure (e.g., running out of memory), 0 on success.</p>
<p>These tools allow lib25519 to be easily used from shell scripts. Other languages can also use lib25519 via these tools, but languages typically have good support for FFI and can use the C interface directly.</p> <h3>KEY GENERATION</h3>
<p>Alice runs the ed25519-keypair command. This command randomly generates Alice’s secret key and Alice’s corresponding public key. It writes the public key to file descriptor 5, and then writes the secret key to file descriptor 9.</p> <h3>SIGNATURE GENERATION</h3>
<p>Alice runs the ed25519-sign command. This command reads Alice’s secret key from file descriptor 8. It then reads a message (into memory) from standard input (file descriptor 0). It signs the message using Alice’s secret key, and then writes the signed message to standard output (file descriptor 1).</p> <h3>SIGNATURE VERIFICATION AND MESSAGE RECOVERY</h3>
<p>Bob runs the ed25519-open command. This command reads Alice’s public key from file descriptor 4. It then reads a signed message (into memory) from standard input (file descriptor 0). It verifies the signed message using Alice’s public key, and then writes the verified message to standard output (file descriptor 1).</p>
<p>For ed25519-open, exit code 100 specifically indicates an invalid signature; retrying on the same input will then always fail. In this case, ed25519-open produces an empty output.</p> <h3>SEE ALSO</h3>
<p><b>x25519-cli</b>(1), <b>lib25519</b>(3)</p>
