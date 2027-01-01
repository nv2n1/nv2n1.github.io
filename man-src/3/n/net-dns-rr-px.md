---
title: "Net::DNS::RR::PX(3)"
name: "net-dns-rr-px"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-px/"
description: "Net::DNS::RR::PX – DNS PX resource record"
---

<p>Net::DNS::RR::PX – DNS PX resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name PX preference map822 mapx400');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS X.400 Mail Mapping Information (PX) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>preference</h3>
<pre>        $preference = $rr-&gt;preference;
        $rr-&gt;preference( $preference );
</pre>
<p>A 16 bit integer which specifies the preference given to this RR among others at the same owner. Lower values are preferred.</p> <h3>map822</h3>
<pre>        $map822 = $rr-&gt;map822;
        $rr-&gt;map822( $map822 );
</pre>
<p>A domain name element containing &lt;rfc822-domain&gt;, the RFC822 part of the MIXER Conformant Global Address Mapping.</p> <h3>mapx400</h3>
<pre>        $mapx400 = $rr-&gt;mapx400;
        $rr-&gt;mapx400( $mapx400 );
</pre>
<p>A &lt;domain-name&gt; element containing the value of &lt;x400-in-domain-syntax&gt; derived from the X.400 part of the MIXER Conformant Global Address Mapping.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC2163 &lt;https://iana.org/go/rfc2163&gt;</p>
