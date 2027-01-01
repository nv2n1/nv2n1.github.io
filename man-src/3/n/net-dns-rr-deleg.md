---
title: "Net::DNS::RR::DELEG(3)"
name: "net-dns-rr-deleg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-deleg/"
description: "Net::DNS::RR::DELEG – DNS DELEG resource record"
---

<p>Net::DNS::RR::DELEG – DNS DELEG resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('zone DELEG server-ipv4=192.0.2.1 ...');
        $rr = Net::DNS::RR-&gt;new('zone DELEG server-ipv6=2001:db8::53 ...');
        $rr = Net::DNS::RR-&gt;new('zone DELEG server-name=nameserver.example ...');
        $rr = Net::DNS::RR-&gt;new('zone DELEG include-delegparam=provider.example');</code></pre><h2>DESCRIPTION</h2>
<p>The DNS DELEG resource record set, wherever it appears, designates the authoritative nameservers and transport parameters to be used to resolve queries for data at the owner name or any subordinate thereof.</p>
<p>The DELEG RRset is authoritative data within the delegating zone. A DELEG RRset must not appear at the apex of a delegated zone.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>server_ipv4</h3>
<pre>        eg.example. DELEG server-ipv4=192.0.2.1,...
        @ip = $rr-&gt;server_ipv4;
</pre>
<p>Sets or gets a list of IP addresses.</p> <h3>server_ipv6</h3>
<pre>        eg.example. DELEG server-ipv6=2001:db8::53,...
        @ip = $rr-&gt;server_ipv6;
</pre>
<p>Sets or gets a list of IP addresses.</p> <h3>server_name</h3>
<pre>        eg.example. DELEG server-name=nameserver.example.
        $nameserver = $rr-&gt;server_name;
</pre>
<p>Specifies the domain name of the nameserver.</p>
<p>Returns the nameserver domain name or the undefined value if not specified.</p> <h3>include_delegparam</h3>
<pre>        eg.example. DELEG include-delegparam=provider.example.
        $destination = $rr-&gt;include_delegparam;
</pre>
<p>Specifies the location of a devolved nameserver configuration.</p>
<p>Returns the destination domain name or the undefined value if not specified.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2025-2026 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR draft-ietf-deleg-08</p>
