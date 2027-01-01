---
title: "Net::DNS::RR::AMTRELAY(3)"
name: "net-dns-rr-amtrelay"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-amtrelay/"
description: "Net::DNS::RR::AMTRELAY – DNS AMTRELAY resource record"
---

<p>Net::DNS::RR::AMTRELAY – DNS AMTRELAY resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('owner AMTRELAY precedence Dbit relaytype relay');</code></pre><h2>DESCRIPTION</h2>
<p>AMTRELAY resource record designed to permit DNS Reverse IP AMT Discovery (DRIAD), a mechanism for AMT gateways to discover AMT relays that are capable of forwarding multicast traffic from a known source IP address.</p>
<p>AMT (Automatic Multicast Tunneling) is defined in RFC7450 and provides a method to transport multicast traffic over a unicast tunnel in order to traverse network segments that are not multicast capable.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>precedence</h3>
<pre>        $precedence = $rr-&gt;precedence;
        $rr-&gt;precedence( $precedence );
</pre>
<p>8-bit integer which indicates relative precedence within the RRset. Relays listed in AMTRELAY records with lower precedence are to be attempted first.</p> <h3>Dbit, Discovery Optional</h3>
<pre>        $Dbit = $rr-&gt;Dbit;
        $rr-&gt;Dbit(1);
</pre>
<p>Boolean field which indicates that the gateway MAY send an AMT Request message directly to the discovered relay address without first sending an AMT Discovery message.</p> <h3>relaytype</h3>
<pre>        $relaytype = $rr-&gt;relaytype;
</pre>
<p>The relaytype type field indicates the format of the information that is stored in the relay field.</p>
<p>The following values are defined:</p>

<p>0: The relay field is empty (0 bytes).</p><p>1: The relay field contains a 4-octet IPv4 address.</p>
<p>2: The relay field contains a 16-octet IPv6 address.</p>
<p>3: The relay field contains a wire-encoded domain name.</p> <h3>relay</h3>
<pre>        $relay = $rr-&gt;relay;
        $rr-&gt;relay( $relay );
</pre>
<p>The relay field is the address or domain name of the AMT relay. It is formatted according to the relaytype field.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2020 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC8777 &lt;https://iana.org/go/rfc8777&gt;</p>
