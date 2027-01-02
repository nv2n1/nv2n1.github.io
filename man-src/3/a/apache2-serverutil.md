---
title: "Apache2::ServerUtil(3)"
name: "apache2-serverutil"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-serverutil/"
description: "Apache2::ServerUtil – Perl API for Apache server record utils"
---

<p>Apache2::ServerUtil – Perl API for Apache server record utils</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::ServerUtil ();
  $s = Apache2::ServerUtil-&gt;server;
  
  # push config
  $s-&gt;add_config(['ServerTokens off']);
  
  # add components to the Server signature
  $s-&gt;add_version_component("MyModule/1.234");
  
  # access PerlSetVar/PerlAddVar values
  my $srv_cfg = $s-&gt;dir_config;
  
  # check command line defines
  print "this is mp2"
      if Apache2::ServerUtil::exists_config_define('MODPERL2');
  
  # get PerlChildExitHandler configured handlers
  @handlers = @{ $s-&gt;get_handlers('PerlChildExitHandler') || []};
  
  # server build and version info:
  $when_built = Apache2::ServerUtil::get_server_built(); 
  $description = Apache2::ServerUtil::get_server_description(); 
  $banner = Apache2::ServerUtil::get_server_banner(); 
  
  # ServerRoot value
  $server_root = Apache2::ServerUtil::server_root();
  
  # get 'conf/' dir path (avoid using this function!)
  my $dir = Apache2::ServerUtil::server_root_relative($r-&gt;pool, 'conf');
  
  # set child_exit handlers
  $r-&gt;set_handlers(PerlChildExitHandler =&gt; \&amp;handler);
  
  # server level PerlOptions flags lookup
  $s-&gt;push_handlers(ChildExit =&gt; \&amp;child_exit)
      if $s-&gt;is_perl_option_enabled('ChildExit');
  
  # extend HTTP to support a new method
  $s-&gt;method_register('NEWGET');
  
  # register server shutdown callback
  Apache2::ServerUtil::server_shutdown_register_cleanup(sub { Apache2::Const::OK });
  
  # do something only when the server restarts
  my $cnt = Apache2::ServerUtil::restart_count();
  do_something_once() if $cnt &gt; 1;
  
  # get the resolved ids from Group and User entries
  my $user_id  = Apache2::ServerUtil-&gt;user_id;
  my $group_id = Apache2::ServerUtil-&gt;group_id;</code></pre><h2>Description</h2>
<p>&quot;Apache2::ServerUtil&quot; provides the Apache server object utilities API.</p> <h2>Methods API</h2>
<p>&quot;Apache2::ServerUtil&quot; provides the following functions and/or methods:</p> <h3>&quot;add_config&quot;</h3>
<p>Dynamically add Apache configuration:</p>

<pre>  $s-&gt;add_config($lines);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $lines ( ARRAY ref )</dt> 
<dd>An ARRAY reference containing configuration lines per element, without the new line terminators.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$r-&gt;add_config&quot;</p>
<p>For example:</p>
<p>Add a configuration section at the server startup (e.g. from <i>startup.pl</i>):</p>

<pre>  use Apache2::ServerUtil ();
  my $conf = &lt;&lt;'EOC';
  PerlModule Apache2::MyExample
  &lt;Location /perl&gt;
    SetHandler perl-script
    PerlResponseHandler Apache2::MyExample
  &lt;/Location&gt;
  EOC
  Apache2::ServerUtil-&gt;server-&gt;add_config([split /\n/, $conf]);
</pre> <h3>&quot;add_version_component&quot;</h3>
<p>Add a component to the version string</p>

