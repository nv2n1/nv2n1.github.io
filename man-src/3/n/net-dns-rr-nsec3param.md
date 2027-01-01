---
title: "Net::DNS::RR::NSEC3PARAM(3)"
name: "net-dns-rr-nsec3param"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-nsec3param/"
description: "Net::DNS::RR::NSEC3PARAM – DNS NSEC3PARAM resource record"
---

<p>Net::DNS::RR::NSEC3PARAM – DNS NSEC3PARAM resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name NSEC3PARAM algorithm flags iterations salt');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNSSEC NSEC3PARAM resource records.</p>
<p>The NSEC3PARAM RR contains the NSEC3 parameters (hash algorithm, flags, iterations and salt) needed to calculate hashed ownernames.</p>
<p>The presence of an NSEC3PARAM RR at a zone apex indicates that the specified parameters may be used by authoritative servers to choose an appropriate set of NSEC3 records for negative responses.</p>
<p>The NSEC3PARAM RR is not used by validators or resolvers.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The 8-bit algorithm field is represented as an unsigned decimal integer.</p> <h3>flags</h3>
<pre>        $flags = $rr-&gt;flags;
        $rr-&gt;flags( $flags );
</pre>
<p>The Flags field is an unsigned decimal integer interpreted as eight concatenated Boolean values.</p> <h3>iterations</h3>
<pre>        $iterations = $rr-&gt;iterations;
        $rr-&gt;iterations( $iterations );
</pre>
<p>The Iterations field is represented as an unsigned decimal integer. The value is between 0 and 65535, inclusive.</p> <h3>salt</h3>
<pre>        $salt = $rr-&gt;salt;
        $rr-&gt;salt( $salt );
</pre>
<p>The Salt field is represented as a contiguous sequence of hexadecimal digits. A &quot;-&quot; (unquoted) is used in string format to indicate that the salt field is absent.</p> <h3>saltbin</h3>
<pre>        $saltbin = $rr-&gt;saltbin;
        $rr-&gt;saltbin( $saltbin );
</pre>
<p>The Salt field as a sequence of octets.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2007,2008 NLnet Labs. Author Olaf M. Kolkman</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR <b>RFC5155</b>(4) &lt;https://iana.org/go/rfc5155#section-4&gt;</p>
