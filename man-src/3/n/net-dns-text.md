---
title: "Net::DNS::Text(3)"
name: "net-dns-text"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-text/"
description: "Net::DNS::Text – DNS text representation"
---

<p>Net::DNS::Text – DNS text representation</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Text;
        $object = Net::DNS::Text-&gt;new('example');
        $string = $object-&gt;string;
        $object = Net::DNS::Text-&gt;decode( \$data, $offset );
        ( $object, $next ) = Net::DNS::Text-&gt;decode( \$data, $offset );
        $data = $object-&gt;encode;
        $text = $object-&gt;value;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Net::DNS::Text&quot; module implements a class of text objects with associated class and instance methods.</p>
<p>Each text object instance has a fixed identity throughout its lifetime.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $object = Net::DNS::Text-&gt;new('example');
</pre>
<p>Creates a text object which encapsulates a single character string component of a resource record.</p>
<p>Arbitrary single-byte characters can be represented by \ followed by exactly three decimal digits. Such characters are devoid of any special meaning.</p>
<p>A character preceded by \ represents itself, without any special interpretation.</p> <h3>decode</h3>
<pre>        $object = Net::DNS::Text-&gt;decode( \$buffer, $offset );
        ( $object, $next ) = Net::DNS::Text-&gt;decode( \$buffer, $offset );
</pre>
<p>Creates a text object which represents the decoded data at the indicated offset within the data buffer.</p>
<p>The argument list consists of a reference to a scalar containing the wire-format data and offset of the text data.</p>
<p>The returned offset value indicates the start of the next item in the data buffer.</p> <h3>encode</h3>
<pre>        $data = $object-&gt;encode;
</pre>
<p>Returns the wire-format encoded representation of the text object suitable for inclusion in a DNS packet buffer.</p> <h3>raw</h3>
<pre>        $data = $object-&gt;raw;
</pre>
<p>Returns the wire-format encoded representation of the text object without the explicit length field.</p> <h3>value</h3>
<pre>        $value = $text-&gt;value;
</pre>
<p>Character string representation of the text object.</p> <h3>string</h3>
<pre>        $string = $text-&gt;string;
</pre>
<p>Conditionally quoted RFC1035 zone file representation of the text object.</p> <h3>unicode</h3>
<pre>        $string = $text-&gt;unicode;
</pre>
<p>Conditionally quoted Unicode representation of the text object.</p> <h2>BUGS</h2>
<p>Coding strategy is intended to avoid creating unnecessary argument lists and stack frames. This improves efficiency at the expense of code readability.</p>
<p>Platform specific character coding features are conditionally compiled into the code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009-2011 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS RFC1035 &lt;https://iana.org/go/rfc1035&gt; RFC3629 &lt;https://iana.org/go/rfc3629&gt;</p>