<pre>  $s-&gt;add_version_component($component);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $component ( string )</dt> 
<dd>The string component to add</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This function is usually used by modules to advertise themselves to the world. It's picked up by such statistics collectors, like netcraft.com, which accomplish that by connecting to various servers and grabbing the server version response header (&quot;Server&quot;). Some servers choose to fully or partially conceal that header.</p>
<p>This method should be invoked in the &quot;PerlPostConfigHandler&quot; phase, which will ensure that the Apache core version number will appear first.</p>
<p>For example let's add a component <i>&quot;Hikers, Inc/0.99999&quot;</i> to the server string at the server startup:</p>

<pre>  use Apache2::ServerUtil ();
  use Apache2::Const -compile =&gt; 'OK';
  
  Apache2::ServerUtil-&gt;server-&gt;push_handlers(
      PerlPostConfigHandler =&gt; \&amp;add_my_version);
  
  sub add_my_version {
      my ($conf_pool, $log_pool, $temp_pool, $s) = @_;
      $s-&gt;add_version_component(&quot;Hikers, Inc/0.99999&quot;);
      return Apache2::Const::OK;
  }
</pre>
<p>or of course you could register the &quot;PerlPostConfigHandler&quot; handler directly in <i>httpd.conf</i></p>
<p>Now when the server starts, you will something like:</p>

<pre>  [Thu Jul 15 12:15:28 2004] [notice] Apache/2.0.51-dev (Unix)
  mod_perl/1.99_15-dev Perl/v5.8.5 Hikers, Inc/0.99999
  configured -- resuming normal operations
</pre>
<p>Also remember that the &quot;ServerTokens&quot; directive value controls whether the component information is displayed or not.</p> <h3>&quot;dir_config&quot;</h3>
<p>&quot;$s-&gt;dir_config()&quot; provides an interface for the per-server variables specified by the &quot;PerlSetVar&quot; and &quot;PerlAddVar&quot; directives, and also can be manipulated via the &quot;APR::Table&quot; methods.</p>

<pre>  $table  = $s-&gt;dir_config();
  $value  = $s-&gt;dir_config($key);
  @values = $s-&gt;dir_config-&gt;get($key);
  $s-&gt;dir_config($key, $val);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg2: $key ( string )</dt> 
<dd>Key string</dd> 
<dt>opt arg3: $val ( string )</dt> 
<dd>Value string</dd> 
<dt>ret: ...</dt> 
<dd>Depends on the passed arguments, see further discussion</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>The keys are case-insensitive.</p>

<pre>  $t = $s-&gt;dir_config();
</pre>
<p><b>dir_config()</b> called in a scalar context without the $key argument returns a <i>HASH</i> reference blessed into the <i>APR::Table</i> class. This object can be manipulated via the <i>APR::Table</i> methods. For available methods see <i>APR::Table</i>.</p>

<pre>  @values = $s-&gt;dir_config-&gt;get($key);
</pre>
<p>To receive a list of values you must use get() method from the &quot;APR::Table&quot; class.</p>

<pre>  $value = $s-&gt;dir_config($key);
</pre>
<p>If the $key argument is passed in the scalar context only a single value will be returned. Since the table preserves the insertion order, if there is more than one value for the same key, the oldest value associated with the desired key is returned. Calling in the scalar context is also much faster, as it'll stop searching the table as soon as the first match happens.</p>

<pre>  $s-&gt;dir_config($key =&gt; $val);
</pre>
<p>If the $key and the $val arguments are used, the <b>set()</b> operation will happen: all existing values associated with the key $key (and the key itself) will be deleted and $value will be placed instead.</p>

<pre>  $s-&gt;dir_config($key =&gt; undef);
</pre>
<p>If $val is <i>undef</i> the <b>unset()</b> operation will happen: all existing values associated with the key $key (and the key itself) will be deleted.</p> <h3>&quot;exists_config_define&quot;</h3>
<p>Check for a definition from the server startup command line (e.g. &quot;-DMODPERL2&quot;)</p>

