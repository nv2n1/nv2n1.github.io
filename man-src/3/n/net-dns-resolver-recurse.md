---
title: "Net::DNS::Resolver::Recurse(3)"
name: "net-dns-resolver-recurse"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-resolver-recurse/"
description: "Net::DNS::Resolver::Recurse – DNS recursive resolver"
---

<p>Net::DNS::Resolver::Recurse – DNS recursive resolver</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Resolver::Recurse;
        my $resolver = new Net::DNS::Resolver::Recurse();
        $resolver-&gt;hints('198.41.0.4'); # A.ROOT-SERVER.NET.
        my $packet = $resolver-&gt;send( 'www.rob.com.au.', 'A' );</code></pre><h2>DESCRIPTION</h2>
<p>This module resolves queries by following the delegation path from the DNS root.</p> <h2>METHODS</h2>
<p>This module inherits almost all the methods from Net::DNS::Resolver. Additional module-specific methods are described below.</p> <h3>hints</h3>
<p>This method specifies a list of the IP addresses of nameservers to be used to discover the addresses of the root nameservers.</p>

<pre>        $resolver-&gt;hints(@ip);
</pre>
<p>If no hints are passed, the priming query is directed to nameservers drawn from a built-in list of IP addresses.</p> <h3>query, search, send</h3>
<p>The <b>query()</b>, <b>search()</b> and <b>send()</b> methods produce the same result as their counterparts in Net::DNS::Resolver.</p>

<pre>        $packet = $resolver-&gt;send( 'www.example.com.', 'A' );
</pre>
<p>Server-side recursion is suppressed by clearing the recurse flag in query packets and recursive name resolution is performed explicitly.</p>
<p>The <b>query()</b> and <b>search()</b> methods are inherited from Net::DNS::Resolver and invoke <b>send()</b> indirectly.</p> <h3>callback</h3>
<p>This method specifies a code reference to a subroutine, which is then invoked at each stage of the recursive lookup.</p>
<p>For example to emulate dig's &quot;+trace&quot; function:</p>

<pre>        my $coderef = sub {
        my $packet = shift;
        printf &quot;;; Received %d bytes from %s\n\n&quot;,
                $packet-&gt;answersize, $packet-&gt;answerfrom;
        };
        $resolver-&gt;callback($coderef);
</pre>
<p>The callback subroutine is not called for queries for missing glue records.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>This package is an improved and compatible reimplementation of the Net::DNS::Resolver::Recurse.pm created by Rob Brown in 2002, whose contribution is gratefully acknowledged.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2014,2019 Dick Franks.</p>
<p>Portions Copyright (c)2002 Rob Brown.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::DNS::Resolver</p>
