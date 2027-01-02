---
title: "Net::HTTPServer(3)"
name: "net-httpserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-httpserver/"
description: "Net::HTTPServer – HTTP server"
---

<p>Net::HTTPServer – HTTP server</p> <h2>SYNOPSIS</h2>
<p>Net::HTTPServer provides a lite HTTP server. It can serve files, or can be configured to call Perl functions when a URL is accessed.</p><h2>DESCRIPTION</h2>
<p>Net::HTTPServer basically turns a CGI script into a stand alone server. Useful for temporary services, mobile/local servers, or embedding an HTTP server into another program.</p> <h2>EXAMPLES</h2>
<pre>    use Net::HTTPServer;
    my $server = new Net::HTTPServer(port=&gt;5000,
                                     docroot=&gt;&quot;/var/www/site&quot;);
    $server-&gt;Start();
    $server-&gt;Process();  # Run forever
    ...or...
    while(1)
    {
        $server-&gt;Process(5);  # Run for 5 seconds
        # Do something else...
    }
    $server-&gt;Stop();
</pre> <h2>METHODS</h2> <h3>new(%cfg)</h3>
<p>Given a config hash, return a server object that you can start, process, and stop. The config hash takes the options:</p>

<pre>    chroot =&gt; 0|1       - Run the server behind a virtual chroot().
                          Since only root can actually call chroot,
                          a URL munger is provided that will not
                          allow URLs to go beyond the document root
                          if this is specified.
                          ( Default: 1 )
    datadir =&gt; string   - Path on the filesystem where you want to
                          store the server side session files.
                          ( Deault: &quot;/tmp/nethttpserver.sessions&quot; )
    docroot =&gt; string   - Path on the filesystem that you want to be
                          the document root &quot;/&quot; for the server.  If
                          set to undef, then the server will not serve
                          any files off the local filesystem, but will
                          still serve callbacks.
                          ( Default: undef )
    index =&gt; list       - Specify a list of file names to use as the
                          the index file when a directory is requested.
                          ( Default: [&quot;index.html&quot;,&quot;index.htm&quot;] )
    log =&gt; string       - Path to store the log at.  If you set this to
                          &quot;STDOUT&quot; then it will display to STDOUT.
                          ( Default: access.log )
    mimetypes =&gt; string - Path to an alternate mime.types file.
                          ( Default: included in release )
    numproc =&gt; int      - When type is set to &quot;forking&quot;, this tells the
                          server how many child processes to keep
                          running at all times.
                          ( Default: 5 )
    oldrequests =&gt; 0|1  - With the new request objects, old programs
                          will not work.  To postpone updating your
                          code, just set this to 1 and your programs
                          should work again.
                          ( Default: 0 )
                                 
    port =&gt; int         - Port number to use.  You can optionally
                          specify the string &quot;scan&quot;, and the server
                          will loop through ports until it finds one
                          it can listen on.  This port is then returned
                          by the Start() method.
                          ( Default: 9000 )
    sessions =&gt; 0|1     - Enable/disable server side session support.
                          ( Default: 0 )
    
    ssl =&gt; 0|1          - Run a secure server using SSL.  You must
                          specify ssl_key, ssl_cert, and ssl_ca if
                          set this to 1.
                          ( Default: 0 )
    ssl_ca =&gt; string    - Path to the SSL ca file.
                          ( Default: undef )
    ssl_cert =&gt; string  - Path to the SSL cert file.
                          ( Default: undef )
    ssl_key =&gt; string   - Path to the SSL key file.
                          ( Default: undef )
    type =&gt; string      - What kind of server to create?  Available
                          types are:
                            single  - single process/no forking
                            forking - preforking server
                          (Default: &quot;single&quot;)
</pre> <h3>AddServerTokens(token,[token,...])</h3>
<p>Adds one or more tokens onto the Server header line that the server sends back in a response. The list is separated by a ; to distinguish the various tokens from each other.</p>

<pre>  $server-&gt;AddServerTokens(&quot;test/1.3&quot;);
</pre>
<p>This would result in the following header being sent in a response:</p>
<p>HTTP/1.1 200 Server: Net::HTTPServer/0.9 test/1.3 Content-Type: text/html ...</p> <h3>Process(timeout)</h3>
<p>Listens for incoming requests and responds back to them. This function will block, unless a timeout is specified, then it will block for that number of seconds before returning. Useful for embedding this into other programs and still letting the other program get some CPU time.</p> <h3>RegisterAuth(method,url,realm,function)</h3>
<p>Protect the URL using the Authentication method provided. The supported methods are: &quot;Basic&quot; and &quot;Digest&quot;.</p>
<p>When a URL with a path component that matchs the specified URL is requested the server requests that the client perform the specified of authentication for the given realm. When the URL is accessed the second time, the client provides the authentication pieces and the server parses the pieces and using the return value from the specified function answers the request. The function is called with the username and the URL they are trying to access. It is required that the function return a two item list with a return code and the users's password.</p>
<p>The valid return codes are:</p>

