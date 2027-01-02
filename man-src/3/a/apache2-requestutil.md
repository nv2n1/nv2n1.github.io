---
title: "Apache2::RequestUtil(3)"
name: "apache2-requestutil"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-requestutil/"
description: "Apache2::RequestUtil – Perl API for Apache request record utils"
---

<p>Apache2::RequestUtil – Perl API for Apache request record utils</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::RequestUtil ();
  
  # add httpd config dynamically
  $r-&gt;add_config(['require valid-user']);
  
  # dump the request object as a string
  print $r-&gt;as_string();
  
  # default content_type
  $content_type = $r-&gt;default_type();
  
  # get PerlSetVar/PerlAddVar values
  @values = $r-&gt;dir_config-&gt;get($key);
  
  # get server docroot
  $docroot = $r-&gt;document_root();
  
  # set server docroot
  $r-&gt;document_root($new_root);
  
  # what are the registered perl handlers for a given phase
  my @handlers = @{ $r-&gt;get_handlers('PerlResponseHandler') || [] };
  
  # push a new handler for a given phase
  $r-&gt;push_handlers(PerlCleanupHandler =&gt; \&amp;handler);
  
  # set handlers for a given phase (resetting previous values)
  $r-&gt;set_handlers(PerlCleanupHandler =&gt; []);
  
  # what's the request body limit
  $limit = $r-&gt;get_limit_req_body();
  
  # server and port names
  $server = $r-&gt;get_server_name();
  $port   = $r-&gt;get_server_port();
  
  # what string Apache is going to send for a given status code
  $status_line = Apache2::RequestUtil::get_status_line(404);
  
  # are we in the main request?
  $is_initial = $r-&gt;is_initial_req();
  
  # directory level PerlOptions flags lookup
  $r-&gt;subprocess_env unless $r-&gt;is_perl_option_enabled('SetupEnv');
  
  # current &lt;Location&gt; value
  $location = $r-&gt;location();
  
  # merge a &lt;Location&gt; container in a request object
  $r-&gt;location_merge($location);
  
  # create a new Apache2::RequestRec object
  $r = Apache2::RequestRec-&gt;new($c);
  
  # tell the client not to cache the response
  $r-&gt;no_cache($boolean);
  
  # share perl objects by reference like $r-&gt;notes
  $r-&gt;pnotes($key =&gt; [$obj1, $obj2]);
  
  # get HTML signature
  $sig = $r-&gt;psignature($prefix);
  
  # get the global request object (requires PerlOptions +GlobalRequest)
  $r = Apache2::RequestUtil-&gt;request;
  
  # insert auth credentials into the request as if the client did that
  $r-&gt;set_basic_credentials($username, $password);
  
  # slurp the contents of $r-&gt;filename
  my $content = ${ $r-&gt;slurp_filename() };
  
  # terminate the current child after this request
  $r-&gt;child_terminate();</code></pre><h2>Description</h2>
<p>&quot;Apache2::RequestUtil&quot; provides the Apache request object utilities API.</p> <h2>API</h2> <h3>&quot;add_config&quot;</h3>
<p>Dynamically add Apache configuration at request processing runtime:</p>

<pre>  $r-&gt;add_config($lines);
  $r-&gt;add_config($lines, $override);
  $r-&gt;add_config($lines, $override, $path);
  $r-&gt;add_config($lines, $override, $path, $override_opts);
