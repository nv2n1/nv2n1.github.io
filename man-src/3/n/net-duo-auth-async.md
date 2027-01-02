---
title: "Net::Duo::Auth::Async(3)"
name: "net-duo-auth-async"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-auth-async/"
description: "Net::Duo::Auth::Async – Representation of an asynchronous Duo authentication"
---

<p>Net::Duo::Auth::Async – Representation of an asynchronous Duo authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use 5.010;
    my $config = get_config();
    my $duo = Net::Duo::Auth-&gt;new($config);
    my $async = $duo-&gt;auth_async({ username =&gt; 'user', factor =&gt; 'auto' });
    say scalar($async-&gt;status);</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>Net::Duo::Auth::Async represents an open asynchronous authentication attempt with Duo. It's a wrapper around the Duo async transaction ID and the method to check on the status of that transaction. This object can either be created directly from a stored transaction ID or is returned by the <b>auth_async()</b> method of Net::Duo::Auth.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(DUO, ID)</dt> 
<dd>Create a new Net::Duo::Auth::Async object from a Net::Duo object and a transaction. This should be used to recreate the Net::Duo::Auth::Async object if the transaction ID were handed off to some other process that then asks for status later.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>id()</b></dt> 
<dd>Returns the transaction ID represented by this object. This transaction ID can be used later to recreate the object.</dd> 
<dt><b>status()</b></dt> 
<dd>Returns the status of the authentication. <p>In scalar context, returns only the status, which will be one of &quot;allow&quot;, &quot;deny&quot;, and &quot;waiting&quot;. &quot;waiting&quot; indicates that the authentication is still in progress and has not yet completed.</p> <p>In list context, returns the same status as the first element and a reference to a hash of additional information as the second element. The hash will have one or more of the following keys:</p> </dd>
</dl> <dl> 
<dt>status</dt> 
<dd>String detailing the progress or outcome of the authentication attempt. See the Duo Auth API documentation for a complete list of possible values.</dd> 
<dt>status_msg</dt> 
<dd>A string describing the result of the authentication attempt. If the authentication attempt was denied, it may identify a reason. This string is intended for display to the user.</dd> 
<dt>trusted_device_token</dt> 
<dd>If the trusted devices option is enabled for this account, returns a token for a trusted device that can later be passed to the Duo &quot;preauth&quot; endpoint.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Duo Auth API &lt;https://www.duo.com/docs/authapi&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>