<pre>  200   The user exists and is allowed to access
        this URL.  Return the password.
        return( &quot;200&quot;, password )
  401   The user does not exist.  Obviously you
        do not have to return a password in this
        case.
        return( &quot;401&quot; )
  403   The user is forbidden to access this URL.
        (You must still return the password because
        if the user did not auth, then we do not want
        to tip off the bad people that this username
        is valid.)
        return( &quot;403&quot;, password )
</pre>
<p>The reasoning for having the function return the password is that Digest authentication is just complicated enough that asking you to write part of logic would be considered rude. By just having you give the server the password we can keep the whole Auth interface simple.</p>
<p>Here is an example:</p>

<pre>  $server-&gt;RegisterAuth(&quot;Basic&quot;,&quot;/foo/bar.pl&quot;,&quot;Secure&quot;,\&amp;testBasic);
  sub testBasic
  {
      my $url = shift;
      my $user = shift;
      my $password = &amp;lookupPassword($user);
      
      return(&quot;401&quot;,&quot;&quot;) unless defined($password);
      
      if (($url eq &quot;/foo/bar.pl&quot;) &amp;&amp; ($user eq &quot;dr_evil&quot;))
      {
          return (&quot;403&quot;,$password);
      }
      return (&quot;200&quot;,$password);
  }
  sub lookupPassword
  {
      my $user = shift;
      my %passwd;
      $passwd{larry}   = &quot;wall&quot;;
      $passwd{dr_evil} = &quot;1million&quot;;
      return unless exists($passwd{$user});
      return $passwd{$user};
  }
</pre>
<p>Start a server with that, and the following RegisterURL example, and point your browser to:</p>

<pre>  http://localhost:9000/foo/bar.pl?test=bing&amp;test2=bong
</pre>
<p>You should be prompted for a userid and password, entering &quot;larry&quot; and &quot;wall&quot; will allow you to see the page. Entering &quot;dr_evil&quot; and &quot;1million&quot; should result in getting a Forbidden page (and likely needing to restart your browser). Entering any other userid or password should result in you being asked again.</p>
<p>If you have a handler for both RegisterURL and RegisterAuth, then your function for RegisterURL can find the identify of the user in the &quot;$env-&gt;{'REMOTE_USER'}&quot; hash entry. This is similar to CGI scripts.</p>
<p>You can have multiple handlers for different URLs. If you do this, then the longest complete URL handler will be called. For example, if you have handlers for &quot;/foo/bar.pl&quot; and &quot;/foo&quot;, and a URL of &quot;/foo/bar.pl&quot; is called, then the handler &quot;/foo/bar.pl&quot; is called to authorize this request, but if a URL of &quot;/foo/bar.html&quot; is called, then the handler &quot;/foo&quot; is called.</p>
<p>Only complete directories are matched, so if you had a handler for &quot;/foo/bar&quot;, then it would not be called for either /foo/bar.pl or &quot;/foo/bar.html&quot;.</p> <h3>RegisterRegex(regex,function)</h3>
<p>Register the function with the provided regular expression. When a URL that matches that regular expression is requested, the function is called and passed the environment (GET+POST) so that it can do something meaningfiul with them. For more information on how the function is called and should be used see the section on RegisterURL below.</p>

<pre>  $server-&gt;RegisterRegex(&quot;.*.news$&quot;,\&amp;news);
</pre>
<p>This will match any URL that ends in &quot;.news&quot; and call the &amp;news function. The URL that the user request can be retrieved via the Request object ($reg-&gt;<b>Path()</b>).</p> <h3>RegisterRegex(hash ref)</h3>
<p>Instead of calling RegisterRegex a bunch of times, you can just pass it a hash ref containing Regex/callback pairs.</p>

<pre>  $server-&gt;RegisterRegex({
                           &quot;.*.news$&quot; =&gt; \&amp;news,
                           &quot;.*.foo$&quot; =&gt; \&amp;foo,
                         });
</pre> <h3>RegisterURL(url,function)</h3>
<p>Register the function with the provided URL. When that URL is requested, the function is called and passed in the environment (GET+POST) so that it can do something meaningful with them. A simple handler looks like:</p>

