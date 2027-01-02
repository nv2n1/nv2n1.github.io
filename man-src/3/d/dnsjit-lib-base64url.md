---
title: "dnsjit.lib.base64url(3)"
name: "dnsjit-lib-base64url"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-base64url/"
description: "dnsjit.lib.base64url – Utility library to convert data to base64url format"
---

<p>dnsjit.lib.base64url – Utility library to convert data to base64url format</p> <h2>SYNOPSIS</h2>
<pre><code>local base64url = require("dnsjit.lib.base64url")</code></pre><h3>Encoding and decoding lua strings</h3><pre><code>local encoded = base64url.encode("abcd")
local decoded = base64url.decode(encoded)</code></pre><h3>Encoding C byte arrays</h3><pre><code>local pl -- pl is core.object.payload
local encoded = base64url.encode(pl.payload, pl.len)</code></pre><h2>DESCRIPTION</h2>
<p>Encode and decode data to/from base64url format.</p> <h3>Functions</h3>
<dl> 
<dt><b>Base64Url.encode</b>(data, data_len)</dt> 
<dd>Encode lua string or C byte array to base64url representation. The input string may contain non-printable characters. <p><b>data_len</b> is length of the input data (optional for lua strings, required for C byte arrays).</p> </dd> 
<dt><b>Base64Url.decode</b>(data)</dt> 
<dd>Decode a base64url encoded lua string. The output string may contain non-printable characters.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.payload</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