<pre>  $result = Apache2::ServerUtil::exists_config_define($name);
</pre>
<dl> 
<dt>arg1: $name ( string )</dt> 
<dd>The define string to check for</dd> 
<dt>ret: $result ( boolean )</dt> 
<dd>true if defined, false otherwise</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  print &quot;this is mp2&quot;
      if Apache2::ServerUtil::exists_config_define('MODPERL2');
</pre> <h3>&quot;get_handlers&quot;</h3>
<p>Returns a reference to a list of handlers enabled for a given phase.</p>

<pre>  $handlers_list = $s-&gt;get_handlers($hook_name);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $hook_name ( string )</dt> 
<dd>a string representing the phase to handle.</dd> 
<dt>ret: $handlers_list (ref to an ARRAY of CODE refs)</dt> 
<dd>a list of references to the handler subroutines</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$r-&gt;add_config&quot;</p>
<p>For example:</p>
<p>A list of handlers configured to run at the <i>child_exit</i> phase:</p>

<pre>  @handlers = @{ $s-&gt;get_handlers('PerlChildExitHandler') || []};
</pre> <h3>&quot;get_server_built&quot;</h3>
<p>Get the date and time that the server was built</p>

<pre>  $when_built = Apache2::ServerUtil::get_server_built();
</pre>
<dl> 
<dt>ret: $when_built ( string )</dt> 
<dd>The server build time string</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;get_server_version&quot;</h3>
<p>Get the server version string</p>

<pre>  $version = Apache2::ServerUtil::get_server_version();
</pre>
<p>This function is deprecated. Use get_server_banner() instead.</p>
<dl> 
<dt>ret: $version ( string )</dt> 
<dd>The server version string</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;get_server_banner&quot;</h3>
<p>Get the server banner</p>

<pre> $banner = Apache2::ServerUtil::get_server_banner();
</pre>
<dl> 
<dt>ret: $banner ( string )</dt> 
<dd>The server banner</dd> 
<dt>since: 2.0.4</dt> 

</dl> <h3>&quot;get_server_description&quot;</h3>
<p>Get the server description</p>

<pre> $description = Apache2::ServerUtil::get_server_description();
</pre>
<dl> 
<dt>ret: $description ( string )</dt> 
<dd>The server description</dd> 
<dt>since: 2.0.4</dt> 

</dl> <h3>&quot;group_id&quot;</h3>
<p>Get the group id corresponding to the &quot;Group&quot; directive in <i>httpd.conf</i>:</p>

<pre>  $gid = Apache2::ServerUtil-&gt;group_id;
</pre>
<dl> 
<dt>obj: &quot;Apache2::ServerUtil&quot; (class name)</dt> 
 
<dt>ret: $gid ( integer )</dt> 
<dd>On Unix platforms returns the gid corresponding to the value used in the &quot;Group&quot; directive in <i>httpd.conf</i>. On other platforms returns 0.</dd> 
<dt>since: 2.0.03</dt> 

</dl> <h3>&quot;is_perl_option_enabled&quot;</h3>
<p>check whether a server level &quot;PerlOptions&quot; flag is enabled or not.</p>

<pre>  $result = $s-&gt;is_perl_option_enabled($flag);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $flag ( string )</dt> 
 
<dt>ret: $result ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example to check whether the &quot;ChildExit&quot; hook is enabled (which can be disabled with &quot;PerlOptions -ChildExit&quot;) and configure some handlers to run if enabled:</p>

<pre>  $s-&gt;push_handlers(ChildExit =&gt; \&amp;child_exit)
      if $s-&gt;is_perl_option_enabled('ChildExit');
</pre>
<p>See also: PerlOptions and the equivalent function for directory level PerlOptions flags.</p> <h3>&quot;method_register&quot;</h3>
<p>Register a new request method, and return the offset that will be associated with that method.</p>

