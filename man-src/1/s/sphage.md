---
title: "sphage(1)"
name: "sphage"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sphage/"
description: "sphage – converts 32 bytes binary data into an age(1) keypair"
---

<p>sphage – converts 32 bytes binary data into an <a href="/docs/linux/man/1-age/">age</a>(1) keypair</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>echo &quot;32 byte high-entropy string.....&quot; | sphage privkey &gt;/tmp/privatekey
echo &quot;32 byte high-entropy string.....&quot; | sphage pubkey &gt;/tmp/pubkey
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>sphage converts the raw output of sphinx(1) into a cryptographic key pair compatible with <a href="https://age-encryption.org">age</a>. It can also convert an age secret key into its corresponding age public key. This enables integration between SPHINX and age-based encryption workflows for sophisticated secrets management setups.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1)</p>
