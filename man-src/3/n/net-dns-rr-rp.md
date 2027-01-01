---
title: "Net::DNS::RR::RP(3)"
name: "net-dns-rr-rp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-rp/"
description: "Net::DNS::RR::RP – DNS RP resource record"
---

<p>Net::DNS::RR::RP – DNS RP resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name RP mbox txtdname');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Responsible Person (RP) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>mbox</h3>
<pre>        $mbox = $rr-&gt;mbox;
        $rr-&gt;mbox( $mbox );
</pre>
<p>A domain name which specifies the mailbox for the person responsible for this domain. The format in master files uses the DNS encoding convention for mailboxes, identical to that used for the RNAME mailbox field in the SOA RR. The root domain name (just &quot;.&quot;) may be specified to indicate that no mailbox is available.</p> <h3>txtdname</h3>
<pre>        $txtdname = $rr-&gt;txtdname;
        $rr-&gt;txtdname( $txtdname );
</pre>
<p>A domain name identifying TXT RRs. A subsequent query can be performed to retrieve the associated TXT records. This provides a level of indirection so that the entity can be referred to from multiple places in the DNS. The root domain name (just &quot;.&quot;) may be specified to indicate that there is no associated TXT RR.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1183(2.2) &lt;https://iana.org/go/rfc1183#section-2.2&gt;</p>
