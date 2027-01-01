---
title: "Net::DNS::RR::TKEY(3)"
name: "net-dns-rr-tkey"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-tkey/"
description: "Net::DNS::RR::TKEY – DNS TKEY resource record"
---

<p>Net::DNS::RR::TKEY – DNS TKEY resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = new Net::DNS::RR('example.com IN TKEY ... ');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS TSIG Key (TKEY) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The algorithm name is in the form of a domain name with the same meaning as in [RFC 2845]. The algorithm determines how the secret keying material agreed to using the TKEY RR is actually used to derive the algorithm specific key.</p> <h3>inception</h3>
<pre>        $inception = $rr-&gt;inception;
        $rr-&gt;inception( $inception );
</pre>
<p>Time expressed as the number of non-leap seconds modulo 2**32 since the beginning of January 1970 GMT.</p> <h3>expiration</h3>
<pre>        $expiration = $rr-&gt;expiration;
        $rr-&gt;expiration( $expiration );
</pre>
<p>Time expressed as the number of non-leap seconds modulo 2**32 since the beginning of January 1970 GMT.</p> <h3>mode</h3>
<pre>        $mode = $rr-&gt;mode;
        $rr-&gt;mode( $mode );
</pre>
<p>The mode field specifies the general scheme for key agreement or the purpose of the TKEY DNS message, as defined in [RFC2930(2.5)].</p> <h3>error</h3>
<pre>        $error = $rr-&gt;error;
        $rr-&gt;error( $error );
</pre>
<p>The error code field is an extended RCODE.</p> <h3>key</h3>
<pre>        $key = $rr-&gt;key;
        $rr-&gt;key( $key );
</pre>
<p>Sequence of octets representing the key exchange data. The meaning of this data depends on the mode.</p> <h3>other</h3>
<pre>        $other = $rr-&gt;other;
        $rr-&gt;other( $other );
</pre>
<p>Content not defined in the [RFC2930] specification but may be used in future extensions.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2000 Andrew Tridgell.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC2930 &lt;https://iana.org/go/rfc2930&gt;</p>
