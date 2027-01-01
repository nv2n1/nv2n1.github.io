---
title: "Net::DNS::RR::EUI48(3)"
name: "net-dns-rr-eui48"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-eui48/"
description: "Net::DNS::RR::EUI48 – DNS EUI48 resource record"
---

<p>Net::DNS::RR::EUI48 – DNS EUI48 resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN EUI48 address');
        $rr = Net::DNS::RR-&gt;new(
                        name    =&gt; 'example.com',
                        type    =&gt; 'EUI48',
                        address =&gt; '00-00-5e-00-53-2a'
                        );</code></pre><h2>DESCRIPTION</h2>
<p>DNS resource records for 48-bit Extended Unique Identifier (EUI48).</p>
<p>The EUI48 resource record is used to represent IEEE Extended Unique Identifiers used in various layer-2 networks, ethernet for example.</p>
<p>EUI48 addresses SHOULD NOT be published in the public DNS. RFC7043 describes potentially severe privacy implications resulting from indiscriminate publication of link-layer addresses in the DNS.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>address The address field is a 6-octet layer-2 address in network byte order.</h3>
<p>The presentation format is hexadecimal separated by &quot;-&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2013 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC7043 &lt;https://iana.org/go/rfc7043&gt;</p>