<pre>  $offset = $s-&gt;method_register($methname);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $methname ( string )</dt> 
<dd>The name of the new method to register (in addition to the already supported &quot;GET&quot;, &quot;HEAD&quot;, etc.)</dd> 
<dt>ret: $offset ( integer )</dt> 
<dd>An int value representing an offset into a bitmask. You can probably ignore it.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method allows you to extend the HTTP protocol to support new methods, which fit the HTTP paradigm. Of course you will need to write a client that understands that protocol extension. For a good example, refer to the &quot;MyApache2::SendEmail&quot; example presented in &quot;the PerlHeaderParserHandler section&quot;, which demonstrates how a new method &quot;EMAIL&quot; is registered and used.</p> <h3>&quot;push_handlers&quot;</h3>
<p>Add one or more handlers to a list of handlers to be called for a given phase.</p>

<pre>  $ok = $s-&gt;push_handlers($hook_name =&gt; \&amp;handler);
  $ok = $s-&gt;push_handlers($hook_name =&gt; [\&amp;handler, \&amp;handler2]);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $hook_name ( string )</dt> 
<dd>the phase to add the handlers to</dd> 
<dt>arg2: $handlers ( CODE ref or SUB name or an ARRAY ref )</dt> 
<dd>a single handler CODE reference or just a name of the subroutine (fully qualified unless defined in the current package). <p>if more than one passed, use a reference to an array of CODE refs and/or subroutine names.</p> </dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>returns a true value on success, otherwise a false value</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$r-&gt;add_config&quot;</p>
<p>Examples:</p>
<p>A single handler:</p>

<pre>  $s-&gt;push_handlers(PerlChildExitHandler =&gt; \&amp;handler);
</pre>
<p>Multiple handlers:</p>

<pre>  $s-&gt;push_handlers(PerlChildExitHandler =&gt; ['Foo::Bar::handler', \&amp;handler2]);
</pre>
<p>Anonymous functions:</p>

<pre>  $s-&gt;push_handlers(PerlLogHandler =&gt; sub { return Apache2::Const::OK });
</pre> <h3>&quot;restart_count&quot;</h3>
<p>How many times the server was restarted.</p>

<pre>  $restart_count = Apache2::ServerUtil::restart_count();
</pre>
<dl> 
<dt>ret: &quot;restart_count&quot; ( number )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The following demonstration should make it clear what values to expect from this function. Let's add the following code to <i>startup.pl</i>, so it's run every time <i>httpd.conf</i> is parsed:</p>

<pre>  use Apache2::ServerUtil ();
  my $cnt = Apache2::ServerUtil::restart_count();
  open my $fh, &quot;&gt;&gt;/tmp/out&quot; or die &quot;$!&quot;;
  print $fh &quot;cnt: $cnt\n&quot;;
  close $fh;
</pre>
<p>Now let's run a series of server starts and restarts and look at what is logged into <i>/tmp/out</i>:</p>

<pre>  % httpd -k start
  cnt: 1
  cnt: 2
  
  % httpd -k graceful
  cnt: 1
  cnt: 3
  
  % httpd -k graceful
  cnt: 1
  cnt: 4
  
  % httpd -k stop
  cnt: 1
</pre>
<p>Remembering that Apache restarts itself immediately after starting, we can see that the &quot;restart_count&quot; goes from 1 to 2 during the server start. Moreover we can see that every operation forces the parsing of <i>httpd.conf</i> and therefore reinitialization of mod_perl (and running all the code found in <i>httpd.conf</i>). This happens even when the server is shutdown via &quot;httpd -k stop&quot;.</p>
<p>What conclusions can be drawn from this demonstration:</p>
<ul> <li>Apache2::ServerUtil::restart_count() returns 1 every time some &quot;-k&quot; command is passed to Apache (or &quot;kill -USR1&quot; or some alternative signal is received).</li> <li>At all other times the count will be 2 or higher. So for example on graceful restart the count will be 3 or higher.</li>
</ul>
<p>For example if you want to run something every time &quot;httpd -k&quot; is run you just need to check whether restart_count() returns 1:</p>

