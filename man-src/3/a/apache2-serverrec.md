---
title: "Apache2::ServerRec(3)"
name: "apache2-serverrec"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-serverrec/"
description: "Apache2::ServerRec – Perl API for Apache server record accessors"
---

<p>Apache2::ServerRec – Perl API for Apache server record accessors</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::ServerRec ();
  
  $error_fname = $s-&gt;error_fname();
  
  $is_virtual = $s-&gt;is_virtual();
  
  $keep_alive         = $s-&gt;keep_alive();
  $keep_alive_max     = $s-&gt;keep_alive_max();
  $keep_alive_timeout = $s-&gt;keep_alive_timeout();
  
  $limit_req_fields    = $s-&gt;limit_req_fields();
  $limit_req_fieldsize = $s-&gt;limit_req_fieldsize();
  $limit_req_line      = $s-&gt;limit_req_line();
  
  $path = $s-&gt;path();
  
  $hostname = $s-&gt;server_hostname();
  $port     = $s-&gt;port();
  
  $server_admin = $s-&gt;server_admin();
  
  $proc = $s-&gt;process();
  
  $timeout  = $s-&gt;timeout();
  $loglevel = $s-&gt;loglevel();
  
  my $server = Apache2::ServerUtil-&gt;server;
  my $vhosts = 0;
  for (my $s = $server-&gt;next; $s; $s = $s-&gt;next) {
      $vhosts++;
  }
  print "There are $vhosts virtual hosts";</code></pre><h2>Description</h2>
<p>&quot;Apache2::ServerRec&quot; provides the Perl API for Apache server_rec object.</p>
<p>&quot;Apache2::ServerUtil&quot; provides an extra functionality.</p> <h2>API</h2>
<p>&quot;Apache2::ServerRec&quot; provides the following functions and/or methods:</p> <h3>&quot;error_fname&quot;</h3>
<p>Get/set the &quot;ErrorLog&quot; file value (e.g. <i>logs/error_log</i>)</p>

<pre>  $error_fname      = $s-&gt;error_fname();
  $prev_error_fname = $s-&gt;error_fname($new_error_fname);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_error_fname ( string )</dt> 
<dd>If passed, sets the new value for &quot;ErrorLog&quot; <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $error_fname ( string )</dt> 
<dd>Returns the &quot;ErrorLog&quot; value setting. <p>If $new_error_fname is passed returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;is_virtual&quot;</h3>
<p>Test whether $s is a virtual host object</p>

<pre>  $is_virtual = $s-&gt;is_virtual();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $is_virtual ( boolean )</dt> 
<dd>Returns the is_virtual setting. <p>If $new_is_virtual is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>

<pre>  print &quot;This is a virtual host&quot; if $s-&gt;is_virtual();
</pre> <h3>&quot;keep_alive&quot;</h3>
<p>Get/set the &quot;KeepAlive&quot; setting, which specifies whether Apache should accept more than one request over the same connection from the same client.</p>

<pre>  $keep_alive      = $s-&gt;keep_alive();
  $prev_keep_alive = $s-&gt;keep_alive($new_keep_alive);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_keep_alive ( boolean )</dt> 
<dd>If passed, sets the new keep_alive. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $keep_alive ( boolean )</dt> 
<dd>Returns the &quot;KeepAlive&quot; setting. <p>If $new_keep_alive is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;keep_alive_max&quot;</h3>
<p>Get/set the &quot;MaxKeepAliveRequest&quot; setting, which specifies the maximum number of requests Apache will serve over a &quot;KeepAlive&quot; connection.</p>

<pre>  $keep_alive_max      = $s-&gt;keep_alive_max();
  $prev_keep_alive_max = $s-&gt;keep_alive_max($new_keep_alive_max);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_keep_alive_max ( integer )</dt> 
<dd>If passed, sets the new keep_alive_max. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $keep_alive_max ( integer )</dt> 
<dd>Returns the keep_alive_max setting. <p>If $new_keep_alive_max is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;keep_alive_timeout&quot;</h3>
<p>Get/set the &quot;KeepAliveTimeout&quot; setting (in microsecs), which specifies how long Apache will wait for another request before breaking a &quot;KeepAlive&quot; connection.</p>

<pre>  $keep_alive_timeout      = $s-&gt;keep_alive_timeout();
  $prev_keep_alive_timeout = $s-&gt;keep_alive_timeout($new_timeout);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_keep_alive_timeout ( integer )</dt> 
