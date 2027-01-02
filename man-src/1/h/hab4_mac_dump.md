---
title: "hab4_mac_dump(1)"
name: "hab4_mac_dump"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hab4_mac_dump/"
description: "hab4_mac_dump – get MAC offset and size from HABv4 CSF binaries for encrypted boot on NXP i.MX processors"
---

<p>hab4_mac_dump – get MAC offset and size from HABv4 CSF binaries for encrypted boot on NXP i.MX processors</p> <h2>SYNOPSIS</h2>
<pre><code>hab4_mac_dump file</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>hab4_mac_dump</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5.3 and NXP Application Note AN12056. The user guide and the application note can be obtained from www.nxp.com and are excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>hab4_mac_dump</b> searches the HAB_TAG_MAC tag in Command Sequence Files (CSF) to determine Message Authentication Code (MAC) offset and size in a HABv4 CSF binary and prints them as key-value pairs to stdout.</p>
<p>This information is required to copy the Nonce/MAC from a CSF output binary from a encrypting <b>cst</b> run into the binary resulting from a subsequent signing <b>cst</b> run. See NXP AN12056, section A.3.1 for details on this process.</p> <h2>SEE ALSO</h2>
<p><b>cst</b>(1)</p>
