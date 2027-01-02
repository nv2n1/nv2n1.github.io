---
title: "Net::HTTPServer::Response(3)"
name: "net-httpserver-response"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-httpserver-response/"
description: "Net::HTTPServer::Response – HTTP response"
---

<p>Net::HTTPServer::Response – HTTP response</p> <h2>SYNOPSIS</h2>
<pre><code>Net::HTTPServer::Response handles formatting the response to the client.</code></pre><h2>DESCRIPTION</h2>
<p>Net::HTTPServer::Response provides a nice OOP interface for easy control of headers, cookies, sessions, and/or the content that will be sent to the requesting client.</p> <h2>EXAMPLES</h2>
<p>my $response = new <b>Net::HTTPServer::Response()</b>;</p>
<p>my $response = new Net::HTTPServer::Response(code=&gt;200, <br/> headers=&gt;{ <br/> );</p>
<p>my $response = $request-&gt;<b>Response()</b>;</p> <h2>METHODS</h2> <h3>new(%cfg)</h3>
<p>Given a config hash, return a server object that you can start, process, and stop. The config hash takes the options:</p>

<pre>    body =&gt; string      - The contents of the response.
                          ( Default: &quot;&quot; )
    code =&gt; int         - The return code of this reponse.
                          ( Default: 200 )
                      
    cookies =&gt; hashref  - Hash reference to a set of cookies to send.
                          Most people should just use the Cookie method
                          to set these.
                          ( Default: {} )
    headers =&gt; hashref  - Hash reference to the headers to send.  Most
                          people should just use the Header method.
                          ( Default: {} )
</pre> <h3>Body([string])</h3>
<p>Returns the current value of the response body. Sets the content of the response if a value is specified.</p> <h3><b>Clear()</b></h3>
<p>Reset the body to &quot;&quot;.</p> <h3>Code(int)</h3>
<p>Returns the current value of the response code. Set the status code of the response if a value is specified.</p> <h3>Cookie(name[,value[,%options]])</h3>
<p>Returns the cookie value for the specified name, or undef if it is not set. If the value is also specified, then the cookie is set to the value. The optional hash options that you can provide to the cookie are:</p>

<pre>    domain =&gt; string   - If specified, the client will return the
                         cookie for any hostname that is part of
                         the domain.
    expires =&gt; string  - When should the cookie expire.  Must be
                         formatted according to the rules:
                             Wednesday, 30-June-2004 18:14:24 GMT
                         Optionally you can specify &quot;now&quot; which
                         will resolve to the current time.
                      
    path =&gt; string     - The path on the server that the client should
                         return the cookie for.
    secure =&gt; 0|1      - The client will only return the cookie over
                         an HTTPS connection.
</pre> <h3>Header(name[,value])</h3>
<p>Returns the header value for the specified name, or undef if it is not set. If the value is specified, then the header is set to the value.</p> <h3>Print(arg1[,arg2,...,argN])</h3>
<p>Appends the arguments to the end of the body.</p> <h3>Redirect(url)</h3>
<p>Redirect the client to the specified URL.</p> <h3>Session(object)</h3>
<p>Register the Net::HTTPServer::Session object with the response. When the server builds the actual reponse to the client it will set the appropriate cookie and save the session. If the response is created from the request object, and there was a session created from the request object then this, will be prepopulated with that session.</p> <h3><b>CaptureSTDOUT()</b></h3>
<p>If you use the CGI perl module then it wants to print everything to STDOUT. <b>CaptureSTDOUT()</b> will put the Reponse object into a mode where it will capture all the output from the module. See <b>ProcessSTDOUT()</b> for more information.</p> <h3>ProcessSTDOUT([%args])</h3>
<p>This will harvest all of the data printed to STDOUT and put it into the Response object via a <b>Print()</b> call. This will also stop monitoring STDOUT and release it. You can specify some options:</p>

<pre>  strip_header =&gt; 0|1     - If you use the CGI module and you
                            print the headers then ProcessSTDOUT()
                            can try to strip those out.  The best
                            plan is not to print them.
</pre>
<p>See <b>CaptureSTDOUT()</b> for more information.</p> <h2>AUTHOR</h2>
<p>Ryan Eatmon</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2005 Ryan Eatmon &lt;reatmon@mail.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
