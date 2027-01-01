---
title: "Net::DNS::RR::HIP(3)"
name: "net-dns-rr-hip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-hip/"
description: "Net::DNS::RR::HIP – DNS HIP resource record"
---

<p>Net::DNS::RR::HIP – DNS HIP resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN HIP algorithm hit key servers');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Host Identity Protocol (HIP) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The PK algorithm field indicates the public key cryptographic algorithm and the implied public key field format. The values are those defined for the IPSECKEY algorithm type [RFC4025].</p> <h3>hit</h3>
<pre>        $hit = $rr-&gt;hit;
        $rr-&gt;hit( $hit );
</pre>
<p>The hexadecimal representation of the host identity tag.</p> <h3>hitbin</h3>
<pre>        $hitbin = $rr-&gt;hitbin;
        $rr-&gt;hitbin( $hitbin );
</pre>
<p>The binary representation of the host identity tag.</p> <h3>key</h3>
<pre>        $key = $rr-&gt;key;
        $rr-&gt;key( $key );
</pre>
<p>The MIME Base64 representation of the public key.</p> <h3>keybin</h3>
<pre>        $keybin = $rr-&gt;keybin;
        $rr-&gt;keybin( $keybin );
</pre>
<p>The binary representation of the public key.</p> <h3>servers</h3>
<pre>        @servers = $rr-&gt;servers;
</pre>
<p>Optional list of domain names of rendezvous servers.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009 Olaf Kolkman, NLnet Labs</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC8005 &lt;https://iana.org/go/rfc8005&gt;</p>