</pre>
<p>Configuration directives are processed as if given in a &quot;&lt;Location&gt;&quot; block.</p>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $lines (ARRAY ref)</dt> 
<dd>An ARRAY reference containing configuration lines per element, without the new line terminators.</dd> 
<dt>opt arg2: $override ( &quot;Apache2::Const override constant&quot; )</dt> 
<dd>Which allow-override bits are set <p>Default value is: &quot;Apache2::Const::OR_AUTHCFG&quot;</p> </dd> 
<dt>opt arg3: $path ( string )</dt> 
<dd>Set the &quot;Apache2::CmdParms object&quot; &quot;path&quot; component. This is the path of the &quot;&lt;Location&gt;&quot; block. Some directives need this, for example &quot;ProxyPassReverse&quot;. <p>If an empty string is passed a &quot;NULL&quot; pointer is passed further at C-level. This is necessary to make something like this work:</p>  <pre>  $r-&gt;add_config( [
                   '&lt;Directory /&gt;',
                   'AllowOverride Options AuthConfig',
                   '&lt;/Directory&gt;',
                  ], ~0, '' );
    </pre> <p>Note: &quot;AllowOverride&quot; is valid only in directory context.</p> <p><b>Caution:</b> Some directives need a non-empty path otherwise they cause segfaults. Thus, use the empty path with caution.</p> <p>Default value is: &quot;/&quot;</p> </dd> 
<dt>opt arg4: $override_opts ( &quot;Apache2::Const options constant&quot; )</dt> 
<dd>Apache limits the applicable directives in certain situations with &quot;AllowOverride&quot;. With Apache 2.2 comes the possibility to enable or disable single options, for example  <pre>  AllowOverride AuthConfig Options=ExecCGI,Indexes
    </pre> <p>Internally, this directive is parsed into 2 bit fields that are represented by the $override and $override_opts parameters to &quot;add_config&quot;. The above example is parsed into an $override with 2 bits set, one for &quot;AuthConfig&quot; the other for &quot;Options&quot; and an $override_opts with 2 bits set for ExecCGI and Indexes.</p> <p>When applying other directives, for example &quot;AuthType&quot; or &quot;Options&quot; the appropriate bits in $override must be set. For the &quot;Options&quot; directive additionally $override_opts bits must be set.</p> <p>The $override and $override_opts parameters to &quot;add_config&quot; are valid while applying $lines.</p> <p>$override_opts is new in Apache 2.2. The mod_perl implementation for Apache 2.0 lets you pass the parameter but ignores it.</p> <p>Default for $override_opts is: &quot;Apache2::Const::OPT_UNSET&quot; | &quot;Apache2::Const::OPT_ALL&quot; | &quot;Apache2::Const::OPT_INCNOEXEC&quot; | &quot;Apache2::Const::OPT_SYM_OWNER&quot; | &quot;Apache2::Const::OPT_MULTI&quot;</p> <p>That means, all options are allowed.</p> </dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00, $path and $override_opts since 2.0.3</dt> 

</dl>
<p>See also: &quot;$s-&gt;add_config&quot;</p>
<p>For example:</p>

<pre>  use Apache2::RequestUtil ();
  use Apache2::Access ();
  $r-&gt;add_config(['require valid-user']);
  # this regards the current AllowOverride setting
  $r-&gt;add_config(['AuthName secret',
                  'AuthType Basic',
                  'Options ExecCGI'],
                 $r-&gt;allow_override, $path, $r-&gt;allow_override_opts);
</pre> <h3>&quot;as_string&quot;</h3>
<p>Dump the request object as a string</p>

<pre>  $dump = $r-&gt;as_string();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $dump ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Dumps various request and response headers (mainly useful for debugging)</p> <h3>&quot;child_terminate&quot;</h3>
<p>Terminate the current worker process as soon as the current request is over</p>

<pre>  $r-&gt;child_terminate();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method is not supported in threaded MPMs</p> <h3>&quot;default_type&quot;</h3>
<p>Retrieve the value of the DefaultType directive for the current request. If not set &quot;text/plain&quot; is returned.</p>

<pre>  $content_type = $r-&gt;default_type();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $content_type ( string )</dt> 
<dd>The default type</dd> 
<dt>since: 2.0.00</dt> 
 
<dt>removed from the &quot;httpd&quot; API in version 2.3.2</dt> 

</dl> <h3>&quot;dir_config&quot;</h3>
<p>&quot;$r-&gt;dir_config()&quot; provides an interface for the per-directory variable specified by the &quot;PerlSetVar&quot; and &quot;PerlAddVar&quot; directives, and also can be manipulated via the &quot;APR::Table&quot; methods.</p>