<pre>  $server-&gt;RegisterURL(&quot;/foo/bar.pl&quot;,\&amp;test);
  sub test
  {
      my $req = shift;             # Net::HTTPServer::Request object
      my $res = $req-&gt;Response();  # Net::HTTPServer::Response object
      $res-&gt;Print(&quot;&lt;html&gt;\n&quot;);
      $res-&gt;Print(&quot;  &lt;head&gt;\n&quot;);
      $res-&gt;Print(&quot;    &lt;title&gt;This is a test&lt;/title&gt;\n&quot;);
      $res-&gt;Print(&quot;  &lt;/head&gt;\n&quot;);
      $res-&gt;Print(&quot;  &lt;body&gt;\n&quot;);
      $res-&gt;Print(&quot;    &lt;pre&gt;\n&quot;);
      foreach my $var (keys(%{$req-&gt;Env()}))
      {
          $res-&gt;Print(&quot;$var -&gt; &quot;.$req-&gt;Env($var).&quot;\n&quot;);
      }
      
      $res-&gt;Print(&quot;    &lt;/pre&gt;\n&quot;);
      $res-&gt;Print(&quot;  &lt;/body&gt;\n&quot;);
      $res-&gt;Print(&quot;&lt;/html&gt;\n&quot;);
      return $res;
  }
</pre>
<p>Start a server with that and point your browser to:</p>

<pre>  http://localhost:9000/foo/bar.pl?test=bing&amp;test2=bong
</pre>
<p>You should see a page titled &quot;This is a test&quot; with this body:</p>

<pre>  test -&gt; bing
  test2 -&gt; bong
</pre> <h3>RegisterURL(hash ref)</h3>
<p>Instead of calling RegisterURL a bunch of times, you can just pass it a hash ref containing URL/callback pairs.</p>

<pre>  $server-&gt;RegisterURL({
                         &quot;/foo/bar.pl&quot; =&gt; \&amp;test1,
                         &quot;/foo/baz.pl&quot; =&gt; \&amp;test2,
                       });
</pre>
<p>See <b>RegisterURL()</b> above for more information on how callbacks work.</p> <h3><b>Start()</b></h3>
<p>Starts the server based on the config options passed to <b>new()</b>. Returns the port number the server is listening on, or undef if the server was unable to start.</p> <h3><b>Stop()</b></h3>
<p>Shuts down the socket connection and cleans up after itself.</p> <h2>SESSIONS</h2>
<p>Net::HTTPServer provides support for server-side sessions much like PHP's session model. A handler that you register can ask that the request object start a new session. It will check a cookie value to see if an existing session exists, if not it will create a new one with a unique key.</p>
<p>You can store any arbitrary Perl data structures in the session. The next time the user accesses your handler, you can restore those values and have them available again. When you are done, simple destroy the session.</p> <h2>HEADERS</h2>
<p>Net::HTTPServer sets a few headers automatically. Due to the timing of events, you cannot get to those headers programatically, so we will discuss them general.</p>
<p>Obviously for file serving, errors, and authentication it sends back all of the appropriate headers. You likely do not need to worry about those cases. In RegisterURL mode though, here are the headers that are added:</p>

<pre>   Accept-Ranges: none                    (not supported)
   Allow: GET, HEAD, POST, TRACE
   Content-Length: &lt;length of response&gt;
   Connection: close                      (not supported)
   Content-Type: text/html                (unless you set it)
   Date: &lt;current time&gt;
   Server: &lt;version of Net::HTTPServer
            plus what you add using the
            AddServerTokens method&gt;
</pre>
<p>If you have any other questions about what is being sent, try using DEBUG (later section).</p> <h2>DEBUG</h2>
<p>When you are writing your application you might see behavior that is unexpected. I've found it useful to check some debugging statements that I have in the module to see what it is doing. If you want to turn debugging on simply provide the debug =&gt; [ zones ] option when creating the server. You can optionally specify a file to write the log into instead of STDOUT by specifying the debuglog =&gt; file option.</p>
<p>I've coded the modules debugging using the concept of zones. Each zone (or task) has it's own debug messages and you can enable/disable them as you want to. Here are the list of available zones:</p>

<pre>  INIT - Initializing the sever
  PROC - Processing a request
  REQ  - Parsing requests
  RESP - Returning the response (file contents are not printed)
  AUTH - Handling and authentication request
  FILE - Handling a file system request.
  READ - Low-level read
  SEND - Low-level send (even prints binary characters)
  ALL  - Turn all of the above on.
</pre>
<p>So as an example:</p>

<pre>  my $server = new Net::HTTPServer(..., debug=&gt;[&quot;REQ&quot;,&quot;RESP&quot;],...);
</pre>
<p>That would show all requests and responses.</p> <h2>AUTHOR</h2>
<p>Ryan Eatmon</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2005 Ryan Eatmon &lt;reatmon@mail.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
