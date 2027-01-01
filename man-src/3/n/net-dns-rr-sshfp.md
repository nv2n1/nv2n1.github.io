---
title: "Net::DNS::RR::SSHFP(3)"
name: "net-dns-rr-sshfp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-sshfp/"
description: "Net::DNS::RR::SSHFP – DNS SSHFP resource record"
---

<p>Net::DNS::RR::SSHFP – DNS SSHFP resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name SSHFP algorithm fptype fp');</code></pre><h2>DESCRIPTION</h2>
<p>DNS SSH Fingerprint (SSHFP) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The 8-bit algorithm number describes the algorithm used to construct the public key.</p> <h3>fptype</h3>
<pre>        $fptype = $rr-&gt;fptype;
        $rr-&gt;fptype( $fptype );
</pre>
<p>The 8-bit fingerprint type number describes the message-digest algorithm used to calculate the fingerprint of the public key.</p> <h3>fingerprint</h3> <h3>fp</h3>
<pre>        $fp = $rr-&gt;fp;
        $rr-&gt;fp( $fp );
</pre>
<p>Hexadecimal representation of the fingerprint digest.</p> <h3>fpbin</h3>
<pre>        $fpbin = $rr-&gt;fpbin;
        $rr-&gt;fpbin( $fpbin );
</pre>
<p>Returns opaque octet string representing the fingerprint digest.</p> <h3>babble</h3>
<pre>        print $rr-&gt;babble;
</pre>
<p>The <b>babble()</b> method returns the 'BabbleBubble' representation of the fingerprint if the Digest::BubbleBabble package is available, otherwise an empty string is returned.</p>
<p>Bubble babble represents a message digest as a string of &quot;real&quot; words, to make the fingerprint easier to remember. The &quot;words&quot; are not necessarily real words, but they look more like words than a string of hex characters.</p>
<p>Bubble babble fingerprinting is used by the SSH2 suite (and consequently by Net::SSH::Perl, the Perl SSH implementation) to display easy-to-remember key fingerprints.</p>
<p>The 'BubbleBabble' string is appended as a comment when the string method is called.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2007 Olaf Kolkman, NLnet Labs.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC4255 &lt;https://iana.org/go/rfc4255&gt;</p>