<dd>The expected value is in microsecs. <p>If passed, sets the new &quot;KeepAlive&quot; timeout.</p> <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $keep_alive_timeout ( integer )</dt> 
<dd>Returns the &quot;KeepAlive&quot; timeout value (in microsecs). <p>If $new_timeout is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;limit_req_fields&quot;</h3>
<p>Get/set limit on number of request header fields</p>

<pre>  $limit_req_fields      = $s-&gt;limit_req_fields();
  $prev_limit_req_fields = $s-&gt;limit_req_fields($new_limit_req_fields);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_limit_req_fields ( integer )</dt> 
<dd>If passed, sets the new request headers number limit. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $limit_req_fields ( integer )</dt> 
<dd>Returns the request headers number limit. <p>If $new_limit_req_fields is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;limit_req_fieldsize&quot;</h3>
<p>Get/set limit on size of any request header field</p>

<pre>  $limit_req_fieldsize = $s-&gt;limit_req_fieldsize();
  $prev_limit          = $s-&gt;limit_req_fieldsize($new_limit);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_limit_req_fieldsize ( integer )</dt> 
<dd>If passed, sets the new request header size limit. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $limit_req_fieldsize ( integer )</dt> 
<dd>Returns the request header size limit. <p>If $new_limit is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;limit_req_line&quot;</h3>
<p>Get/set limit on size of the HTTP request line</p>

<pre>  $limit_req_line      = $s-&gt;limit_req_line();
  $prev_limit_req_line = $s-&gt;limit_req_line($new_limit_req_line);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_limit_req_line ( integer )</dt> 
<dd>If passed, sets the new request line limit value. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $limit_req_line ( integer )</dt> 
<dd>Returns the request line limit value <p>If $new_limit_req_line is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;loglevel&quot;</h3>
<p>Get/set the &quot;LogLevel&quot; directive value</p>

<pre>  $loglevel      = $s-&gt;loglevel();
  $prev_loglevel = $s-&gt;loglevel($new_loglevel);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_loglevel ( &quot;Apache2::Const :log constant&quot; )</dt> 
<dd>If passed, sets a new &quot;LogLevel&quot; value <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $loglevel ( &quot;Apache2::Const :log constant&quot; )</dt> 
<dd>Returns the &quot;LogLevel&quot; value as a constant. <p>If $new_loglevel is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, to set the &quot;LogLevel&quot; value to &quot;info&quot;:</p>

<pre>  use Apache2::Const -compile =&gt; qw(LOG_INFO);
  $s-&gt;loglevel(Apache2::Const::LOG_INFO);
</pre> <h3>&quot;next&quot;</h3>
<p>The next server record in the list (if there are vhosts)</p>

<pre>  $s_next = $s-&gt;next();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $s_next ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example the following code traverses all the servers, starting from the base server and continuing to vhost servers, counting all available vhosts:</p>

<pre>  use Apache2::ServerRec ();
  use Apache2::ServerUtil ();
  my $server = Apache2::ServerUtil-&gt;server;
  my $vhosts = 0;
  for (my $s = $server-&gt;next; $s; $s = $s-&gt;next) {
      $vhosts++;
  }
  print &quot;There are $vhosts virtual hosts&quot;;
</pre> <h3>&quot;path&quot;</h3>
<p>Get/set pathname for the &quot;ServerPath&quot; setting</p>

<pre>  $path      = $s-&gt;path();
  $prev_path = $s-&gt;path($new_path);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_path ( string )</dt> 
<dd>If passed, sets the new path. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $path ( string )</dt> 
<dd>Returns the path setting. <p>If $new_path is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;port&quot;</h3>
<p>Get/set the port value</p>

<pre>  $port      = $s-&gt;port();
  $prev_port = $s-&gt;port($new_port);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_port ( integer )</dt> 
<dd>If passed, sets the new port. <p>Note the limited functionality under threaded MPMs.</p> <p>META: I don't think one should be allowed to change port number after the server has started.</p> </dd> 
<dt>ret: $port ( integer )</dt> 
<dd>Returns the port setting. <p>If $new_port is passed returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;process&quot;</h3>
<p>The process this server is running in</p>

