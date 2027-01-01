---

title: "plackup(1)"
name: "plackup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plackup/"
description: "plackup – Run PSGI application with Plack handlers"
---

<p>plackup – Run PSGI application with Plack handlers</p> <h2>SYNOPSIS</h2>
<pre><code>  # read your app from app.psgi file
  plackup
  # choose .psgi file from ARGV[0] (or with -a option)
  plackup hello.psgi
  # switch server implementation with --server (or -s)
  plackup --server HTTP::Server::Simple --port 9090 --host 127.0.0.1 test.psgi
  # use UNIX socket to run FCGI daemon
  plackup -s FCGI --listen /tmp/fcgi.sock myapp.psgi
  # launch FCGI external server on port 9090
  plackup -s FCGI --port 9090</code></pre><h2>DESCRIPTION</h2>
<p>plackup is a command line utility to run PSGI applications from the command line.</p>
<p>plackup automatically figures out the environment it is run in, and runs your application in that environment. FastCGI, CGI, AnyEvent and others can all be detected. See Plack::Loader for the authoritative list.</p>
<p>&quot;plackup&quot; assumes you have an &quot;app.psgi&quot; script in your current directory. The last statement of &quot;app.psgi&quot; should be a code reference that is a PSGI application:</p>

<pre>  #!/usr/bin/perl
  use MyApp;
  my $application = MyApp-&gt;new;
  my $app = sub { $application-&gt;run_psgi(@_) };
</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt>.psgi</dt> 
<dd> <pre>  plackup --host 127.0.0.1 --port 9090 /path/to/app.psgi
    </pre> <p>The first non-option argument is used as a &quot;.psgi&quot; file path. You can also set this path with &quot;-a&quot; or &quot;--app&quot;. If omitted, the default file path is &quot;app.psgi&quot; in the current directory.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-a, --app</dt> 
<dd>Specifies the full path to a &quot;.psgi&quot; script. You may alternately provide this path as the first argument to &quot;plackup&quot;.</dd> 
<dt>-e</dt> 
<dd>Evaluates the given perl code as a PSGI app, much like perl's &quot;-e&quot; option:  <pre>  plackup -e 'sub { my $env = shift; return [ ... ] }'
    </pre> <p>It is also handy when you want to run a custom application like Plack::App::*.</p>  <pre>  plackup -MPlack::App::File -e 'Plack::App::File-&gt;new(...)-&gt;to_app'
    </pre> <p>You can also specify &quot;-e&quot; option with &quot;.psgi&quot; file path to wrap the application with middleware configuration from the command line. You can also use Plack::Builder DSL syntax inside &quot;-e&quot; code. For example:</p>  <pre>  plackup -e 'enable &quot;Auth::Basic&quot;, authenticator =&gt; ...;' myapp.psgi
    </pre> <p>is equivalent to the PSGI application:</p>  <pre>  use Plack::Builder;
  use Plack::Util;
  
  builder {
      enable &quot;Auth::Basic&quot;, authenticator =&gt; ...;
      Plack::Util::load_psgi(&quot;myapp.psgi&quot;);
  };
    </pre> <p>Note that when you use &quot;-e&quot; option to enable middleware, plackup doesn't assume the implicit &quot;app.psgi&quot; path. You must either pass the path to your &quot;.psgi&quot; file in the command line arguments or load the application inside &quot;-e&quot; after the &quot;enable&quot;.</p>  <pre>  plackup                                # Runs app.psgi
  plackup -e 'enable &quot;Foo&quot;'              # Doesn't work!
  plackup -e 'enable &quot;Foo&quot;' app.psgi     # Works
  plackup -e 'enable &quot;Foo&quot;; sub { ... }' # Works
    </pre> </dd> 
