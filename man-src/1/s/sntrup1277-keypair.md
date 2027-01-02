---
title: "sntrup1277-keypair(1)"
name: "sntrup1277-keypair"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sntrup1277-keypair/"
description: "sntrup1277-keypair – Encapsulation (for, e.g., sntrup1277):"
---

<h3>NAME</h3>
<p>sntrup - command-line interface for the libntruprime implementation of the Streamlined NTRU Prime cryptosystem</p> <h3>SYNOPSIS</h3>
<p>Key generation (for, e.g., sntrup1277):</p>
<dl> 
 
<dd> <pre>sntrup1277-keypair 5&gt;publickey 9&gt;secretkey
    </pre> </dd>
</dl>
<p>Encapsulation (for, e.g., sntrup1277):</p>
<dl> 
 
<dd> <pre>sntrup1277-enc &gt;ciphertext 7&gt;sessionkey 4&lt;publickey
    </pre> </dd>
</dl>
<p>Decapsulation (for, e.g., sntrup1277):</p>
<dl> 
 
<dd> <pre>sntrup1277-dec 7&gt;sessionkey &lt;ciphertext 8&lt;secretkey
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>libntruprime is an implementation of the <a href="https://ntruprime.cr.yp.to">Streamlined NTRU Prime</a> cryptosystem. The command-line interface for libntruprime provides the following command-line tools:</p>
<dl> 
 
<dd> <pre>sntrup{653,761,857,953,1013,1277}-keypair
sntrup{653,761,857,953,1013,1277}-enc
sntrup{653,761,857,953,1013,1277}-dec
    </pre> </dd>
</dl>
<p>Each tool exits 0 on success, nonzero on failure.</p>
<p>These tools allow libntruprime to be easily used from shell scripts. Other languages can also use libntruprime via these tools, but languages typically have good support for FFI and can use the C interface directly.</p>
<p>The details below use sntrup1277 as an example.</p> <h3>KEY GENERATION</h3>
<p>Alice runs the sntrup1277-keypair command. This command randomly generates Alice’s secret key and Alice’s corresponding public key. It writes the public key to file descriptor 5, and then writes the secret key to file descriptor 9.</p> <h3>ENCAPSULATION</h3>
<p>Bob runs the sntrup1277-enc command. This command reads Alice’s public key from file descriptor 4. It randomly generates a ciphertext and the corresponding session key. It writes the ciphertext to stdout, and then writes the session key to file descriptor 7.</p> <h3>DECAPSULATION</h3>
<p>Alice runs the sntrup1277-dec command. This command reads Alice’s secret key from file descriptor 8, and then reads a ciphertext from stdin. It computes the corresponding session key, which it writes to file descriptor 7.</p> <h3>SEE ALSO</h3>
<p><b>sntrup</b>(3)</p>