<pre>  my $cnt = Apache2::ServerUtil::restart_count();
  do_something() if $cnt == 1;
</pre>
<p>To do something only when server restarts (&quot;httpd -k start&quot; or &quot;httpd -k graceful)&quot;, check whether restart_count() is bigger than 1:</p>

<pre>  my $cnt = Apache2::ServerUtil::restart_count();
  do_something() if $cnt &gt; 1;
</pre> <h3>&quot;server&quot;</h3>
<p>Get the main server's object</p>

<pre>  $main_s = Apache2::ServerUtil-&gt;server();
</pre>
<dl> 
<dt>obj: &quot;Apache2::ServerUtil&quot; (class name)</dt> 
 
<dt>ret: $main_s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;server_root&quot;</h3>
<p>returns the value set by the top-level &quot;ServerRoot&quot; directive.</p>

<pre>  $server_root = Apache2::ServerUtil::server_root();
</pre>
<dl> 
<dt>ret: $server_root ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;server_root_relative&quot;</h3>
<p>Returns the canonical form of the filename made absolute to &quot;ServerRoot&quot;:</p>

<pre>  $path = Apache2::ServerUtil::server_root_relative($pool, $fname);
</pre>
<dl> 
<dt>arg1: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>Make sure that you read the following explanation and understand well which pool object you need to pass before using this function.</dd> 
<dt>opt arg2: $fname ( string )</dt> 
 
<dt>ret: $path ( string )</dt> 
<dd>The concatenation of &quot;ServerRoot&quot; and the $fname. <p>If $fname is not specified, the value of &quot;ServerRoot&quot; is returned with a trailing &quot;/&quot;. (it's the same as using '' as $fname's value).</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>$fname is appended to the value of &quot;ServerRoot&quot; and returned. For example:</p>

<pre>  my $dir = Apache2::ServerUtil::server_root_relative($r-&gt;pool, 'logs');
</pre>
<p>You must be extra-careful when using this function. If you aren't sure what you are doing don't use it.</p>
<p>It's much safer to build the path by yourself using use Apache2::ServerUtil::server_root(), For example:</p>

<pre>  use File::Spec::Functions qw(catfile);
  my $path = catfile Apache2::ServerUtil::server_root, qw(t logs);
</pre>
<p>In this example, no memory allocation happens on the Apache-side and you aren't risking to get a memory leak.</p>
<p>The problem with &quot;server_root_relative&quot; is that Apache allocates memory to concatenate the path string. The memory is allocated from the pool object. If you call this method on the server pool object it'll allocate the memory from it. If you do that at the server startup, it's perfectly right, since you will do that only once. However if you do that from within a request or a connection handler, you create a memory leak every time it is called -- as the memory gets allocated from the server pool, it will be freed only when the server is shutdown. Therefore if you need to build a relative to the root server path for the duration of the request, use the request pool:</p>

<pre>  use Apache2::RequestRec ();
  Apache2::ServerUtil::server_root_relative($r-&gt;pool, $fname);
</pre>
<p>If you need to have the path for the duration of a connection (e.g. inside a protocol handler), you should use:</p>

<pre>  use Apache2::Connection ();
  Apache2::ServerUtil::server_root_relative($c-&gt;pool, $fname);
</pre>
<p>And if you want it for the scope of the server file:</p>

<pre>  use Apache2::Process ();
  use Apache2::ServerUtil ();
  Apache2::ServerUtil::server_root_relative($s-&gt;process-&gt;pool, $fname);
</pre>
<p>Moreover, you could have encountered the opposite problem, where you have used a short-lived pool object to construct the path, but tried to use the resulting path variable, when that pool has been destructed already. In order to avoid mysterious segmentation faults, mod_perl does a wasteful copy of the path string when returning it to you -- another reason to avoid using this function.</p> <h3>&quot;server_shutdown_cleanup_register&quot;</h3>
<p>Register server shutdown cleanup callback:</p>

