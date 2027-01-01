---
title: "skopeo-generate-sigstore-key(1)"
name: "skopeo-generate-sigstore-key"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-generate-sigstore-key/"
description: "skopeo-generate-sigstore-key – Generate a sigstore public/private key pair."
---

<p>skopeo-generate-sigstore-key – Generate a sigstore public/private key pair.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo generate-sigstore-key [options] --output-prefix prefix</code></pre><h2>DESCRIPTION</h2>
<p>Generates a public/private key pair suitable for creating sigstore image signatures. The private key is encrypted with a passphrase; if one is not provided using an option, this command prompts for it interactively.</p>

<p>The private key is written to <i>prefix</i><b>.private</b> . The public key is written to <i>prefix</i><b>.pub</b> .</p>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--output-prefix</b> <i>prefix</i></p>

<p>Mandatory. Path prefix for the output keys (<i>prefix</i><b>.private</b> and <i>prefix</i><b>.pub</b>).</p>

<p><b>--passphrase-file</b> <i>path</i></p>

<p>The passphare to use to encrypt the private key. Only the first line will be read. A passphrase stored in a file is of questionable security if other users can read this file. Do not use this option if at all avoidable.</p>
 <h2>EXAMPLES</h2>
<pre>$ skopeo generate-sigstore-key --output-prefix mykey
</pre>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-copy(1), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Miloslav Trmač mitr@redhat.com ⟨mailto:mitr@redhat.com⟩</p>
