---
title: "Net::DNS::Question(3)"
name: "net-dns-question"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-question/"
description: "Net::DNS::Question – DNS question record"
---

<p>Net::DNS::Question – DNS question record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Question;
        $question = Net::DNS::Question-&gt;new('example.com', 'AAAA', 'IN');</code></pre><h2>DESCRIPTION</h2>
<p>A Net::DNS::Question object represents a record in the question section of a DNS packet.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $question = Net::DNS::Question-&gt;new('example.com', 'AAAA', 'IN');
        $question = Net::DNS::Question-&gt;new('example.com', 'A', 'IN');
        $question = Net::DNS::Question-&gt;new('example.com');
        $question = Net::DNS::Question-&gt;new('2001::DB8::dead:beef', 'PTR', 'IN');
        $question = Net::DNS::Question-&gt;new('2001::DB8::dead:beef');
</pre>
<p>Creates a question object from the domain, type, and class passed as arguments. One or both type and class arguments may be omitted and will assume the default values shown above.</p>
<p>RFC4291 and RFC4632 IP address/prefix notation is supported for queries in both in-addr.arpa and ip6.arpa namespaces.</p> <h3>decode</h3>
<pre>        $question = Net::DNS::Question-&gt;decode(\$data, $offset);
        ($question, $offset) = Net::DNS::Question-&gt;decode(\$data, $offset);
</pre>
<p>Decodes the question record at the specified location within a DNS wire-format packet. The first argument is a reference to the buffer containing the packet data. The second argument is the offset of the start of the question record.</p>
<p>Returns a Net::DNS::Question object and the offset of the next location in the packet.</p>
<p>An exception is raised if the object cannot be created (e.g., corrupt or insufficient data).</p> <h3>encode</h3>
<pre>        $data = $question-&gt;encode( $offset, $hash );
</pre>
<p>Returns the Net::DNS::Question in binary format suitable for inclusion in a DNS packet buffer.</p>
<p>The optional arguments are the offset within the packet data where the Net::DNS::Question is to be stored and a reference to a hash table used to index compressed names within the packet.</p> <h3>string</h3>
<pre>        print &quot;string = &quot;, $question-&gt;string, &quot;\n&quot;;
</pre>
<p>Returns a string representation of the question record.</p> <h3>print</h3>
<pre>        $object-&gt;print;
</pre>
<p>Prints the record to the standard output. Calls the <b>string()</b> method to get the string representation.</p> <h3>name</h3>
<pre>        $name = $question-&gt;name;
</pre>
<p>Internationalised domain name corresponding to the qname attribute.</p>
<p>Decoding non-ASCII domain names is computationally expensive and undesirable for names which are likely to be used to construct further queries.</p>
<p>When required to communicate with humans, the 'proper' domain name should be extracted from a query or reply packet.</p>

<pre>        $query = Net::DNS::Packet-&gt;new( $example, 'SOA' );
        $reply = $resolver-&gt;send($query) or die;
        ($question) = $reply-&gt;question;
        $name = $question-&gt;name;
</pre> <h3>qname, zname</h3>
<pre>        $qname = $question-&gt;qname;
        $zname = $question-&gt;zname;
</pre>
<p>Fully qualified domain name in the form required for a query transmitted to a nameserver. In dynamic update packets, this attribute is known as <b>zname()</b> and refers to the zone name.</p> <h3>qtype, ztype, type</h3>
<pre>        $qtype = $question-&gt;type;
        $qtype = $question-&gt;qtype;
        $ztype = $question-&gt;ztype;
</pre>
<p>Returns the question type attribute. In dynamic update packets, this attribute is known as <b>ztype()</b> and refers to the zone type.</p> <h3>qclass, zclass, class</h3>
<pre>        $qclass = $question-&gt;class;
        $qclass = $question-&gt;qclass;
        $zclass = $question-&gt;zclass;
</pre>
<p>Returns the question class attribute. In dynamic update packets, this attribute is known as <b>zclass()</b> and refers to the zone class.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997-2000 Michael Fuhr.</p>
<p>Portions Copyright (c)2002,2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2003,2006-2011 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::DomainName Net::DNS::Packet RFC1035(4.1.2) &lt;https://iana.org/go/rfc1035#section-4.1.2&gt;</p>
