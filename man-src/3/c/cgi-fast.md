---
title: "CGI::Fast(3)"
name: "cgi-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-fast/"
description: "CGI::Fast – CGI Interface for Fast CGI"
---

<p>CGI::Fast – CGI Interface for Fast CGI</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Fast
        socket_path  =&gt; '9000',
        socket_perm  =&gt; 0777,
        listen_queue =&gt; 50;
    use CGI qw/ :standard /;
    $COUNTER = 0;
    # optional, will default to STDOUT, STDERR
    CGI::Fast-&gt;file_handles({
        fcgi_output_file_handle =&gt; IO::Handle-&gt;new,
        fcgi_error_file_handle  =&gt; IO::Handle-&gt;new,
    });
    while ($q = CGI::Fast-&gt;new) {
        process_request($q);
    }</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Fast is a subclass of the CGI object created by CGI.pm. It is specialized to work with the FCGI module, which greatly speeds up CGI scripts by turning them into persistently running server processes. Scripts that perform time-consuming initialization processes, such as loading large modules or opening persistent database connections, will see large performance improvements.</p>
<p>Note that as CGI::Fast is based on CGI.pm it is no longer advised as a way to write Perl web apps. See &lt;https://metacpan.org/pod/CGI#CGI.pm-HAS-BEEN-REMOVED-FROM-THE-PERL-CORE&gt; for more information about this</p> <h2>OTHER PIECES OF THE PUZZLE</h2>
<p>In order to use CGI::Fast you'll need the FCGI module. See http://www.cpan.org/ for details.</p> <h2>WRITING FASTCGI PERL SCRIPTS</h2>
<p>FastCGI scripts are persistent: one or more copies of the script are started up when the server initializes, and stay around until the server exits or they die a natural death. After performing whatever one-time initialization it needs, the script enters a loop waiting for incoming connections, processing the request, and waiting some more.</p>
<p>A typical FastCGI script will look like this:</p>

<pre>    #!perl
    use CGI::Fast;
    do_some_initialization();
    while ($q = CGI::Fast-&gt;new) {
        process_request($q);
    }
</pre>
<p>Each time there's a new request, CGI::Fast returns a CGI object to your loop. The rest of the time your script waits in the call to <b>new()</b>. When the server requests that your script be terminated, <b>new()</b> will return undef. You can of course exit earlier if you choose. A new version of the script will be respawned to take its place (this may be necessary in order to avoid Perl memory leaks in long-running scripts).</p>
<p>CGI.pm's default CGI object mode also works. Just modify the loop this way:</p>

<pre>    while (CGI::Fast-&gt;new) {
        process_request();
    }
</pre>
<p>Calls to <b>header()</b>, <b>start_form()</b>, etc. will all operate on the current request.</p> <h2>INSTALLING FASTCGI SCRIPTS</h2>
<p>See the FastCGI developer's kit documentation for full details. On the Apache server, the following line must be added to srm.conf:</p>

<pre>    AddType application/x-httpd-fcgi .fcgi
</pre>
<p>FastCGI scripts must end in the extension .fcgi. For each script you install, you must add something like the following to srm.conf:</p>

<pre>    FastCgiServer /usr/lib/cgi-bin/file_upload.fcgi -processes 2
</pre>
<p>This instructs Apache to launch two copies of file_upload.fcgi at startup time.</p> <h2>USING FASTCGI SCRIPTS AS CGI SCRIPTS</h2>
<p>Any script that works correctly as a FastCGI script will also work correctly when installed as a vanilla CGI script. However it will not see any performance benefit.</p> <h2>EXTERNAL FASTCGI SERVER INVOCATION</h2>
<p>FastCGI supports a TCP/IP transport mechanism which allows FastCGI scripts to run external to the webserver, perhaps on a remote machine. To configure the webserver to connect to an external FastCGI server, you would add the following to your srm.conf:</p>

<pre>    FastCgiExternalServer /usr/lib/cgi-bin/file_upload.fcgi -host sputnik:8888
</pre>
<p>Two environment variables affect how the &quot;CGI::Fast&quot; object is created, allowing &quot;CGI::Fast&quot; to be used as an external FastCGI server. (See &quot;FCGI&quot; documentation for &quot;FCGI::OpenSocket&quot; for more information.)</p>
<p>You can set these as ENV variables or imports in the use CGI::Fast statement. If the ENV variables are set then these will be favoured so you can override the import statements on the command line, etc.</p>
<dl> 
<dt>FCGI_SOCKET_PATH / socket_path</dt> 
<dd>The address (TCP/IP) or path (UNIX Domain) of the socket the external FastCGI script to which bind an listen for incoming connections from the web server.</dd> 
<dt>FCGI_SOCKET_PERM / socket_perm</dt> 
<dd>Permissions for UNIX Domain socket.</dd> 
<dt>FCGI_LISTEN_QUEUE / listen_queue</dt> 
<dd>Maximum length of the queue of pending connections, defaults to 100.</dd>
</dl>
<p>For example:</p>

<pre>    use CGI::Fast
        socket_path  =&gt; &quot;sputnik:8888&quot;,
        listen_queue =&gt; &quot;50&quot;
    ;
    use CGI qw/ :standard /;
    do_some_initialization();
    while ($q = CGI::Fast-&gt;new) {
        process_request($q);
    }
</pre>
<p>Or:</p>

<pre>    use CGI::Fast;
    use CGI qw/ :standard /;
    do_some_initialization();
    $ENV{FCGI_SOCKET_PATH} = &quot;sputnik:8888&quot;;
    $ENV{FCGI_LISTEN_QUEUE} = 50;
    while ($q = CGI::Fast-&gt;new) {
        process_request($q);
    }
</pre>
<p>Note the importance of having use CGI after use CGI::Fast as this will prevent any CGI import pragmas being overwritten by CGI::Fast. You can use CGI::Fast as a drop in replacement like so:</p>

<pre>    use CGI::Fast qw/ :standard /
</pre> <h2>FILE HANDLES</h2>
<p>FCGI defaults to using STDOUT and STDERR as its output filehandles - this may lead to unexpected redirect of output if you migrate scripts from CGI.pm to CGI::Fast. To get around this you can use the file_handles method, which you must do <b>before</b> the first call to CGI::Fast-&gt;new. For example using IO::Handle:</p>

<pre>    CGI::Fast-&gt;file_handles({
        fcgi_output_file_handle =&gt; IO::Handle-&gt;new,
        fcgi_error_file_handle  =&gt; IO::Handle-&gt;new,
    });
    while (CGI::Fast-&gt;new) {
        ..
    }
</pre>
<p>Overriding STDIN using the &quot;fcgi_input_file_handle&quot; key is also possible, however doing so is likely to break at least POST requests.</p> <h2>CAVEATS</h2>
<p>I haven't tested this very much.</p> <h2>LICENSE</h2>
<p>Copyright 1996-1998, Lincoln D. Stein. All rights reserved. Currently maintained by Lee Johnson</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Address bug reports and comments to:</p>

<pre>    https://github.com/leejo/cgi-fast
</pre> <h2>SEE ALSO</h2>
<p>CGI::Carp, CGI</p>
