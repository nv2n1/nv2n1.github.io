---
title: "Net::DNS::RR::CERT(3)"
name: "net-dns-rr-cert"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-cert/"
description: "Net::DNS::RR::CERT – DNS CERT resource record"
---

<p>Net::DNS::RR::CERT – DNS CERT resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN CERT certtype keytag algorithm cert');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Certificate (CERT) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>certtype</h3>
<pre>        $certtype = $rr-&gt;certtype;
</pre>
<p>Returns the certtype code for the certificate (in numeric form).</p> <h3>keytag</h3>
<pre>        $keytag = $rr-&gt;keytag;
        $rr-&gt;keytag( $keytag );
</pre>
<p>Returns the key tag for the public key in the certificate</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
</pre>
<p>Returns the algorithm used by the certificate (in numeric form).</p> <h3>certificate</h3> <h3>certbin</h3>
<pre>        $certbin = $rr-&gt;certbin;
        $rr-&gt;certbin( $certbin );
</pre>
<p>Binary representation of the certificate.</p> <h3>cert</h3>
<pre>        $cert = $rr-&gt;cert;
        $rr-&gt;cert( $cert );
</pre>
<p>Base64 representation of the certificate.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2002 VeriSign, Mike Schiraldi</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC4398 &lt;https://iana.org/go/rfc4398&gt;</p>
<p>Algorithm Numbers &lt;https://iana.org/assignments/dns-sec-alg-numbers&gt;</p>
