---
title: "Net::DNS::RR::NS(3)"
name: "net-dns-rr-ns"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-ns/"
description: "Net::DNS::RR::NS – DNS NS resource record"
---

<p>Net::DNS::RR::NS – DNS NS resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name NS nsdname');
        $rr = Net::DNS::RR-&gt;new(
                        name    =&gt; 'example.com',
                        type    =&gt; 'NS',
                        nsdname =&gt; 'ns.example.com',
                        );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Name Server (NS) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>nsdname</h3>
<pre>        $nsdname = $rr-&gt;nsdname;
        $rr-&gt;nsdname( $nsdname );
</pre>
<p>A domain name which specifies a host which should be authoritative for the specified class and domain.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1035(3.3.11) &lt;https://iana.org/go/rfc1035#section-3.3.11&gt;</p>