<pre>  $table  = $r-&gt;dir_config();
  $value  = $r-&gt;dir_config($key);
  @values = $r-&gt;dir_config-&gt;get($key);
  $r-&gt;dir_config($key, $val);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg2: $key ( string )</dt> 
<dd>Key string</dd> 
<dt>opt arg3: $val ( string )</dt> 
<dd>Value string</dd> 
<dt>ret: ...</dt> 
<dd>Depends on the passed arguments, see further discussion</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>The keys are case-insensitive.</p>

<pre>  $apr_table = $r-&gt;dir_config();
</pre>
<p><b>dir_config()</b> called in a scalar context without the $key argument returns a <i>HASH</i> reference blessed into the &quot;APR::Table&quot; class. This object can be manipulated via the &quot;APR::Table&quot; methods. For available methods see the &quot;APR::Table&quot; manpage.</p>

<pre>  $value = $r-&gt;dir_config($key);
</pre>
<p>If the $key argument is passed in the scalar context only a single value will be returned. Since the table preserves the insertion order, if there is more than one value for the same key, the oldest value associated with the desired key is returned. Calling in the scalar context is also much faster, as it'll stop searching the table as soon as the first match happens.</p>

<pre>  @values = $r-&gt;dir_config-&gt;get($key);
</pre>
<p>To receive a list of values you must use get() method from the &quot;APR::Table&quot; class.</p>

<pre>  $r-&gt;dir_config($key =&gt; $val);
</pre>
<p>If the $key and the $val arguments are used, the <b>set()</b> operation will happen: all existing values associated with the key $key (and the key itself) will be deleted and $value will be placed instead.</p>

<pre>  $r-&gt;dir_config($key =&gt; undef);
</pre>
<p>If $val is <i>undef</i> the <b>unset()</b> operation will happen: all existing values associated with the key $key (and the key itself) will be deleted.</p> <h3>&quot;document_root&quot;</h3>
<p>Retrieve the document root for this server</p>

<pre>  $docroot = $r-&gt;document_root();
  $docroot = $r-&gt;document_root($new_root);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>opt arg1: $new_root</dt> 
<dd>Sets the document root to a new value <b>only for the duration of the</b> <b>current request</b>. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $docroot ( string )</dt> 
<dd>The document root</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;get_handlers&quot;</h3>
<p>Returns a reference to a list of handlers enabled for a given phase.</p>

<pre>  $handlers_list = $r-&gt;get_handlers($hook_name);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $hook_name ( string )</dt> 
<dd>a string representing the phase to handle (e.g. &quot;PerlLogHandler&quot;)</dd> 
<dt>ret: $handlers_list (ref to an ARRAY of CODE refs)</dt> 
<dd>a list of handler subroutines CODE references</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$s-&gt;add_config&quot;</p>
<p>For example:</p>
<p>A list of handlers configured to run at the response phase:</p>

<pre>  my @handlers = @{ $r-&gt;get_handlers('PerlResponseHandler') || [] };
</pre> <h3>&quot;get_limit_req_body&quot;</h3>
<p>Return the limit on bytes in request msg body</p>

<pre>  $limit = $r-&gt;get_limit_req_body();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $limit (integer)</dt> 
<dd>the maximum number of bytes in the request msg body</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;get_server_name&quot;</h3>
<p>Get the current request's server name</p>

<pre>  $server = $r-&gt;get_server_name();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $server ( string )</dt> 
<dd>the server name</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, consruct a hostport string:</p>

<pre>  use Apache2::RequestUtil ();
  my $hostport = join ':', $r-&gt;get_server_name, $r-&gt;get_server_port;
</pre> <h3>&quot;get_server_port&quot;</h3>
<p>Get the current server port</p>

<pre>  $port = $r-&gt;get_server_port();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $port ( integer )</dt> 
<dd>The server's port number</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, consruct a hostport string:</p>

