---
title: "FCGI(3)"
name: "fcgi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi/"
description: "FCGI – Fast CGI module"
---

<p>FCGI – Fast CGI module</p> <h2>SYNOPSIS</h2>
<pre><code>    use FCGI;
    my $count = 0;
    my $request = FCGI::Request();
    while($request-&gt;Accept() &gt;= 0) {
        print("Content-type: text/html\r\n\r\n", ++$count);
    }</code></pre><h2>DESCRIPTION</h2>
<p>Functions:</p>
<dl> 
<dt>FCGI::Request</dt> 
<dd>Creates a request handle. It has the following optional parameters:</dd>
</dl> <dl> 
<dt>input perl file handle (default: \*STDIN)</dt> 
 
<dt>output perl file handle (default: \*STDOUT)</dt> 
 
<dt>error perl file handle (default: \*STDERR)</dt> 
<dd>These filehandles will be setup to act as input/output/error on successful Accept.</dd> 
<dt>environment hash reference (default: \%ENV)</dt> 
<dd>The hash will be populated with the environment.</dd> 
<dt>socket (default: 0)</dt> 
<dd>Socket to communicate with the server. Can be the result of the OpenSocket function. For the moment, it's the file descriptor of the socket that should be passed. This may change in the future. <p>You should only use your own socket if your program is not started by a process manager such as mod_fastcgi (except for the FastCgiExternalServer case) or cgi-fcgi. If you use the option, you have to let your FastCGI server know which port (and possibly server) your program is listening on. See remote.pl for an example.</p> </dd> 
<dt>flags (default: FCGI::FAIL_ACCEPT_ON_INTR)</dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt>FCGI::FAIL_ACCEPT_ON_INTR</dt> 
<dd>If set, Accept will fail if interrupted. It not set, it will just keep on waiting.</dd>
</dl>  <p>Example usage: <br/> my $req = FCGI::Request;</p>
<p>or: <br/> my %env; <br/> my $in = new IO::Handle; <br/> my $out = new IO::Handle; <br/> my $err = new IO::Handle; <br/> my $req = FCGI::Request($in, $out, $err, \%env);</p> <dl> 
<dt>FCGI::OpenSocket(path, backlog)</dt> 
<dd>Creates a socket suitable to use as an argument to Request.</dd>
</dl> <dl> 
<dt>path</dt> 
<dd>Pathname of socket or colon followed by local tcp port. Note that some systems take file permissions into account on Unix domain sockets, so you'll have to make sure that the server can write to the created file, by changing the umask before the call and/or changing permissions and/or group of the file afterwards.</dd> 
<dt>backlog</dt> 
<dd>Maximum length of the queue of pending connections. If a connection request arrives with the queue full the client may receive an error with an indication of ECONNREFUSED.</dd>
</dl> 
<dl> 
<dt>FCGI::CloseSocket(socket)</dt> 
<dd>Close a socket opened with OpenSocket.</dd> 
<dt>$req-&gt;<b>Accept()</b></dt> 
<dd>Accepts a connection on $req, attaching the filehandles and populating the environment hash. Returns 0 on success. If a connection has been accepted before, the old one will be finished first. <p>Note that unlike with the old interface, no die and warn handlers are installed by default. This means that if you are not running an sfio enabled perl, any warn or die message will not end up in the server's log by default. It is advised you set up die and warn handlers yourself. FCGI.pm contains an example of die and warn handlers.</p> </dd> 
<dt>$req-&gt;<b>Finish()</b></dt> 
<dd>Finishes accepted connection. Also detaches filehandles.</dd> 
<dt>$req-&gt;<b>Flush()</b></dt> 
<dd>Flushes accepted connection.</dd> 
<dt>$req-&gt;<b>Detach()</b></dt> 
<dd>Temporarily detaches filehandles on an accepted connection.</dd> 
<dt>$req-&gt;<b>Attach()</b></dt> 
<dd>Re-attaches filehandles on an accepted connection.</dd> 
<dt>$req-&gt;<b>LastCall()</b></dt> 
<dd>Tells the library not to accept any more requests on this handle. It should be safe to call this method from signal handlers. <p>Note that this method is still experimental and everything about it, including its name, is subject to change.</p> </dd> 
<dt>$env = $req-&gt;<b>GetEnvironment()</b></dt> 
<dd>Returns the environment parameter passed to FCGI::Request.</dd> 
<dt>($in, $out, $err) = $req-&gt;<b>GetHandles()</b></dt> 
<dd>Returns the file handle parameters passed to FCGI::Request.</dd> 
<dt>$isfcgi = $req-&gt;<b>IsFastCGI()</b></dt> 
<dd>Returns whether or not the program was run as a FastCGI.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>FCGI.pm isn't Unicode aware, only characters within the range 0x00-0xFF are supported. Attempts to output strings containing characters above 0xFF results in a exception: (F) &quot;Wide character in %s&quot;.</p>
<p>Users who wants the previous (FCGI.pm &lt;= 0.68) incorrect behavior can disable the exception by using the &quot;bytes&quot; pragma.</p>

<pre>    {
        use bytes;
        print &quot;\x{263A}&quot;;
    }
</pre> <h2>AUTHOR</h2>
<p>Sven Verdoolaege &lt;skimo@kotnet.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyrighted (c) 1996 by by Open Market, Inc.</p>
<p>See the LICENSE file in this distribution for information on usage and redistribution of this file, and for a DISCLAIMER OF ALL WARRANTIES.</p>
