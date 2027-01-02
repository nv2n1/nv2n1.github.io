---
title: "Net::HTTPServer::Request(3)"
name: "net-httpserver-request"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-httpserver-request/"
description: "Net::HTTPServer::Request – HTTP request"
---

<p>Net::HTTPServer::Request – HTTP request</p> <h2>SYNOPSIS</h2>
<pre><code>Net::HTTPServer::Request handles the parsing of a request.</code></pre><h2>DESCRIPTION</h2>
<p>Net::HTTPServer::Request takes a full request, parses it, and then provides a nice OOP interface to pulling out the information you want from a request.</p> <h2>METHODS</h2> <h3>Cookie([cookie])</h3>
<p>Returns a hash reference of cookie/value pairs. If you specify a cookie, then it returns the value for that cookie, or undef if it does not exist.</p> <h3>Env([var])</h3>
<p>Returns a hash reference of variable/value pairs. If you specify a variable, then it returns the value for that variable, or undef if it does not exist.</p> <h3>Header([header])</h3>
<p>Returns a hash reference of header/value pairs. If you specify a header, then it returns the value for that header, or undef if it does not exist.</p> <h3><b>Method()</b></h3>
<p>Returns the method of the request (GET,POST,etc...)</p> <h3><b>Path()</b></h3>
<p>Returns the path portion of the URL. Does not include any query strings.</p> <h3><b>Procotol()</b></h3>
<p>Returns the name and revision that the request came in with.</p> <h3><b>Query()</b></h3>
<p>Returns the query portion of the URL (if any). You can combine the Path and the Query with a ? to get the real URL that the client requested.</p> <h3><b>Request()</b></h3>
<p>Returns the entire request as a string.</p> <h3><b>Response()</b></h3>
<p>Returns a Net::HTTPServer::Response object with various bits prefilled in. If you have created session via the <b>Session()</b> method, then the session will already be registered with the response.</p> <h3><b>Session()</b></h3>
<p>Create a new Net::HTTPServer::Session object. If the cookie value is set, then the previous state values are loaded, otherwise a new session is started.</p> <h3><b>URL()</b></h3>
<p>Returns the URL of the request.</p> <h2>AUTHOR</h2>
<p>Ryan Eatmon</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2005 Ryan Eatmon &lt;reatmon@mail.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
