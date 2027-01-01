---
title: "Net::DNS::RR::OPENPGPKEY(3)"
name: "net-dns-rr-openpgpkey"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-openpgpkey/"
description: "Net::DNS::RR::OPENPGPKEY – DNS OPENPGPKEY resource record"
---

<p>Net::DNS::RR::OPENPGPKEY – DNS OPENPGPKEY resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name OPENPGPKEY key');</code></pre><h2>DESCRIPTION</h2>
<p>Class for OpenPGP Key (OPENPGPKEY) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>key</h3>
<pre>        $key = $rr-&gt;key;
        $rr-&gt;key( $key );
</pre>
<p>Base64 encoded representation of the OpenPGP public key material.</p> <h3>keybin</h3>
<pre>        $keybin = $rr-&gt;keybin;
        $rr-&gt;keybin( $keybin );
</pre>
<p>OpenPGP public key material consisting of a single OpenPGP transferable public key in RFC4880 format.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2014 Dick Franks</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC7929 &lt;https://iana.org/go/rfc7929&gt;</p>
