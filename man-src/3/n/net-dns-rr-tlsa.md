---
title: "Net::DNS::RR::TLSA(3)"
name: "net-dns-rr-tlsa"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-tlsa/"
description: "Net::DNS::RR::TLSA – DNS TLSA resource record"
---

<p>Net::DNS::RR::TLSA – DNS TLSA resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name TLSA usage selector matchingtype certificate');</code></pre><h2>DESCRIPTION</h2>
<p>The Transport Layer Security Authentication (TLSA) DNS resource record is used to associate a TLS server certificate or public key with the domain name where the record is found, forming a &quot;TLSA certificate association&quot;. The semantics of how the TLSA RR is interpreted are described in RFC6698.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>usage</h3>
<pre>        $usage = $rr-&gt;usage;
        $rr-&gt;usage( $usage );
</pre>
<p>8-bit integer value which specifies the provided association that will be used to match the certificate presented in the TLS handshake.</p> <h3>selector</h3>
<pre>        $selector = $rr-&gt;selector;
        $rr-&gt;selector( $selector );
</pre>
<p>8-bit integer value which specifies which part of the TLS certificate presented by the server will be matched against the association data.</p> <h3>matchingtype</h3>
<pre>        $matchingtype = $rr-&gt;matchingtype;
        $rr-&gt;matchingtype( $matchingtype );
</pre>
<p>8-bit integer value which specifies how the certificate association is presented.</p> <h3>certificate</h3> <h3>cert</h3>
<pre>        $cert = $rr-&gt;cert;
        $rr-&gt;cert( $cert );
</pre>
<p>Hexadecimal representation of the certificate data.</p> <h3>certbin</h3>
<pre>        $certbin = $rr-&gt;certbin;
        $rr-&gt;certbin( $certbin );
</pre>
<p>Binary representation of the certificate data.</p> <h3>babble</h3>
<pre>        print $rr-&gt;babble;
</pre>
<p>The <b>babble()</b> method returns the 'BubbleBabble' representation of the digest if the Digest::BubbleBabble package is available, otherwise an empty string is returned.</p>
<p>BubbleBabble represents a message digest as a string of plausible words, to make the digest easier to verify. The &quot;words&quot; are not necessarily real words, but they look more like words than a string of hex characters.</p>
<p>The 'BubbleBabble' string is appended as a comment when the string method is called.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2012 Willem Toorop, NLnet Labs.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC6698 &lt;https://iana.org/go/rfc6698&gt;</p>
