---
title: "Net::DNS::RR::L32(3)"
name: "net-dns-rr-l32"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-l32/"
description: "Net::DNS::RR::L32 – DNS L32 resource record"
---

<p>Net::DNS::RR::L32 – DNS L32 resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN L32 preference locator32');
        $rr = Net::DNS::RR-&gt;new(
                        name       =&gt; 'example.com',
                        type       =&gt; 'L32',
                        preference =&gt; 10,
                        locator32  =&gt; '10.1.02.0'
                        );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS 32-bit Locator (L32) resource records.</p>
<p>The L32 resource record is used to hold 32-bit Locator values for ILNPv4-capable nodes.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>preference</h3>
<pre>        $preference = $rr-&gt;preference;
        $rr-&gt;preference( $preference );
</pre>
<p>A 16 bit unsigned integer in network byte order that indicates the relative preference for this L32 record among other L32 records associated with this owner name. Lower values are preferred over higher values.</p> <h3>locator32</h3>
<pre> $locator32 = $rr-&gt;locator32;
</pre>
<p>The Locator32 field is an unsigned 32-bit integer in network byte order that has the same syntax and semantics as a 32-bit IPv4 routing prefix.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2012 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC6742 &lt;https://iana.org/go/rfc6742&gt;</p>
