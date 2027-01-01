---
title: "clevis-encrypt-file(1)"
name: "clevis-encrypt-file"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-encrypt-file/"
description: "clevis-encrypt-file – Encrypts using a file policy"
---

<p>clevis-encrypt-file – Encrypts using a file policy</p> <h2>SYNOPSIS</h2>
<pre><code>clevis encrypt file CONFIG &lt; PT &gt; JWE</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis encrypt file</b> command encrypts using a file policy. Its only argument is the JSON configuration object.</p>
<p>Encrypting data using the file pin works like this:</p>
 <pre>$ clevis encrypt file '{&quot;name&quot;:&quot;/path/to/file&quot;}' &lt; PT &gt; JWE</pre> <p>The given file must not exist yet.</p>
<p>To decrypt the data, just pass it to the <b>clevis decrypt</b> command:</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <h2>CONFIG</h2>
<p>This command uses the following configuration properties:</p>

<p>•<b>name</b> (string) : The name to the file where the jwk is stored (REQUIRED)</p> <h2>BUGS</h2>
<p>Requires that directories for that file already exist.</p>
<p>Rather for educational purposes.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-decrypt</b><i>(1)</i><b> &lt;clevis-decrypt.1.adoc&gt;</b></p>