<pre>  $proc = $s-&gt;process();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $proc ( &quot;Apache2::Process object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;server_admin&quot;</h3>
<p>Get/set the &quot;ServerAdmin&quot; value</p>

<pre>  $server_admin      = $s-&gt;server_admin();
  $prev_server_admin = $s-&gt;server_admin($new_server_admin);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_server_admin ( string )</dt> 
<dd>If passed, sets the new &quot;ServerAdmin&quot; value. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $server_admin ( string )</dt> 
<dd>Returns the &quot;ServerAdmin&quot; value. <p>If $new_server_admin is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;server_hostname&quot;</h3>
<p>Get/set the &quot;ServerName&quot; value</p>

<pre>  $server_hostname      = $s-&gt;server_hostname();
  $prev_server_hostname = $s-&gt;server_hostname($new_server_hostname);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_server_hostname ( string )</dt> 
<dd>If passed, sets the &quot;ServerName&quot; value <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $server_hostname ( string )</dt> 
<dd>Returns the &quot;ServerName&quot; value <p>If $new_server_hostname is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;timeout&quot;</h3>
<p>Get/set the timeout (&quot;TimeOut&quot;) (in microsecs), which Apache will wait for before it gives up doing something</p>

<pre>  $timeout      = $s-&gt;timeout();
  $prev_timeout = $s-&gt;timeout($new_timeout);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_timeout ( integer )</dt> 
<dd>If passed, sets the new timeout (the value should be in microseconds). <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $timeout ( integer )</dt> 
<dd>Returns the timeout setting in microseconds. <p>If $new_timeout is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Let us repeat again: the timeout values is microseconds. For example to set the timeout to 20 secs:</p>

<pre>  $s-&gt;timeout(20_000_000);
</pre> <h2>Notes</h2> <h3>Limited Functionality under Threaded MPMs</h3>
<p>Note that under threaded MPMs, some of the read/write accessors, will be able to set values only before threads are spawned (i.e. before the &quot;ChildInit phase&quot;). Therefore if you are developing your application on the non-threaded MPM, but planning to have it run under threaded mpm, you should not use those methods to set values after the ChildInit phase.</p>
<p>The affected accessor methods are marked as such in their respective documentation entries.</p> <h2>Unsupported API</h2>
<p>&quot;Apache2::ServerRec&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;addrs&quot;</h3>
<p>Get the addrs value</p>

<pre>  $addrs = $s-&gt;addrs();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $addrs ( &quot;Apache2::ServerAddr&quot; )</dt> 
<dd>Returns the addrs setting.</dd> 
<dt>since: subject to change</dt> 

</dl>
<p>META: this methods returns a vhost-specific Apache2::ServerAddr object, which is not implemented at the moment. See the struct server_addr_rec entry in httpd-2.0/include/httpd.h for more information. It seems that most (all?) of the information in that record is available through other APIs.</p> <h3>&quot;lookup_defaults&quot;</h3>
<p>Get the lookup_defaults value. MIME type info, etc., before we start checking per-directory info.</p>

<pre>  $lookup_defaults = $s-&gt;lookup_defaults();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $lookup_defaults ( &quot;Apache2::ConfVector&quot; )</dt> 
<dd>Returns the lookup_defaults setting.</dd> 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;module_config&quot;</h3>
<p>Get config vector containing pointers to modules' per-server config structures.</p>

<pre>  $module_config = $s-&gt;module_config();
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $module_config ( &quot;Apache2::ConfVector&quot; )</dt> 
<dd>Returns the module_config setting.</dd> 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;names&quot;</h3>
<p>Get/set the value(s) for the &quot;ServerAlias&quot; setting</p>

<pre>  $names      = $s-&gt;names();
  $prev_names = $s-&gt;names($new_names);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_names ( &quot;APR::ArrayHeader&quot; )</dt> 
<dd>If passed, sets the new names. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $names ( &quot;APR::ArrayHeader&quot; )</dt> 
<dd>Returns the names setting. <p>If $new_names is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: we don't have &quot;APR::ArrayHeader&quot; yet</p> <h3>&quot;wild_names&quot;</h3>
<p>Wildcarded names for ServerAlias servers</p>

<pre>  $wild_names      = $s-&gt;wild_names();
  $prev_wild_names = $s-&gt;wild_names($new_wild_names);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>opt arg1: $new_wild_names ( &quot;APR::ArrayHeader&quot; )</dt> 
<dd>If passed, sets the new wild_names. <p>Note the limited functionality under threaded MPMs.</p> </dd> 
<dt>ret: $wild_names ( &quot;APR::ArrayHeader&quot; )</dt> 
<dd>Returns the wild_names setting. <p>If $new_wild_names is passed, returns the setting before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: we don't have &quot;APR::ArrayHeader&quot; yet</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