<pre>  use Apache2::RequestUtil ();
  my $hostport = join ':', $r-&gt;get_server_name, $r-&gt;get_server_port;
</pre> <h3>&quot;get_status_line&quot;</h3>
<p>Return the &quot;Status-Line&quot; for a given status code (excluding the HTTP-Version field).</p>

<pre>  $status_line = Apache2::RequestUtil::get_status_line($status);
</pre>
<dl> 
<dt>arg1: $status (integer)</dt> 
<dd>The HTTP status code</dd> 
<dt>ret: $status_line ( string )</dt> 
<dd>The Status-Line <p>If an invalid or unknown status code is passed, &quot;500 Internal Server Error&quot; will be returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  use Apache2::RequestUtil ();
  print Apache2::RequestUtil::get_status_line(400);
</pre>
<p>will print:</p>

<pre>  400 Bad Request
</pre> <h3>&quot;is_initial_req&quot;</h3>
<p>Determine whether the current request is the main request or a sub-request</p>

<pre>  $is_initial = $r-&gt;is_initial_req();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>A request or a sub-request object</dd> 
<dt>ret: $is_initial ( boolean )</dt> 
<dd>If true -- it's the main request, otherwise it's a sub-request</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;is_perl_option_enabled&quot;</h3>
<p>check whether a directory level &quot;PerlOptions&quot; flag is enabled or not.</p>

<pre>  $result = $r-&gt;is_perl_option_enabled($flag);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $flag ( string )</dt> 
 
<dt>ret: $result ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example to check whether the &quot;SetupEnv&quot; option is enabled for the current request (which can be disabled with &quot;PerlOptions -SetupEnv&quot;) and populate the environment variables table if disabled:</p>

<pre>  $r-&gt;subprocess_env unless $r-&gt;is_perl_option_enabled('SetupEnv');
</pre>
<p>See also: PerlOptions and the equivalent function for server level PerlOptions flags.</p> <h3>&quot;location&quot;</h3>
<p>Get the path of the &lt;Location&gt; section from which the current &quot;Perl*Handler&quot; is being called.</p>

<pre>  $location = $r-&gt;location();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $location ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;location_merge&quot;</h3>
<p>Merge a given &quot;&lt;Location&gt;&quot; container into the current request object:</p>

<pre>  $ret = $r-&gt;location_merge($location);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $location ( string )</dt> 
<dd>The argument in a &quot;&lt;Location&gt;&quot; section. For example to merge a container:  <pre>  &lt;Location /foo&gt;
      ...
  &lt;/Location&gt;
    </pre> <p>that argument will be <i>/foo</i></p> </dd> 
<dt>ret: $ret ( boolean )</dt> 
<dd>a true value if the merge was successful (i.e. the request $location match was found), otherwise false.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Useful for insertion of a configuration section into a custom &quot;Apache2::RequestRec&quot; object, created via the &quot;Apache2::RequestRec-&gt;new()&quot; method. See for example the Command Server protocol example.</p> <h3>&quot;new&quot;</h3>
<p>Create a new &quot;Apache2::RequestRec&quot; object.</p>

<pre>  $r = Apache2::RequestRec-&gt;new($c);
  $r = Apache2::RequestRec-&gt;new($c, $pool);
</pre>
<dl> 
<dt>obj: &quot;Apache2::RequestRec&quot; ( &quot;Apache2::RequestRec class name&quot; )</dt> 
 
<dt>arg1: $c (&quot;Apache2::Connection object&quot;)</dt> 
 
<dt>opt arg2: $pool</dt> 
<dd>If no $pool argument is passed, &quot;$c-&gt;pool&quot; is used. That means that the created &quot;Apache2::RequestRec&quot; object will be valid as long as the connection object is valid.</dd> 
<dt>ret: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>It's possible to reuse the HTTP framework features outside the familiar HTTP request cycle. It's possible to write your own full or partial HTTP implementation without needing a running Apache server. You will need the &quot;Apache2::RequestRec&quot; object in order to be able to reuse the rich functionality supplied via this object.</p>
<p>See for example the Command Server protocol example which reuses HTTP AAA model under non-HTTP protocol.</p> <h3>&quot;no_cache&quot;</h3>
<p>Add/remove cache control headers:</p>

