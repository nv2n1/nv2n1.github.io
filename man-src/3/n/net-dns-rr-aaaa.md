---
title: "Net::DNS::RR::AAAA(3)"
name: "net-dns-rr-aaaa"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-aaaa/"
description: "Net::DNS::RR::AAAA – DNS AAAA resource record"
---

<p>Net::DNS::RR::AAAA – DNS AAAA resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN AAAA address');
        $rr = Net::DNS::RR-&gt;new(
                        name    =&gt; 'example.com',
                        type    =&gt; 'AAAA',
                        address =&gt; '2001:DB8::8:800:200C:417A'
                        );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS IPv6 Address (AAAA) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>address</h3>
<pre>        $IPv6_address = $rr-&gt;address;
</pre>
<p>Returns the text representation of the IPv6 address.</p> <h3>address_long</h3>
<pre>        $IPv6_address = $rr-&gt;address_long;
</pre>
<p>Returns the text representation specified in RFC3513, 2.2(1).</p> <h3>address_short</h3>
<pre>        $IPv6_address = $rr-&gt;address_short;
</pre>
<p>Returns the textual form of address recommended by RFC5952.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>Portions Copyright (c)2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2012 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC3596 &lt;https://iana.org/go/rfc3596&gt;</p>
