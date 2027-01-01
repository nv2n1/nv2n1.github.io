---
title: "Net::DNS::RR::CSYNC(3)"
name: "net-dns-rr-csync"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-csync/"
description: "Net::DNS::RR::CSYNC – DNS CSYNC resource record"
---

<p>Net::DNS::RR::CSYNC – DNS CSYNC resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name CSYNC SOAserial flags typelist');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNSSEC CSYNC resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>SOAserial</h3> <h3>soaserial</h3>
<pre>        $soaserial = $rr-&gt;soaserial;
        $rr-&gt;soaserial( $soaserial );
</pre>
<p>The SOA Serial field contains a copy of the 32-bit SOA serial number from the child zone.</p> <h3>flags</h3>
<pre>        $flags = $rr-&gt;flags;
        $rr-&gt;flags( $flags );
</pre>
<p>The flags field contains 16 bits of boolean flags that define operations which affect the processing of the CSYNC record.</p>
<dl> 
<dt>immediate</dt> 
<dd> <pre>        $rr-&gt;immediate(1);
        if ( $rr-&gt;immediate ) {
                ...
        }
    </pre> <p>If not set, a parental agent must not process the CSYNC record until the zone administrator approves the operation through an out-of-band mechanism.</p> </dd> 
<dt>soaminimum</dt> 
<dd> <pre>        $rr-&gt;soaminimum(1);
        if ( $rr-&gt;soaminimum ) {
                ...
        }
    </pre> <p>If set, a parental agent querying child authoritative servers must not act on data from zones advertising an SOA serial number less than the SOAserial value.</p> </dd>
</dl> <h3>typelist</h3>
<pre>        @typelist = $rr-&gt;typelist;
        $typelist = $rr-&gt;typelist;
</pre>
<p>The type list indicates the record types to be processed by the parental agent. When called in scalar context, the list is interpolated into a string.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2015 Dick Franks</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC7477 &lt;https://iana.org/go/rfc7477&gt;</p>