<pre>  $prev_no_cache = $r-&gt;no_cache($boolean);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $boolean ( boolean )</dt> 
<dd>A true value sets the &quot;no_cache&quot; request record member to a true value and inserts:  <pre>  Pragma: no-cache
  Cache-control: no-cache
    </pre> <p>into the response headers, indicating that the data being returned is volatile and the client should not cache it.</p> <p>A false value unsets the &quot;no_cache&quot; request record member and the mentioned headers if they were previously set.</p> </dd> 
<dt>ret: $prev_no_cache ( boolean )</dt> 
<dd>Should you care, the &quot;no_cache&quot; request record member value prior to the change is returned.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method should be invoked before any response data has been sent out.</p> <h3>&quot;pnotes&quot;</h3>
<p>Share Perl variables between Perl HTTP handlers</p>

<pre>  # to share variables by value and not reference, $val should be a lexical.
  $old_val  = $r-&gt;pnotes($key =&gt; $val);
  $val      = $r-&gt;pnotes($key);
  $hash_ref = $r-&gt;pnotes();
</pre>
<p><b>Note:</b> sharing variables really means it. The variable is not copied. Only its reference count is incremented. If it is changed after being put in pnotes that change also affects the stored value. The following example illustrates the effect:</p>

<pre>  my $v=1;                     my $v=1;
  $r-&gt;pnotes( 'v'=&gt;$v );       $r-&gt;pnotes-&gt;{v}=$v;
  $v++;                        $v++;
  my $x=$r-&gt;pnotes('v');       my $x=$r-&gt;pnotes-&gt;{v};
</pre>
<p>In both cases $x is 2 not 1. See also &quot;Apache2::SafePnotes&quot; on CPAN.</p>
<p>There has been a lot of discussion advocating for pnotes sharing variables by value and not reference. Sharing by reference can create 'spooky action at a distance' effects when the sharing is assumed to share a copy of the value. Tim Bunce offers the following summary and suggestion for sharing by value.</p>
<p>What's wrong with this code:</p>

<pre>  sub foo {
      my ($r, $status, $why) = @_;
      $r-&gt;pnotes('foo', ($why) ? &quot;$status:$why&quot; : $status);
      return;
  }
</pre>
<p>Nothing, except it doesn't work as expected due to this pnotes bug: If the same code is called in a sub-request then the pnote of $r-&gt;prev is magically updated at a distance to the same value!</p>
<p>Try to explain why that is to anyone not deeply familiar with perl internals!</p>
<p>The fix is to avoid pnotes taking a ref to the invisible op_targ embededed in the code by passing a simple lexical variable as the actual argument. That can be done in-line like this:</p>

<pre>  sub mark_as_internally_redirected {
      my ($r, $status, $why) = @_;
      $r-&gt;pnotes('foo', my $tmp = (($why) ? &quot;$status:$why&quot; : $status));
      return;
  }
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $key ( string )</dt> 
<dd>A key value</dd> 
<dt>opt arg2: $val ( SCALAR )</dt> 
<dd>Any scalar value (e.g. a reference to an array)</dd> 
<dt>ret: (3 different possible values)</dt> 
<dd>if both, $key and $val are passed the previous value for $key is returned if such existed, otherwise &quot;undef&quot; is returned. <p>if only $key is passed, the current value for the given key is returned.</p> <p>if no arguments are passed, a hash reference is returned, which can then be directly accessed without going through the pnotes() interface.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method provides functionality similar to (&quot;Apache2::RequestRec::notes&quot;), but values can be any Perl variables. That also means that it can be used only between Perl modules.</p>
<p>The values get reset automatically at the end of each HTTP request.</p>
<p>Examples:</p>
<p>Set a key/value pair:</p>

