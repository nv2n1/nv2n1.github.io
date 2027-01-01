---
title: "Net::DNS::RR::SPF(3)"
name: "net-dns-rr-spf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-spf/"
description: "Net::DNS::RR::SPF – DNS SPF resource record"
---

<p>Net::DNS::RR::SPF – DNS SPF resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name SPF spfdata ...');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Sender Policy Framework (SPF) resource records.</p>
<p>SPF records inherit most of the properties of the Net::DNS::RR::TXT class.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>spfdata</h3> <h3>txtdata</h3>
<pre>        $string = $rr-&gt;spfdata;
        @list   = $rr-&gt;spfdata;
        $rr-&gt;spfdata( @list );
</pre>
<p>When invoked in scalar context, <b>spfdata()</b> returns the policy text as a single string, with text elements concatenated without intervening spaces.</p>
<p>In a list context, <b>spfdata()</b> returns a list of the text elements.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2005 Olaf Kolkman, NLnet Labs.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR Net::DNS::RR::TXT RFC7208 &lt;https://iana.org/go/rfc7208&gt;</p>
