---
title: "Net::HTTPServer::Session(3)"
name: "net-httpserver-session"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-httpserver-session/"
description: "Net::HTTPServer::Session – HTTP server side client session"
---

<p>Net::HTTPServer::Session – HTTP server side client session</p> <h2>SYNOPSIS</h2>
<pre><code>Net::HTTPServer::Session handles server side client sessions</code></pre><h2>DESCRIPTION</h2>
<p>Net::HTTPServer::Session provides a server side data store for client specific sessions. It uses a cookie stored on the browser to tell the server which session to restore to the user. This is modelled after the PHP session concept. The session is valid for 4 hours from the last time the cookie was sent.</p> <h2>EXAMPLES</h2>
<p>sub pageHandler { <br/> my $request = shift;</p>

<pre>    my $session = $request-&gt;Session();
    my $response = $request-&gt;Response();
    # Logout
    $session-&gt;Destroy() if $request-&gt;Env(&quot;logout&quot;);
    $response-&gt;Print(&quot;&lt;html&gt;&lt;head&gt;&lt;title&gt;Hi there&lt;/title&gt;&lt;/head&gt;&lt;body&gt;&quot;);
    
    # If the user specified a username on the URL, then save it.
    if ($request-&gt;Env(&quot;username&quot;))
    {
        $session-&gt;Set(&quot;username&quot;,$request-&gt;Env(&quot;username&quot;));
    }
    
    # If there is a saved username, then use it.
    if ($session-&gt;Get(&quot;username&quot;))
    {
        $response-&gt;Print(&quot;Hello, &quot;,$session-&gt;Get(&quot;username&quot;),&quot;!&quot;);
    }
    else
    {
        $response-&gt;Print(&quot;Hello, stranger!&quot;);
    }
    $response-&gt;Print(&quot;&lt;/body&gt;&lt;/html&gt;&quot;);
    return $response;
}
</pre>
<p>The above would behave as follows:</p>

<pre>  http://server/page                - Hello, stranger!
  http://server/page?username=Bob   - Hello, Bob!
  http://server/page                - Hello, Bob!
  http://server/page?username=Fred  - Hello, Fred!
  http://server/page                - Hello, Fred!
  http://server/page?logout=1       - Hello, stranger!
  http://server/page                - Hello, stranger!
</pre> <h2>METHODS</h2> <h3>Delete(var)</h3>
<p>Delete the specified variable from the session.</p> <h3><b>Destroy()</b></h3>
<p>Destroy the session. The server side data is deleted and the cookie will be expired.</p> <h3>Exists(var)</h3>
<p>Returns if the specified variable exists in the sesion.</p> <h3>Get(var)</h3>
<p>Return the value of the specified variable from the session if it exists, undef otherwise.</p> <h3>Set(var,value)</h3>
<p>Store the specified value (scalar or reference to any Perl data structure) in the session.</p> <h2>AUTHOR</h2>
<p>Ryan Eatmon</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2005 Ryan Eatmon &lt;reatmon@mail.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
