---
title: "profanity-tls(1)"
name: "profanity-tls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-tls/"
description: "/tls – the Profanity /tls command."
---

<p>/tls – the Profanity /tls command.</p>
 <h2>DESCRIPTION</h2>
<p>Handle TLS certificates.</p>
 <h2>SYNOPSIS</h2>
<p>/tls allow</p><p>/tls always</p><p>/tls deny</p><p>/tls cert [&lt;fingerprint&gt;]</p><p>/tls trust</p><p>/tls trusted</p><p>/tls revoke &lt;fingerprint&gt;</p><p>/tls certpath</p><p>/tls certpath set &lt;path&gt;</p><p>/tls certpath clear</p><p>/tls certpath default</p><h2>ARGUMENTS</h2>
<p><b>allow</b></p>
<p>Allow connection to continue with TLS certificate.</p>
<p><b>always</b></p>
<p>Always allow connections with TLS certificate.</p>
<p><b>deny</b></p>
<p>Abort connection.</p>
<p><b>cert</b></p>
<p>Show the current TLS certificate.</p>
<p><b>cert &lt;fingerprint&gt;</b></p>
<p>Show details of trusted certificate.</p>
<p><b>trust</b></p>
<p>Add the current TLS certificate to manually trusted certificates.</p>
<p><b>trusted</b></p>
<p>List summary of manually trusted certificates (with '/tls always' or '/tls trust').</p>
<p><b>revoke &lt;fingerprint&gt;</b></p>
<p>Remove a manually trusted certificate.</p>
<p><b>certpath</b></p>
<p>Show the trusted certificate path.</p>
<p><b>certpath set &lt;path&gt;</b></p>
<p>Specify filesystem path containing trusted certificates.</p>
<p><b>certpath clear</b></p>
<p>Clear the trusted certificate path.</p>
<p><b>certpath default</b></p>
<p>Use default system certificate path, if it can be found.</p>
