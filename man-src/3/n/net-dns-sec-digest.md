---
title: "Net::DNS::SEC::Digest(3)"
name: "net-dns-sec-digest"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-sec-digest/"
description: "Net::DNS::SEC::Digest – Message Digest Algorithms"
---

<p>Net::DNS::SEC::Digest – Message Digest Algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>        require Net::DNS::SEC::Digest;
        $object = Net::DNS::SEC::Digest::SHA-&gt;new(256);
        $object-&gt;add($text);
        $object-&gt;add($more);
        $digest = $object-&gt;digest;</code></pre><h2>DESCRIPTION</h2>
<p>Interface package providing access to the message digest algorithm implementations within the OpenSSL libcrypto library.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        require Net::DNS::SEC::Digest;
        $object = Net::DNS::SEC::Digest::SHA-&gt;new(256);
</pre>
<p>Creates and initialises a new digest object instance for the specified algorithm class.</p> <h3>add</h3>
<pre>        $object-&gt;add($data);
        $object-&gt;add($more);
</pre>
<p>Append specified data to the digest stream.</p> <h3>digest</h3>
<pre>        $digest = $object-&gt;digest;
</pre>
<p>Returns an octet string containing the calculated digest.</p> <h2>ACKNOWLEDGMENT</h2>
<p>Thanks are due to Eric Young and the many developers and contributors to the OpenSSL cryptographic library.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2020,2021 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::DNS, Net::DNS::SEC, OpenSSL &lt;http://www.openssl.org/docs&gt;</p>
