---
title: "Net::DNS::SEC::EdDSA(3)"
name: "net-dns-sec-eddsa"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-sec-eddsa/"
description: "Net::DNS::SEC::EdDSA – DNSSEC EdDSA digital signature algorithm"
---

<p>Net::DNS::SEC::EdDSA – DNSSEC EdDSA digital signature algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        require Net::DNS::SEC::EdDSA;
        $signature = Net::DNS::SEC::EdDSA-&gt;sign( $sigdata, $private );
        $validated = Net::DNS::SEC::EdDSA-&gt;verify( $sigdata, $keyrr, $sigbin );</code></pre><h2>DESCRIPTION</h2>
<p>Implementation of EdDSA Edwards curve digital signature generation and verification procedures.</p> <h3>sign</h3>
<pre>        $signature = Net::DNS::SEC::EdDSA-&gt;sign( $sigdata, $private );
</pre>
<p>Generates the wire-format signature from the sigdata octet string and the appropriate private key object.</p> <h3>verify</h3>
<pre>        $validated = Net::DNS::SEC::EdDSA-&gt;verify( $sigdata, $keyrr, $signature );
</pre>
<p>Verifies the signature over the sigdata octet string using the specified public key resource record.</p> <h2>ACKNOWLEDGMENT</h2>
<p>Thanks are due to Eric Young and the many developers and contributors to the OpenSSL cryptographic library.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2014,2018 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::DNS, Net::DNS::SEC, RFC8032, RFC8080, OpenSSL &lt;http://www.openssl.org/docs&gt;</p>
