---
title: "Net::DNS::RR::CAA(3)"
name: "net-dns-rr-caa"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-caa/"
description: "Net::DNS::RR::CAA – DNS CAA resource record"
---

<p>Net::DNS::RR::CAA – DNS CAA resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN CAA flags tag value');</code></pre><h2>DESCRIPTION</h2>
<p>Class for Certification Authority Authorization (CAA) DNS resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>flags</h3>
<pre>        $flags = $rr-&gt;flags;
        $rr-&gt;flags( $flags );
</pre>
<p>Unsigned 8-bit number representing Boolean flags.</p>
<dl> 
<dt>critical</dt> 
<dd> <pre>        $rr-&gt;critical(1);
        if ( $rr-&gt;critical ) {
                ...
        }
    </pre> <p>Issuer critical flag.</p> </dd>
</dl> <h3>tag</h3>
<pre>        $tag = $rr-&gt;tag;
        $rr-&gt;tag( $tag );
</pre>
<p>Property identifier which may contain the characters a-z, A-Z, and 0-9. The tag field must not contain any other characters. Matching of tags is not case sensitive.</p> <h3>value</h3>
<pre>        $value = $rr-&gt;value;
        $rr-&gt;value( $value );
</pre>
<p>A sequence of octets representing the property value. Property values are encoded as binary values and may employ sub-formats.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2013,2015 Dick Franks</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC8659 &lt;https://iana.org/go/rfc8659&gt;</p>
