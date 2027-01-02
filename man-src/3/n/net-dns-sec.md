---
title: "Net::DNS::SEC(3)"
name: "net-dns-sec"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-sec/"
description: "Net::DNS::SEC – DNSSEC extensions to Net::DNS"
---

<p>Net::DNS::SEC – DNSSEC extensions to Net::DNS</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::SEC;</code></pre><h2>DESCRIPTION</h2>
<p>Net::DNS::SEC is installed as an extension to an existing Net::DNS installation providing packages to support DNSSEC as specified in RFC4033, RFC4034, RFC4035 and related documents.</p>
<p>It also provides support for SIG0 which is useful for dynamic updates.</p>
<p>Implements cryptographic signature generation and verification functions using RSA, DSA, ECDSA, and Edwards curve algorithms.</p>
<p>The extended features are made available by replacing Net::DNS by Net::DNS::SEC in the use declaration.</p> <h2>UTILITY FUNCTIONS</h2> <h3>algorithm</h3>
<pre>        $mnemonic = algorithm( 5 );
        $numeric  = algorithm( 'RSA-SHA1' );
        print &quot;algorithm mnemonic\t&quot;, $mnemonic, &quot;\n&quot;;
        print &quot;algorithm number:\t&quot;,  $numeric,  &quot;\n&quot;;
</pre>
<p><b>algorithm()</b> provides conversions between an algorithm code number and the corresponding mnemonic.</p> <h3>digtype</h3>
<pre>        $mnemonic = digtype( 2 );
        $numeric  = digtype( 'SHA-256' );
        print &quot;digest type mnemonic\t&quot;, $mnemonic, &quot;\n&quot;;
        print &quot;digest type number:\t&quot;,  $numeric,  &quot;\n&quot;;
</pre>
<p><b>digtype()</b> provides conversions between a digest type number and the corresponding mnemonic.</p> <h3>key_difference</h3>
<pre>        @result = key_difference( \@a, \@b );
</pre>
<p>Fills @result with all keys in array @a that are not in array @b.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2014-2021 Dick Franks</p>
<p>Copyright (c)2001-2005 RIPE NCC. Author Olaf M. Kolkman</p>
<p>All Rights Reserved</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl, Net::DNS, RFC4033, RFC4034, RFC4035, OpenSSL &lt;http://www.openssl.org/docs&gt;</p>
