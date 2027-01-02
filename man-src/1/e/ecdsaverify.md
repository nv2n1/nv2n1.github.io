---
title: "ecdsaverify(1)"
name: "ecdsaverify"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecdsaverify/"
description: "ecdsaverify – ECDSA verification"
---

<p>ecdsaverify – ECDSA verification</p> <h2>SYNOPSIS</h2>
<pre><code>ecdsaverify [-s signature] [-p pubkey] [-n num] file</code></pre><h2>DESCRIPTION</h2>
<p>ecdsaverify takes a file that was signed and decides if that signatures was possibly created with a particular public key. The signature may be provided at the bottom of the file already or it is passed via the -s attribute.</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>signature, particularly useful for binary files to pass separately</dd> 
<dt><b>-p</b></dt> 
<dd>public key</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ecdsakeygen</b> is in the source at https://github.com/tcatm/ecdsautils</p> <h2>AUTHOR</h2>
<p>Nils Schneider</p>
