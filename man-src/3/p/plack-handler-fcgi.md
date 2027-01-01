---
title: "Plack::Handler::FCGI(3)"
name: "plack-handler-fcgi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-fcgi/"
description: "Plack::Handler::FCGI – FastCGI handler for Plack"
---

<p>Plack::Handler::FCGI – FastCGI handler for Plack</p> <h2>SYNOPSIS</h2>
<pre><code>  # Run as a standalone daemon
  plackup -s FCGI --listen /tmp/fcgi.sock --daemonize --nproc 10
  # Run from your web server like mod_fastcgi
  #!/usr/bin/env plackup -s FCGI
  my $app = sub { ... };
  # Roll your own
  my $server = Plack::Handler::FCGI-&gt;new(
      nproc  =&gt; $num_proc,
      listen =&gt; [ $port_or_socket ],
      detach =&gt; 1,
  );
  $server-&gt;run($app);</code></pre><h2>DESCRIPTION</h2>
<p>This is a handler module to run any PSGI application as a standalone FastCGI daemon or a .fcgi script.</p> <h3>OPTIONS</h3>
<dl> 
<dt>listen</dt> 
<dd> <pre>    listen =&gt; [ '/path/to/socket' ]
    listen =&gt; [ ':8080' ]
    </pre> <p>Listen on a socket path, hostname:port, or :port.</p> </dd> 
<dt>port</dt> 
<dd>listen via TCP on port on all interfaces (Same as &quot;listen =&gt; &quot;:$port&quot;&quot;)</dd> 
<dt>leave-umask</dt> 
<dd>Set to 1 to disable setting umask to 0 for socket open</dd> 
<dt>nointr</dt> 
<dd>Do not allow the listener to be interrupted by Ctrl+C</dd> 
<dt>nproc</dt> 
<dd>Specify a number of processes for FCGI::ProcManager</dd> 
<dt>pid</dt> 
<dd>Specify a filename for the pid file</dd> 
<dt>manager</dt> 
<dd>Specify either a FCGI::ProcManager subclass, or an actual FCGI::ProcManager-compatible object. If you do not want a FCGI::ProcManager but instead run in a single process, set this to undef.  <pre>  use FCGI::ProcManager::Dynamic;
  Plack::Handler::FCGI-&gt;new(
      manager =&gt; FCGI::ProcManager::Dynamic-&gt;new(...),
  );
    </pre> </dd> 
