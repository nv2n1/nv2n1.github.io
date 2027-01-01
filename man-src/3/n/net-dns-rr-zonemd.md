---
title: "Net::DNS::RR::ZONEMD(3)"
name: "net-dns-rr-zonemd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-zonemd/"
description: "Net::DNS::RR::ZONEMD – DNS ZONEMD resource record"
---

<p>Net::DNS::RR::ZONEMD – DNS ZONEMD resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new("example.com. ZONEMD 2018031500 1 1
                FEBE3D4CE2EC2FFA4BA99D46CD69D6D29711E55217057BEE
                7EB1A7B641A47BA7FED2DD5B97AE499FAFA4F22C6BD647DE");</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Zone Message Digest (ZONEMD) resource record.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>serial</h3>
<pre>        $serial = $rr-&gt;serial;
        $rr-&gt;serial( $serial );
</pre>
<p>Unsigned 32-bit integer zone serial number.</p> <h3>scheme</h3>
<pre>        $scheme = $rr-&gt;scheme;
        $rr-&gt;scheme( $scheme );
</pre>
<p>The scheme field is an 8-bit unsigned integer that identifies the methods by which data is collated and presented as input to the hashing function.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The algorithm field is an 8-bit unsigned integer that identifies the cryptographic hash algorithm used to construct the digest.</p> <h3>digest</h3>
<pre>        $digest = $rr-&gt;digest;
        $rr-&gt;digest( $digest );
</pre>
<p>Hexadecimal representation of the digest over the zone content.</p> <h3>digestbin</h3>
<pre>        $digestbin = $rr-&gt;digestbin;
        $rr-&gt;digestbin( $digestbin );
</pre>
<p>Binary representation of the digest over the zone content.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2019 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC8976 &lt;https://iana.org/go/rfc8976&gt;</p>
