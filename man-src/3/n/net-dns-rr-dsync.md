---
title: "Net::DNS::RR::DSYNC(3)"
name: "net-dns-rr-dsync"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-dsync/"
description: "Net::DNS::RR::DSYNC – DNS DSYNC resource record"
---

<p>Net::DNS::RR::DSYNC – DNS DSYNC resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name DSYNC rrtype scheme port target');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Generalized Notify (DSYNC) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>rrtype</h3>
<pre>        $rrtype = $rr-&gt;rrtype;
        $rr-&gt;rrtype($rrtype);
</pre>
<p>The type of generalized NOTIFY for which this DSYNC RR defines the desired target address.</p> <h3>scheme</h3>
<pre>        $scheme = $rr-&gt;scheme;
        $rr-&gt;scheme( $scheme );
</pre>
<p>The scheme indicates the mode used for locating the notification address. This is an 8 bit unsigned integer. Records with value 0 (null scheme) are ignored by consumers.</p> <h3>port</h3>
<pre>        $port = $rr-&gt;port;
        $rr-&gt;port( $port );
</pre>
<p>The port on the host providing the notification service. This is a 16 bit unsigned integer.</p> <h3>target</h3>
<pre>        $target = $rr-&gt;target;
        $rr-&gt;target( $target );
</pre>
<p>The domain name of the target host providing the service which listens for notifications of the specified type. This name MUST resolve to one or more address records.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2024 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR draft-ietf-dnsop-generalized-notify</p>
