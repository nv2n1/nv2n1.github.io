---
title: "Net::DNS::RR::MINFO(3)"
name: "net-dns-rr-minfo"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-minfo/"
description: "Net::DNS::RR::MINFO – DNS MINFO resource record"
---

<p>Net::DNS::RR::MINFO – DNS MINFO resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR('name MINFO rmailbx emailbx');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Mailbox Information (MINFO) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>rmailbx</h3>
<pre>        $rmailbx = $rr-&gt;rmailbx;
        $rr-&gt;rmailbx( $rmailbx );
</pre>
<p>A domain name which specifies a mailbox which is responsible for the mailing list or mailbox. If this domain name names the root, the owner of the MINFO RR is responsible for itself. Note that many existing mailing lists use a mailbox X-request to identify the maintainer of mailing list X, e.g., Msgroup-request for Msgroup. This field provides a more general mechanism.</p> <h3>emailbx</h3>
<pre>        $emailbx = $rr-&gt;emailbx;
        $rr-&gt;emailbx( $emailbx );
</pre>
<p>A domain name which specifies a mailbox which is to receive error messages related to the mailing list or mailbox specified by the owner of the MINFO RR (similar to the ERRORS-TO: field which has been proposed). If this domain name names the root, errors should be returned to the sender of the message.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1035(3.3.7) &lt;https://iana.org/go/rfc1035#section-3.3.7&gt;</p>
