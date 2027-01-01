---
title: "Net::DNS::RR::DHCID(3)"
name: "net-dns-rr-dhcid"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-dhcid/"
description: "Net::DNS::RR::DHCID – DNS DHCID resource record"
---

<p>Net::DNS::RR::DHCID – DNS DHCID resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('client.example.com. DHCID ( AAAB
                xLmlskllE0MVjd57zHcWmEH3pCQ6VytcKD//7es/deY= )');
        $rr = Net::DNS::RR-&gt;new(
                name            =&gt; 'client.example.com',
                type            =&gt; 'DHCID',
                digest          =&gt; 'ObfuscatedIdentityData',
                digesttype      =&gt; 1,
                identifiertype  =&gt; 2,
                );</code></pre><h2>DESCRIPTION</h2>
<p>DNS RR for Encoding DHCP Information (DHCID)</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>identifiertype</h3>
<pre>        $identifiertype = $rr-&gt;identifiertype;
</pre>
<p>The 16-bit identifier type describes the form of host identifier used to construct the DHCP identity information.</p> <h3>digesttype</h3>
<pre>        $digesttype = $rr-&gt;digesttype;
</pre>
<p>The 8-bit digest type number describes the message-digest algorithm used to obfuscate the DHCP identity information.</p> <h3>digest</h3>
<pre>        $digest = $rr-&gt;digest;
</pre>
<p>Binary representation of the digest of DHCP identity information.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009 Olaf Kolkman, NLnet Labs.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC4701 &lt;https://iana.org/go/rfc4701&gt;</p>