<dt>daemonize</dt> 
<dd>Daemonize the process.</dd> 
<dt>proc-title</dt> 
<dd>Specify process title</dd> 
<dt>keep-stderr</dt> 
<dd>Send psgi.errors to STDERR instead of to the FCGI error stream.</dd> 
<dt>backlog</dt> 
<dd>Maximum length of the queue of pending connections, defaults to 100.</dd>
</dl> <h3>EXTENSIONS</h3>
<p>Supported PSGI::Extensions.</p>
<dl> 
<dt>psgix.cleanup</dt> 
<dd> <pre>    push @{ $env-&gt;{'psgix.cleanup.handlers'} }, sub { warn &quot;Did this later&quot; }
        if $env-&gt;{'psgix.cleanup'};
    </pre> <p>Supports the &quot;psgix.cleanup&quot; extension, in order to use it, just push a callback onto &quot;$env-&gt;{'psgix.cleanup.handlers'&quot;. These callbacks are run after the &quot;pm_post_dispatch&quot; hook.</p> </dd> 
<dt>psgix.harakiri</dt> 
<dd> <pre>    $env-&gt;{'psgix.harakiri.commit'} = 1
        if $env-&gt;{'psgix.harakiri'};
    </pre> <p>If there is a &quot;manager&quot;, then &quot;psgix.harakiri&quot; will be enabled and setting &quot;$env-&gt;{'psgix.harakiri.commit'}&quot; to a true value will cause &quot;$manager-&gt;pm_exit&quot; to be called after the request is finished.</p> </dd>
</dl> <h3>WEB SERVER CONFIGURATIONS</h3>
<p>In all cases, you will want to install FCGI and FCGI::ProcManager. You may find it most convenient to simply install Task::Plack which includes both of these.</p>
<p><i>nginx</i></p>
<p>This is an example nginx configuration to run your FCGI daemon on a Unix domain socket and run it at the server's root URL (/).</p>

<pre>  http {
    server {
      listen 3001;
      location / {
        set $script &quot;&quot;;
        set $path_info $uri;
        fastcgi_pass unix:/tmp/fastcgi.sock;
        fastcgi_param  SCRIPT_NAME      $script;
        fastcgi_param  PATH_INFO        $path_info;
        fastcgi_param  QUERY_STRING     $query_string;
        fastcgi_param  REQUEST_METHOD   $request_method;
        fastcgi_param  CONTENT_TYPE     $content_type;
        fastcgi_param  CONTENT_LENGTH   $content_length;
        fastcgi_param  REQUEST_URI      $request_uri;
        fastcgi_param  SERVER_PROTOCOL  $server_protocol;
        fastcgi_param  REMOTE_ADDR      $remote_addr;
        fastcgi_param  REMOTE_PORT      $remote_port;
        fastcgi_param  SERVER_ADDR      $server_addr;
        fastcgi_param  SERVER_PORT      $server_port;
        fastcgi_param  SERVER_NAME      $server_name;
      }
    }
  }
</pre>
<p>If you want to host your application in a non-root path, then you should mangle this configuration to set the path to &quot;SCRIPT_NAME&quot; and the rest of the path in &quot;PATH_INFO&quot;.</p>
<p>See &lt;https://www.nginx.com/resources/wiki/start/topics/examples/fastcgiexample/&gt; for more details.</p>
<p><i>Apache mod_fastcgi</i></p>
<p>After installing &quot;mod_fastcgi&quot;, you should add the &quot;FastCgiExternalServer&quot; directive to your Apache config:</p>

<pre>  FastCgiExternalServer /tmp/myapp.fcgi -socket /tmp/fcgi.sock
  ## Then set up the location that you want to be handled by fastcgi:
  # EITHER from a given path
  Alias /myapp/ /tmp/myapp.fcgi/
  # OR at the root
  Alias / /tmp/myapp.fcgi/
</pre>
<p>Now you can use plackup to listen to the socket that you've just configured in Apache.</p>

<pre>  $  plackup -s FCGI --listen /tmp/myapp.sock psgi/myapp.psgi
</pre>
<p>The above describes the &quot;standalone&quot; method, which is usually appropriate. There are other methods, described in more detail at &quot;Standalone_server_mode&quot; in Catalyst::Engine::FastCGI (with regards to Catalyst, but which may be set up similarly for Plack).</p>
<p>See also &lt;http://www.fastcgi.com/mod_fastcgi/docs/mod_fastcgi.html#FastCgiExternalServer&gt; for more details.</p>
<p><i>lighttpd</i></p>
<p>To host the app in the root path, you're recommended to use lighttpd 1.4.23 or newer with &quot;fix-root-scriptname&quot; flag like below.</p>

<pre>  fastcgi.server = ( &quot;/&quot; =&gt;
     ((
       &quot;socket&quot; =&gt; &quot;/tmp/fcgi.sock&quot;,
       &quot;check-local&quot; =&gt; &quot;disable&quot;,
       &quot;fix-root-scriptname&quot; =&gt; &quot;enable&quot;,
     ))
</pre>
<p>If you use lighttpd older than 1.4.22 where you don't have &quot;fix-root-scriptname&quot;, mounting apps under the root causes wrong &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot; set. Also, mounting under the empty root (&quot;&quot;) or a path that has a trailing slash would still cause weird values set even with &quot;fix-root-scriptname&quot;. In such cases you can use Plack::Middleware::LighttpdScriptNameFix to fix it.</p>
<p>To mount in the non-root path over TCP:</p>

<pre>  fastcgi.server = ( &quot;/foo&quot; =&gt;
     ((
       &quot;host&quot; = &quot;127.0.0.1&quot;,
       &quot;port&quot; = &quot;5000&quot;,
       &quot;check-local&quot; =&gt; &quot;disable&quot;,
     ))
</pre>
<p>It's recommended that your mount path does <b>NOT</b> have the trailing slash. If you <i>really</i> need to have one, you should consider using Plack::Middleware::LighttpdScriptNameFix to fix the wrong <b>PATH_INFO</b> values set by lighttpd.</p> <h3>Authorization</h3>
<p>Most fastcgi configuration does not pass &quot;Authorization&quot; headers to &quot;HTTP_AUTHORIZATION&quot; environment variable by default for security reasons. Authentication middleware such as Plack::Middleware::Auth::Basic or Catalyst::Authentication::Credential::HTTP requires the variable to be set up. Plack::Handler::FCGI supports extracting the &quot;Authorization&quot; environment variable when it is configured that way.</p>
<p>Apache2 with mod_fastcgi:</p>

<pre>  --pass-header Authorization
</pre>
<p>mod_fcgid:</p>

<pre>  FcgidPassHeader Authorization
</pre> <h3>Server::Starter</h3>
<p>This plack handler supports Server::Starter as a superdaemon. Simply launch plackup from start_server with a path option. The listen option is ignored when launched from Server::Starter.</p>

<pre>  start_server --path=/tmp/socket -- plackup -s FCGI app.psgi
</pre> <h2>SEE ALSO</h2>
<p>Plack</p>
