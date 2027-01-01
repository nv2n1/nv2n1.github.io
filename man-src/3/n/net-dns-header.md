---
title: "Net::DNS::Header(3)"
name: "net-dns-header"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-header/"
description: "Net::DNS::Header – DNS packet header"
---

<p>Net::DNS::Header – DNS packet header</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $packet = Net::DNS::Packet-&gt;new();
        $header = $packet-&gt;header;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::DNS::Header&quot; represents the header portion of a DNS packet.</p> <h2>METHODS</h2> <h3>$packet-&gt;header</h3>
<pre>        $packet = Net::DNS::Packet-&gt;new();
        $header = $packet-&gt;header;
</pre>
<p>Net::DNS::Header objects emanate from the Net::DNS::Packet <b>header()</b> method, and contain an opaque reference to the parent Packet object.</p>
<p>Header objects may be assigned to suitably scoped lexical variables. They should never be stored in global variables or persistent data structures.</p> <h3>string</h3>
<pre>        print $packet-&gt;header-&gt;string;
</pre>
<p>Returns a string representation of the packet header.</p> <h3>print</h3>
<pre>        $packet-&gt;header-&gt;print;
</pre>
<p>Prints the string representation of the packet header.</p> <h3>id</h3>
<pre>        print &quot;query id = &quot;, $packet-&gt;header-&gt;id, &quot;\n&quot;;
        $packet-&gt;header-&gt;id(1234);
</pre>
<p>Gets or sets the query identification number.</p> <h3>opcode</h3>
<pre>        print &quot;query opcode = &quot;, $packet-&gt;header-&gt;opcode, &quot;\n&quot;;
        $packet-&gt;header-&gt;opcode(&quot;UPDATE&quot;);
</pre>
<p>Gets or sets the query opcode (the purpose of the query).</p> <h3>rcode</h3>
<pre>        print &quot;query response code = &quot;, $packet-&gt;header-&gt;rcode, &quot;\n&quot;;
        $packet-&gt;header-&gt;rcode(&quot;SERVFAIL&quot;);
</pre>
<p>Gets or sets the query response code (the status of the query).</p> <h3>qr</h3>
<pre>        print &quot;query response flag = &quot;, $packet-&gt;header-&gt;qr, &quot;\n&quot;;
        $packet-&gt;header-&gt;qr(0);
</pre>
<p>Gets or sets the query response flag.</p> <h3>aa</h3>
<pre>        print &quot;response is &quot;, $packet-&gt;header-&gt;aa ? &quot;&quot; : &quot;non-&quot;, &quot;authoritative\n&quot;;
        $packet-&gt;header-&gt;aa(0);
</pre>
<p>Gets or sets the authoritative answer flag.</p> <h3>tc</h3>
<pre>        print &quot;packet is &quot;, $packet-&gt;header-&gt;tc ? &quot;&quot; : &quot;not &quot;, &quot;truncated\n&quot;;
        $packet-&gt;header-&gt;tc(0);
</pre>
<p>Gets or sets the truncated packet flag.</p> <h3>rd</h3>
<pre>        print &quot;recursion was &quot;, $packet-&gt;header-&gt;rd ? &quot;&quot; : &quot;not &quot;, &quot;desired\n&quot;;
        $packet-&gt;header-&gt;rd(0);
</pre>
<p>Gets or sets the recursion desired flag.</p> <h3>ra</h3>
<pre>        print &quot;recursion is &quot;, $packet-&gt;header-&gt;ra ? &quot;&quot; : &quot;not &quot;, &quot;available\n&quot;;
        $packet-&gt;header-&gt;ra(0);
</pre>
<p>Gets or sets the recursion available flag.</p> <h3>z</h3>
<p>Unassigned bit, should always be zero.</p> <h3>ad</h3>
<pre>        print &quot;The response has &quot;, $packet-&gt;header-&gt;ad ? &quot;&quot; : &quot;not&quot;, &quot;been verified\n&quot;;
</pre>
<p>Relevant in DNSSEC context.</p>
<p>(The AD bit is only set on a response where signatures have been cryptographically verified or the server is authoritative for the data and is allowed to set the bit by policy.)</p> <h3>cd</h3>
<pre>        print &quot;checking was &quot;, $packet-&gt;header-&gt;cd ? &quot;not&quot; : &quot;&quot;, &quot;desired\n&quot;;
        $packet-&gt;header-&gt;cd(0);
</pre>
<p>Gets or sets the checking disabled flag.</p> <h3>qdcount, zocount</h3>
<pre>        print &quot;# of question records: &quot;, $packet-&gt;header-&gt;qdcount, &quot;\n&quot;;
</pre>
<p>Returns the number of records in the question section of the packet. In dynamic update packets, this field is known as &quot;zocount&quot; and refers to the number of RRs in the zone section.</p> <h3>ancount, prcount</h3>
<pre>        print &quot;# of answer records: &quot;, $packet-&gt;header-&gt;ancount, &quot;\n&quot;;
</pre>
<p>Returns the number of records in the answer section of the packet which may, in the case of corrupt packets, differ from the actual number of records. In dynamic update packets, this field is known as &quot;prcount&quot; and refers to the number of RRs in the prerequisite section.</p> <h3>nscount, upcount</h3>
<pre>        print &quot;# of authority records: &quot;, $packet-&gt;header-&gt;nscount, &quot;\n&quot;;
</pre>
<p>Returns the number of records in the authority section of the packet which may, in the case of corrupt packets, differ from the actual number of records. In dynamic update packets, this field is known as &quot;upcount&quot; and refers to the number of RRs in the update section.</p> <h3>arcount, adcount</h3>
<pre>        print &quot;# of additional records: &quot;, $packet-&gt;header-&gt;arcount, &quot;\n&quot;;
</pre>
<p>Returns the number of records in the additional section of the packet which may, in the case of corrupt packets, differ from the actual number of records. In dynamic update packets, this field is known as &quot;adcount&quot;.</p> <h2>EDNS Protocol Extensions</h2> <h3>do, co, de</h3>
<pre>        print &quot;DNSSEC_OK flag was &quot;, $packet-&gt;header-&gt;do ? &quot;not&quot; : &quot;&quot;, &quot;set\n&quot;;
        $packet-&gt;header-&gt;do(1);
</pre>
<p>Gets or sets the named EDNS flag.</p> <h3>Extended rcode</h3>
<p>EDNS extended rcodes are handled transparently by $packet-&gt;header-&gt;<b>rcode()</b>.</p> <h3>UDP packet size</h3>
<pre>        $udp_max = $packet-&gt;edns-&gt;UDPsize;
</pre>
<p>EDNS offers a mechanism to advertise the maximum UDP packet size which can be assembled by the local network stack.</p> <h3>edns</h3>
<pre>        $header  = $packet-&gt;header;
        $version = $header-&gt;edns-&gt;version;
        @options = $header-&gt;edns-&gt;options;
        $option  = $header-&gt;edns-&gt;option(n);
        $udp_max = $packet-&gt;edns-&gt;UDPsize;
</pre>
<p>Auxiliary function which provides access to the EDNS protocol extension OPT RR.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>Portions Copyright (c)2002,2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2012,2022 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Packet Net::DNS::RR::OPT RFC1035(4.1.1) &lt;https://iana.org/go/rfc1035#section-4.1.1&gt;</p>
