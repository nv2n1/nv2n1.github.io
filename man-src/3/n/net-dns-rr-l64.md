---
title: "Net::DNS::RR::L64(3)"
name: "net-dns-rr-l64"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-l64/"
description: "Net::DNS::RR::L64 – DNS L64 resource record"
---

<p>Net::DNS::RR::L64 – DNS L64 resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN L64 preference locator64');
        $rr = Net::DNS::RR-&gt;new(
                        name       =&gt; 'example.com',
                        type       =&gt; 'L64',
                        preference =&gt; 10,
                        locator64  =&gt; '2001:0DB8:1140:1000'
                        );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS 64-bit Locator (L64) resource records.</p>
<p>The L64 resource record is used to hold 64-bit Locator values for ILNPv6-capable nodes.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>preference</h3>
<pre>        $preference = $rr-&gt;preference;
        $rr-&gt;preference( $preference );
</pre>
<p>A 16 bit unsigned integer in network byte order that indicates the relative preference for this L64 record among other L64 records associated with this owner name. Lower values are preferred over higher values.</p> <h3>locator64</h3>
<pre> $locator64 = $rr-&gt;locator64;
</pre>
<p>The Locator64 field is an unsigned 64-bit integer in network byte order that has the same syntax and semantics as a 64-bit IPv6 routing prefix.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2012 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC6742 &lt;https://iana.org/go/rfc6742&gt;</p>
