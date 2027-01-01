---
title: "Net::DNS::RR::LP(3)"
name: "net-dns-rr-lp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-lp/"
description: "Net::DNS::RR::LP – DNS LP resource record"
---

<p>Net::DNS::RR::LP – DNS LP resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN LP preference FQDN');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Locator Pointer (LP) resource records.</p>
<p>The LP DNS resource record (RR) is used to hold the name of a subnetwork for ILNP. The name is an FQDN which can then be used to look up L32 or L64 records. LP is, effectively, a Locator Pointer to L32 and/or L64 records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>preference</h3>
<pre>        $preference = $rr-&gt;preference;
        $rr-&gt;preference( $preference );
</pre>
<p>A 16 bit unsigned integer in network byte order that indicates the relative preference for this LP record among other LP records associated with this owner name. Lower values are preferred over higher values.</p> <h3>FQDN, fqdn</h3> <h3>target</h3>
<pre>        $target = $rr-&gt;target;
        $rr-&gt;target( $target );
</pre>
<p>The FQDN field contains the DNS target name that is used to reference L32 and/or L64 records.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2012 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC6742 &lt;https://iana.org/go/rfc6742&gt;</p>
