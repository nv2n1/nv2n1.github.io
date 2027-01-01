---
title: "Net::DNS::RR::IPSECKEY(3)"
name: "net-dns-rr-ipseckey"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-ipseckey/"
description: "Net::DNS::RR::IPSECKEY – DNS IPSECKEY resource record"
---

<p>Net::DNS::RR::IPSECKEY – DNS IPSECKEY resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IPSECKEY precedence gatetype algorithm gateway key');</code></pre><h2>DESCRIPTION</h2>
<p>DNS IPSEC Key Storage (IPSECKEY) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>precedence</h3>
<pre>        $precedence = $rr-&gt;precedence;
        $rr-&gt;precedence( $precedence );
</pre>
<p>This is an 8-bit precedence for this record. Gateways listed in IPSECKEY records with lower precedence are to be attempted first.</p> <h3>gatetype</h3>
<pre>        $gatetype = $rr-&gt;gatetype;
</pre>
<p>The gateway type field indicates the format of the information that is stored in the gateway field.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The algorithm type field identifies the public keys cryptographic algorithm and determines the format of the public key field.</p> <h3>gateway</h3>
<pre>        $gateway = $rr-&gt;gateway;
        $rr-&gt;gateway( $gateway );
</pre>
<p>The gateway field indicates a gateway to which an IPsec tunnel may be created in order to reach the entity named by this resource record.</p> <h3>pubkey</h3> <h3>key</h3>
<pre>        $key = $rr-&gt;key;
        $rr-&gt;key( $key );
</pre>
<p>Base64 representation of the optional public key block for the resource record.</p> <h3>keybin</h3>
<pre>        $keybin = $rr-&gt;keybin;
        $rr-&gt;keybin( $keybin );
</pre>
<p>Binary representation of the public key block for the resource record.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2007 Olaf Kolkman, NLnet Labs.</p>
<p>Portions Copyright (c)2012,2015 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC4025 &lt;https://iana.org/go/rfc4025&gt;</p>