<pre>  $r-&gt;pnotes(foo =&gt; [1..5]);
</pre>
<p>Get the value:</p>

<pre>  $val = $r-&gt;pnotes(&quot;foo&quot;);
</pre>
<p>$val now contains an array ref containing 5 elements (1..5).</p>
<p>Now change the existing value:</p>

<pre>  $old_val = $r-&gt;pnotes(foo =&gt; ['a'..'c']);
  $val = $r-&gt;pnotes(&quot;foo&quot;);
</pre>
<p>$old_val now contains an array ref with 5 elements (1..5) and $val contains an array ref with 3 elements 'a', 'b', 'c'.</p>
<p>Alternatively you can access the hash reference with all pnotes values:</p>

<pre>  $pnotes = $r-&gt;pnotes;
</pre>
<p>Now we can read what's in there for the key <i>foo</i>:</p>

<pre>  $val = $pnotes-&gt;{foo};
</pre>
<p>and as before $val still gives us an array ref with 3 elements 'a', 'b', 'c'.</p>
<p>Now we can add elements to it:</p>

<pre>  push @{ $pnotes{foo} }, 'd'..'f';
</pre>
<p>and we can try to retrieve them using the hash and non-hash API:</p>

<pre>  $val1 = $pnotes{foo};
  $val2 = $r-&gt;pnotes(&quot;foo&quot;);
</pre>
<p>Both $val1 and $val2 contain an array ref with 6 elements (letters 'a' to 'f').</p>
<p>Finally to reset an entry you could just assign &quot;undef&quot; as a value:</p>

<pre>  $r-&gt;pnotes(foo =&gt; undef);
</pre>
<p>but the entry for the key <i>foo</i> still remains with the value &quot;undef&quot;. If you really want to completely remove it, use the hash interface:</p>

<pre>  delete $r-&gt;pnotes-&gt;{foo};
</pre> <h3>&quot;psignature&quot;</h3>
<p>Get HTML describing the address and (optionally) admin of the server.</p>

<pre>  $sig = $r-&gt;psignature($prefix);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec&quot; )</dt> 
 
<dt>arg1: $prefix ( string )</dt> 
<dd>Text which is prepended to the return value</dd> 
<dt>ret: $sig ( string )</dt> 
<dd>HTML text describing the server. Note that depending on the value of the &quot;ServerSignature&quot; directive, the function may return the address, including the admin information or nothing at all.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;request&quot;</h3>
<p>Get/set the ( &quot;Apache2::RequestRec object&quot; ) object for the current request.</p>

<pre>  $r = Apache2::RequestUtil-&gt;request;
       Apache2::RequestUtil-&gt;request($new_r);
</pre>
<dl> 
<dt>obj: &quot;Apache2&quot; (class name)</dt> 
<dd>The Apache class name</dd> 
<dt>opt arg1: $new_r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The get-able part of this method is only available if &quot;PerlOptions +GlobalRequest&quot; is in effect or if &quot;Apache2-&gt;request($new_r)&quot; was called earlier. So instead of setting &quot;PerlOptions +GlobalRequest&quot;, one can set the global request from within the handler.</p> <h3>&quot;push_handlers&quot;</h3>
<p>Add one or more handlers to a list of handlers to be called for a given phase.</p>

<pre>  $ok = $r-&gt;push_handlers($hook_name =&gt; \&amp;handler);
  $ok = $r-&gt;push_handlers($hook_name =&gt; ['Foo::Bar::handler', \&amp;handler2]);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $hook_name ( string )</dt> 