<pre>  Apache2::ServerUtil::server_shutdown_cleanup_register($sub);
</pre>
<dl> 
<dt>arg1: $sub ( CODE ref or SUB name )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This function can be used to register a callback to be run once at the server shutdown (compared to &quot;PerlChildExitHandler&quot; which will execute the callback for each exiting child process).</p>
<p>For example in order to arrange the function do_my_cleanups() to be run every time the server shuts down (or restarts), run the following code at the server startup:</p>

<pre>  Apache2::ServerUtil::server_shutdown_cleanup_register(\&amp;do_my_cleanups);
</pre>
<p>It's necessary to run this code at the server startup (normally <i>startup.pl</i>). The function will croak if run after the &quot;PerlPostConfigHandler&quot; phase.</p>
<p>Values returned from cleanup functions are ignored. If a cleanup dies the exception is stringified and passed to warn(). Usually, this results in printing it to the <i>error_log</i>.</p> <h3>&quot;set_handlers&quot;</h3>
<p>Set a list of handlers to be called for a given phase. Any previously set handlers are forgotten.</p>

<pre>  $ok = $s-&gt;set_handlers($hook_name =&gt; \&amp;handler);
  $ok = $s-&gt;set_handlers($hook_name =&gt; [\&amp;handler, \&amp;handler2]);
  $ok = $s-&gt;set_handlers($hook_name =&gt; []);
  $ok = $s-&gt;set_handlers($hook_name =&gt; undef);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $hook_name ( string )</dt> 
<dd>the phase to set the handlers in</dd> 
<dt>arg2: $handlers ( CODE ref or SUB name or an ARRAY ref )</dt> 
<dd>a reference to a single handler CODE reference or just a name of the subroutine (fully qualified unless defined in the current package). <p>if more than one passed, use a reference to an array of CODE refs and/or subroutine names.</p> <p>if the argument is &quot;undef&quot; or &quot;[]&quot; the list of handlers is reset to zero.</p> </dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>returns a true value on success, otherwise a false value</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$r-&gt;add_config&quot;</p>
<p>Examples:</p>
<p>A single handler:</p>

<pre>  $r-&gt;set_handlers(PerlChildExitHandler =&gt; \&amp;handler);
</pre>
<p>Multiple handlers:</p>

<pre>  $r-&gt;set_handlers(PerlFixupHandler =&gt; ['Foo::Bar::handler', \&amp;handler2]);
</pre>
<p>Anonymous functions:</p>

<pre>  $r-&gt;set_handlers(PerlLogHandler =&gt; sub { return Apache2::Const::OK });
</pre>
<p>Reset any previously set handlers:</p>

<pre>  $r-&gt;set_handlers(PerlCleanupHandler =&gt; []);
</pre>
<p>or</p>

<pre>  $r-&gt;set_handlers(PerlCleanupHandler =&gt; undef);
</pre> <h3>&quot;user_id&quot;</h3>
<p>Get the user id corresponding to the &quot;User&quot; directive in <i>httpd.conf</i>:</p>

<pre>  $uid = Apache2::ServerUtil-&gt;user_id;
</pre>
<dl> 
<dt>obj: &quot;Apache2::ServerUtil&quot; (class name)</dt> 
 
<dt>ret: $uid ( integer )</dt> 
<dd>On Unix platforms returns the uid corresponding to the value used in the &quot;User&quot; directive in <i>httpd.conf</i>. On other platforms returns 0.</dd> 
<dt>since: 2.0.03</dt> 

</dl> <h2>Unsupported API</h2>
<p>&quot;Apache2::ServerUtil&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;error_log2stderr&quot;</h3>
<p>Start sending STDERR to the error_log file</p>

<pre>  $s-&gt;error_log2stderr();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
<dd>The current server</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method may prove useful if you want to start redirecting STDERR to the error_log file before Apache does that on the startup.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
