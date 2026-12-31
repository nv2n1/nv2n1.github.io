---

title: "tarsnap-keyregen(1)"
name: "tarsnap-keyregen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tarsnap-keyregen/"
description: "tarsnap-keyregen – generate a key file for use with tarsnap-recrypt(1)"
---

<p><code>tarsnap-keyregen</code> – generate a key file for use with <a href="/docs/linux/man/1-tarsnap-recrypt/">tarsnap-recrypt</a>(1)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tarsnap-keyregen</code></td> <td><code>--keyfile</code> <var>key-file</var> <code>--oldkey</code> <var>old-key-file</var> <code>--user</code> <var>user-name</var> <code>--machine</code> <var>machine-name</var> [<code>--passphrased</code>] [<code>--passphrase-mem</code> <var>maxmem</var>] [<code>--passphrase-time</code> <var>maxtime</var>]</td> </tr>
</table><table> <tr> <td><code>tarsnap-keyregen</code></td> <td><code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tarsnap-keyregen</code> generates a set of cryptographic keys which are compatible with an existing set of cryptographic keys, registers with the tarsnap server, and writes a key file for use with <a href="/docs/linux/man/1-tarsnap-recrypt/">tarsnap-recrypt</a>(1) and <a href="/docs/linux/man/1-tarsnap/">tarsnap</a>(1). The term &quot;compatible&quot; here means that it is possible to re-encrypt archives stored with the first set of keys to be stored with the second set of keys. This is required because Tarsnap has some keys which need to stay the same when re-encrypting data; otherwise, existing archives will become unreadable and cannot be used for deduplication.</p>
<p>The <code>--keyfile</code> <var>key-file</var> option specifies the name of the file in which to write the newly-generated keys. The <code>--oldkey</code> <var>old-key-file</var> option specifies the name of the file containing the old keys. The <code>--user</code> <var>user-name</var> option specifies the name (i.e. email address) of the Tarsnap account. The <code>--machine</code> <var>machine-name</var> option specifies a name which will be displayed in accounting reports so that you can see how much data each machine is storing.</p>
<p>If the <code>--passphrased</code> option is specified, the user will be prompted to enter a passphrase (twice) to be used to encrypt the key file.</p>
<p>If the <code>--passphrase-mem</code> <var>maxmem</var> option is specified, a maximum of <var>maxmem</var> bytes of RAM will be used in the scrypt key derivation function to encrypt the key file; it may be necessary to set this option if a key file is being generated on a system with far more RAM than the system on which the key file will be used.</p>
<p>If the <code>--passphrase-time</code> <var>maxtime</var> option is specified, a maximum of approximately <var>maxtime</var> seconds will be used in the scrypt key derivation function to encrypt the key file.</p>
<p>The <code>--version</code> option prints the version number of <code>tarsnap-keyregen</code>, then exits.</p>
