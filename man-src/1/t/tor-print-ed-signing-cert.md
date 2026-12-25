---
title: "tor-print-ed-signing-cert(1)"
name: "tor-print-ed-signing-cert"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tor-print-ed-signing-cert/"
description: "tor-print-ed-signing-cert – print expiration date of ed25519 signing certificate"
---

<p>tor-print-ed-signing-cert – print expiration date of ed25519 signing certificate</p> <h2>SYNOPSIS</h2>
<pre><code>tor-print-ed-signing-cert &lt;path to
    ed25519_signing_cert file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>tor-print-ed-signing-cert</b> is utility program for Tor relay operators to check expiration date of ed25519 signing certificate.</p>
<p>Expiration date is printed in three formats:</p>

<p>•Human-readable timestamp, localized to current timezone.</p>

<p>•RFC 1123 timestamp (at GMT timezone).</p>

<p>•Unix time value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tor/">tor</a></b>(1)</p>
<p>https://spec.torproject.org/cert-spec</p> <h2>AUTHOR</h2>
<p><b>Tor Project, Inc.</b></p>
<p>Author.</p>
