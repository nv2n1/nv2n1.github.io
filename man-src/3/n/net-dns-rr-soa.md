---
title: "Net::DNS::RR::SOA(3)"
name: "net-dns-rr-soa"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-soa/"
description: "Net::DNS::RR::SOA – DNS SOA resource record"
---

<p>Net::DNS::RR::SOA – DNS SOA resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name SOA mname rname 0 14400 3600 1814400 3600');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Start of Authority (SOA) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>mname</h3>
<pre>        $mname = $rr-&gt;mname;
        $rr-&gt;mname( $mname );
</pre>
<p>The domain name of the name server that was the original or primary source of data for this zone.</p> <h3>rname</h3>
<pre>        $rname = $rr-&gt;rname;
        $rr-&gt;rname( $rname );
</pre>
<p>The mailbox which identifies the person responsible for maintaining this zone.</p> <h3>serial</h3>
<pre>        $serial = $rr-&gt;serial;
        $serial = $rr-&gt;serial(value);
</pre>
<p>Unsigned 32 bit version number of the original copy of the zone. Zone transfers preserve this value.</p>
<p>RFC1982 defines a strict (irreflexive) partial ordering for zone serial numbers. The serial number will be incremented unless the replacement value argument satisfies the ordering constraint.</p> <h3>refresh</h3>
<pre>        $refresh = $rr-&gt;refresh;
        $rr-&gt;refresh( $refresh );
</pre>
<p>A 32 bit time interval before the zone should be refreshed.</p> <h3>retry</h3>
<pre>        $retry = $rr-&gt;retry;
        $rr-&gt;retry( $retry );
</pre>
<p>A 32 bit time interval that should elapse before a failed refresh should be retried.</p> <h3>expire</h3>
<pre>        $expire = $rr-&gt;expire;
        $rr-&gt;expire( $expire );
</pre>
<p>A 32 bit time value that specifies the upper limit on the time interval that can elapse before the zone is no longer authoritative.</p> <h3>minimum</h3>
<pre>        $minimum = $rr-&gt;minimum;
        $rr-&gt;minimum( $minimum );
</pre>
<p>The unsigned 32 bit minimum TTL field that should be exported with any RR from this zone.</p> <h2>Zone Serial Number Management</h2>
<p>The internal logic of the <b>serial()</b> method offers support for several widely used zone serial numbering policies.</p> <h3>Strictly Sequential</h3>
<pre>        $successor = $soa-&gt;serial( SEQUENTIAL );
</pre>
<p>The existing serial number is incremented modulo 2**32 because the value returned by the auxiliary <b>SEQUENTIAL()</b> function can never satisfy the serial number ordering constraint.</p> <h3>Date Encoded</h3>
<pre>        $successor = $soa-&gt;serial( YYYYMMDDxx );
</pre>
<p>The 32 bit value returned by the auxiliary <b>YYYYMMDDxx()</b> function will be used if it satisfies the ordering constraint, otherwise the serial number will be incremented as above.</p>
<p>Serial number increments must be limited to 100 per day for the date information to remain useful.</p> <h3>Time Encoded</h3>
<pre>        $successor = $soa-&gt;serial( UNIXTIME );
</pre>
<p>The 32 bit value returned by the auxiliary <b>UNIXTIME()</b> function will used if it satisfies the ordering constraint, otherwise the existing serial number will be incremented as above.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>Portions Copyright (c)2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2010,2012 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1035(3.3.13) &lt;https://iana.org/go/rfc1035#section-3.3.13&gt; RFC1982 &lt;https://iana.org/go/rfc1982&gt;</p>
