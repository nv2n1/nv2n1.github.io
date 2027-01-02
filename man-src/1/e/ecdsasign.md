---
title: "ecdsasign(1)"
name: "ecdsasign"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecdsasign/"
description: "ecdsasign – ECDSA document signing"
---

<p>ecdsasign – ECDSA document signing</p> <h2>SYNOPSIS</h2>
<pre><code>ecdsasign document.txt &lt; filewithsecret [-s] [-p] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>ecdsautils reads the secret from stdin and signs a single document passed as an argument. The document is changed in that the signature is added at the bottom of the file, separated by a dashed line. Multiple individuals can sign a single document. display this short help and exit</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ecdsakeygen</b> is in the source at https://github.com/tcatm/ecdsautils</p> <h2>AUTHOR</h2>
<p>Nils Schneider</p>