<dt>-o, --host</dt> 
<dd>Binds to a TCP interface. Defaults to undef, which lets most server backends bind to the any (*) interface. This option is only valid for servers which support TCP sockets.</dd> 
<dt>-p, --port</dt> 
<dd>Binds to a TCP port. Defaults to 5000. This option is only valid for servers which support TCP sockets. <p>Note: default port 5000 may conflict with AirPlay server on MacOS 12 (Monterey) or later.</p> </dd> 
<dt>-s, --server, the &quot;PLACK_SERVER&quot; environment variable</dt> 
<dd>Selects a specific server implementation to run on. When provided, the &quot;-s&quot; or &quot;--server&quot; flag will be preferred over the environment variable. <p>If no option is given, plackup will try to detect the <i>best</i> server implementation based on the environment variables as well as modules loaded by your application in %INC. See Plack::Loader for details.</p> </dd> 
<dt>-S, --socket</dt> 
<dd>Listens on a UNIX domain socket path. Defaults to undef. This option is only valid for servers which support UNIX sockets.</dd> 
<dt>-l, --listen</dt> 
<dd>Listens on one or more addresses, whether &quot;HOST:PORT&quot;, &quot;:PORT&quot;, or &quot;PATH&quot; (without colons). You may use this option multiple times to listen on multiple addresses, but the server will decide whether it supports multiple interfaces.</dd> 
<dt>-D, --daemonize</dt> 
<dd>Makes the process run in the background. It's up to the backend server/handler implementation whether this option is respected or not.</dd> 
<dt>-I</dt> 
<dd>Specifies Perl library include paths, like &quot;perl&quot;'s -I option. You may add multiple paths by using this option multiple times.</dd> 
<dt>-M</dt> 
<dd>Loads the named modules before loading the app's code. You may load multiple modules by using this option multiple times. <p>In combination with &quot;-r&quot; or &quot;-R&quot; may not have the desired restart effect when the loaded module is changed in the development directory. To avoid this problem you need to load the module with the app code using &quot;-e&quot;.</p> </dd> 
<dt>-E, --env, the &quot;PLACK_ENV&quot; environment variable.</dt> 
<dd>Specifies the environment option. Setting this value with &quot;-E&quot; or &quot;--env&quot; also writes to the &quot;PLACK_ENV&quot; environment variable. This allows applications or frameworks to tell which environment setting the application is running on.  <pre>  # These two are the same
  plackup -E deployment
  env PLACK_ENV=deployment plackup
    </pre> <p>Common values are &quot;development&quot;, &quot;deployment&quot;, and &quot;test&quot;. The default value is &quot;development&quot;, which causes &quot;plackup&quot; to load the middleware components: <i>AccessLog</i>, <i>StackTrace</i>, and <i>Lint</i> unless &quot;--no-default-middleware&quot; is set.</p> </dd> 
<dt>--no-default-middleware</dt> 
<dd>This prevents loading the default middleware stack even when Plack environment (i.e. &quot;-E&quot; or &quot;PLACK_ENV&quot;) is set to &quot;development&quot;.</dd> 
<dt>-r, --reload</dt> 
<dd>Makes plackup restart the server whenever a file in your development directory changes. This option by default watches the &quot;lib&quot; directory and the base directory where <i>.psgi</i> file is located. Use &quot;-R&quot; to watch other directories. <p>Reloading will delay the compilation of your application. Automatic server detection (see &quot;-s&quot; above) may not behave as you expect, if plackup needs to scan your application for the modules it uses. Avoid problems by specifying &quot;-s&quot; explicitly when using &quot;-r&quot; or &quot;-R&quot;.</p> <p>To avoid problems with changes to preloaded modules see documentation for &quot;-M&quot;.</p> </dd> 
<dt>-R, --Reload</dt> 
<dd>Makes plackup restart the server whenever a file in any of the given directories changes. &quot;-R&quot; and &quot;--Reload&quot; take a comma-separated list of paths:  <pre>  plackup -R /path/to/project/lib,/path/to/project/templates
    </pre> <p>To avoid problems with changes to preloaded modules see documentation for &quot;-M&quot;.</p> </dd> 
<dt>-L, --loader</dt> 
<dd>Specifies the server loading subclass that implements how to run the server. Available options are <i>Plack::Loader</i> (default), <i>Restarter</i> (automatically set when &quot;-r&quot; or &quot;-R&quot; is used), <i>Delayed</i>, and <i>Shotgun</i>. <p>See Plack::Loader::Delayed and Plack::Loader::Shotgun for more details.</p> </dd> 
<dt>--access-log</dt> 
<dd>Specifies the pathname of a file where the access log should be written. By default, in the development environment access logs will go to STDERR.</dd> 
<dt>--path</dt> 
<dd>Specify the root path of your app (&quot;SCRIPT_NAME&quot; in PSGI env) to run. The following two commands are roughly the same.  <pre>  plackup --path /foo app.psgi
  plackup -e 'mount &quot;/foo&quot; =&gt; Plack::Util::load_psgi(&quot;app.psgi&quot;)'
    </pre> </dd>
</dl>
<p>Other options that starts with &quot;--&quot; are passed through to the backend server. See each Plack::Handler backend's documentation for more details on their available options.</p> <h2>SEE ALSO</h2>
<p>Plack::Runner Plack::Loader</p>
