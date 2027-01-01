---
title: "Net::DNS::RR::RESINFO(3)"
name: "net-dns-rr-resinfo"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-resinfo/"
description: "Net::DNS::RR::RESINFO – DNS RESINFO resource record"
---

<p>Net::DNS::RR::RESINFO – DNS RESINFO resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        my $target = 'resolver.example.net';
        my $resolver = Net::DNS::Resolver-&gt;new(
                                nameserver =&gt; $target,
                                recurse    =&gt; 0
                                );
        $resolver-&gt;send( $target, 'RESINFO' )-&gt;print;
        ;; HEADER SECTION
        ;;      id = 46638
        ;;      qr = 1  aa = 1  tc = 0  rd = 0  opcode = QUERY
        ;;      ra = 0  z  = 0  ad = 0  cd = 0  rcode  = NOERROR
        ;;      do = 0  co = 0
        ;;      qdcount = 1     ancount = 1
        ;;      nscount = 0     arcount = 0
        ;; QUESTION SECTION (1 record)
        ;; resolver.example.net.        IN      RESINFO
        ;; ANSWER SECTION (1 record)
        resolver.example.net.   7200    IN      RESINFO (
                qnamemin exterr=15-17
                infourl=https://resolver.example.com/guide )
        ;; AUTHORITY SECTION (0 records)
        ;; ADDITIONAL SECTION (0 records)</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Resolver Information(RESINFO) resource records.</p>
<p>RESINFO is a clone of the Net::DNS::RR::TXT class.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>txtdata</h3>
<pre>        $string = $rr-&gt;txtdata;
        @list    = $rr-&gt;txtdata;
</pre>
<p>When invoked in scalar context, $rr-&gt;<b>txtdata()</b> returns the resolver properties as a single string, with elements separated by a single space.</p>
<p>In a list context, $rr-&gt;<b>txtdata()</b> returns a list of the text elements.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2024 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR Net::DNS::RR::TXT RFC9606 &lt;https://iana.org/go/rfc9606&gt;</p>
