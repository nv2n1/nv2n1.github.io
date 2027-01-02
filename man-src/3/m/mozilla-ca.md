---
title: "Mozilla::CA(3)"
name: "mozilla-ca"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mozilla-ca/"
description: "Mozilla::CA – Mozilla's CA cert bundle in PEM format"
---

<p>Mozilla::CA – Mozilla's CA cert bundle in PEM format</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Socket::SSL;
    use Mozilla::CA;
    my $host = "www.paypal.com";
    my $client = IO::Socket::SSL-&gt;new(
        PeerHost =&gt; "$host:443",
        SSL_verify_mode =&gt; 0x02,
        SSL_ca_file =&gt; Mozilla::CA::SSL_ca_file(),
    )
        || die "Can't connect: $@";
    $client-&gt;verify_hostname($host, "http")
        || die "hostname verification failure";</code></pre><h2>DESCRIPTION</h2>
<p>Mozilla::CA provides a copy of Mozilla's bundle of Certificate Authority certificates in a form that can be consumed by modules and libraries based on OpenSSL.</p>
<p>The module provide a single function:</p>
<dl> 
<dt><b>SSL_ca_file()</b></dt> 
<dd>Returns the absolute path to the Mozilla's CA cert bundle PEM file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://curl.haxx.se/docs/caextract.html&gt;</p> <h2>LICENSE</h2>
<p>For the bundled Mozilla CA PEM file the following applies:</p>

<p>This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/.</p>
<p>The Mozilla::CA distribution itself is available under the same license.</p>
