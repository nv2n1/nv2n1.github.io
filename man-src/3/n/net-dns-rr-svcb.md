---
title: "Net::DNS::RR::SVCB(3)"
name: "net-dns-rr-svcb"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-svcb/"
description: "Net::DNS::RR::SVCB – DNS SVCB resource record"
---

<p>Net::DNS::RR::SVCB – DNS SVCB resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name SVCB  SvcPriority TargetName SvcParams');</code></pre><h2>DESCRIPTION</h2>
<p>DNS Service Binding (SVCB) resource record</p>
<p>Service binding and parameter specification via the DNS (SVCB and HTTPS RRs)</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>SvcPriority</h3>
<pre>        $rr-&gt;SvcPriority( $svcpriority );
        $svcpriority = $rr-&gt;SvcPriority;
</pre>
<p>The priority of this record relative to others in the RRset, (lower values being preferred). A value of 0 indicates AliasMode.')</p> <h3>TargetName</h3>
<pre>        $rr-&gt;targetname( $targetname );
        $effecivetarget = $rr-&gt;targetname;
</pre>
<p>The domain name of either the alias target (for AliasMode) or the alternative endpoint (for ServiceMode).</p>
<p>For AliasMode SVCB RRs, a TargetName of &quot;.&quot; indicates that the service is not available or does not exist.</p>
<p>For ServiceMode SVCB RRs, a TargetName of &quot;.&quot; indicates that the owner name of this record must be used as the effective TargetName.</p> <h3>mandatory, alpn, no-default-alpn, port, ipv4hint, ech, ipv6hint</h3>
<pre>        $rr = Net::DNS::RR-&gt;new( 'svcb.example. SVCB 1 svcb.example. port=1234' );
        $rr-&gt;port(1234);
        $octets = $rr-&gt;port();  # 0x04 0xD2
        $octets = $rr-&gt;key3();
</pre>
<p>Constructor methods for mnemonic SvcParams prescribed by RFC9460. When invoked without arguments, the methods return the value of the underlying key as an uninterpreted octet string. The behaviour with undefined arguments is not specified.</p> <h3>keyNN</h3>
<pre>        $keynn = $rr-&gt;keyNN;
        $rr-&gt;keyNN( $keynn );
        $rr-&gt;keyNN( undef );
</pre>
<p>Generic constructor and accessor methods for SvcParams. The key index NN is a decimal integer in the range 0 .. 65535. The method argument is a presentation format character string. The returned value is an uninterpreted octet string. The method returns the undefined value if the key is not present. The specified key will be deleted if the argument is undefined.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2020-2025 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR <b>RFC9460</b>(2) &lt;https://iana.org/go/rfc9460#section-2&gt;</p>
<p>Service Parameter Keys &lt;https://iana.org/assignments/dns-svcb&gt;</p>