<dd>the phase to add the handlers to</dd> 
<dt>arg2: $handlers ( CODE ref or SUB name or an ARRAY ref )</dt> 
<dd>a single handler CODE reference or just a name of the subroutine (fully qualified unless defined in the current package). <p>if more than one passed, use a reference to an array of CODE refs and/or subroutine names.</p> </dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>returns a true value on success, otherwise a false value</dd> 
<dt>since: 2.0.00</dt> 
<dd>See also: &quot;$s-&gt;add_config&quot; <p>Note that to push input/output filters you have to use &quot;Apache2::Filter&quot; methods: &quot;add_input_filter&quot; and &quot;add_output_filter&quot;.</p> </dd>
</dl>
<p>Examples:</p>
<p>A single handler:</p>

<pre>  $r-&gt;push_handlers(PerlResponseHandler =&gt; \&amp;handler);
</pre>
<p>Multiple handlers:</p>

<pre>  $r-&gt;push_handlers(PerlFixupHandler =&gt; ['Foo::Bar::handler', \&amp;handler2]);
</pre>
<p>Anonymous functions:</p>

<pre>  $r-&gt;push_handlers(PerlLogHandler =&gt; sub { return Apache2::Const::OK });
</pre> <h3>&quot;set_basic_credentials&quot;</h3>
<p>Populate the incoming request headers table (&quot;headers_in&quot;) with authentication headers for Basic Authorization as if the client has submitted those in first place:</p>

<pre>  $r-&gt;set_basic_credentials($username, $password);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $username ( string )</dt> 
 
<dt>arg2: $password ( string )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See for example the Command Server protocol example which reuses HTTP AAA model under non-HTTP protocol.</p> <h3>&quot;set_handlers&quot;</h3>
<p>Set a list of handlers to be called for a given phase. Any previously set handlers are forgotten.</p>

<pre>  $ok = $r-&gt;set_handlers($hook_name =&gt; \&amp;handler);
  $ok = $r-&gt;set_handlers($hook_name =&gt; ['Foo::Bar::handler', \&amp;handler2]);
  $ok = $r-&gt;set_handlers($hook_name =&gt; []);
  $ok = $r-&gt;set_handlers($hook_name =&gt; undef);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $hook_name ( string )</dt> 
<dd>the phase to set the handlers in</dd> 
<dt>arg2: $handlers (CODE ref or SUB name or an ARRAY ref)</dt> 
<dd>a reference to a single handler CODE reference or just a name of the subroutine (fully qualified unless defined in the current package). <p>if more than one passed, use a reference to an array of CODE refs and/or subroutine names.</p> <p>if the argument is &quot;undef&quot; or &quot;[]&quot; the list of handlers is reset to zero.</p> </dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>returns a true value on success, otherwise a false value</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$s-&gt;add_config&quot;</p>
<p>Examples:</p>
<p>A single handler:</p>

<pre>  $r-&gt;set_handlers(PerlResponseHandler =&gt; \&amp;handler);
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
</pre> <h3>&quot;slurp_filename&quot;</h3>
<p>Slurp the contents of &quot;$r-&gt;filename&quot;:</p>

<pre>  $content_ref = $r-&gt;slurp_filename($tainted);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $tainted (number)</dt> 
<dd>If the server is run under the tainting mode (&quot;-T&quot;) which we hope you do, by default the returned data is tainted. If an optional $tainted flag is set to zero, the data will be marked as non-tainted. <p>Do <b>not</b> set this flag to zero unless you know what you are doing, you may create a security hole in your program if you do. For more information see the <i>perlsec</i> manpage.</p> <p>If you wonder why this option is available, it is used internally by the &quot;ModPerl::Registry&quot; handler and friends, because the CGI scripts that it reads are considered safe (you could just as well require() them).</p> </dd> 
<dt>ret: $content_ref ( SCALAR ref )</dt> 
<dd>A reference to a string with the contents</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>Possible error codes could be: &quot;APR::Const::EACCES&quot; (permission problems), &quot;APR::Const::ENOENT&quot; (file not found), and others. For checking such error codes, see the documentation for, for example, &quot;APR::Status::is_EACCES&quot; and &quot;APR::Status::is_ENOENT&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Note that if you assign to &quot;$r-&gt;filename&quot; you need to update its stat record.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
