---
title: "Apache2::Connection(3)"
name: "apache2-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-connection/"
description: "Apache2::Connection – Perl API for Apache connection object"
---

<p>Apache2::Connection – Perl API for Apache connection object</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Connection ();
  use Apache2::RequestRec ();
  my $c = $r-&gt;connection;
  my $c = $r-&gt;connection;   
  # is connection still open?
  $status = $c-&gt;aborted;
  
  # base server
  $base_server = $c-&gt;base_server();
  
  # needed for creating buckets/brigades
  $ba = $c-&gt;bucket_alloc();
  
  # client's socket
  $socket = $c-&gt;client_socket;
  
  # unique connection id
  $id = $c-&gt;id();
  
  # connection filters stack
  $input_filters = $c-&gt;input_filters();
  $output_filters = $c-&gt;output_filters();
  
  # keep the connection alive?
  $status = $c-&gt;keepalive();
  
  # how many requests served over the current connection
  $served = $c-&gt;keepalives();
  
  # this connection's local and remote socket addresses
  $local_sa  = $c-&gt;local_addr();
  $remote_sa = $c-&gt;remote_addr();
  
  # local and remote hostnames
  $local_host = $c-&gt;local_host();
  $remote_host = $c-&gt;get_remote_host();
  $remote_host = $c-&gt;remote_host();
  
  # server and remote client's IP addresses
  $local_ip = $c-&gt;local_ip();
  $remote_ip = $c-&gt;remote_ip();
  
  # connection level Apache notes
  $notes = $c-&gt;notes();
  
  # this connection's pool
  $p = $c-&gt;pool();</code></pre><h2>Description</h2>
<p>&quot;Apache2::RequestRec&quot; provides the Perl API for Apache connection record object.</p> <h2>API</h2>
<p>&quot;Apache2::Connection&quot; provides the following functions and/or methods:</p> <h3>&quot;aborted&quot;</h3>
<p>Check whether the connection is still open</p>

<pre>  $status = $c-&gt;aborted();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $status ( boolean )</dt> 
<dd>true if the connection has been aborted, false if still open</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;base_server&quot;</h3>
<p>Physical server this connection came in on (main server or vhost):</p>

<pre>  $base_server = $c-&gt;base_server();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $base_server ( &quot;Apache2::Server object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;bucket_alloc&quot;</h3>
<p>The bucket allocator to use for all bucket/brigade creations</p>

<pre>  $ba = $c-&gt;bucket_alloc();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This object is needed by &quot;APR::Bucket&quot; and &quot;APR::Brigade&quot; methods/functions.</p> <h3>&quot;client_socket&quot;</h3>
<p>Get/set the client socket</p>

<pre>  $socket      = $c-&gt;client_socket;
  $prev_socket = $c-&gt;client_socket($new_socket);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_socket ( &quot;APR::Socket object&quot; object )</dt> 
<dd>If passed a new socket will be set.</dd> 
<dt>ret: $socket ( &quot;APR::Socket object&quot; object )</dt> 
<dd>current client socket <p>if the optional argument $new_socket was passed the previous socket object is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;get_remote_host&quot;</h3>
<p>Lookup the client's DNS hostname or IP address</p>

<pre>  $remote_host = $c-&gt;remote_host();
  $remote_host = $c-&gt;remote_host($type);
  $remote_host = $c-&gt;remote_host($type, $dir_config);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
<dd>The current connection</dd> 
<dt>opt arg1: $type ( &quot;:remotehost constant&quot; )</dt> 
<dd>The type of lookup to perform:</dd>
</dl> <dl> 
<dt>&quot;Apache2::Const::REMOTE_DOUBLE_REV&quot;</dt> 
<dd>will always force a DNS lookup, and also force a double reverse lookup, regardless of the &quot;HostnameLookups&quot; setting. The result is the (double reverse checked) hostname, or undef if any of the lookups fail.</dd> 
<dt>&quot;Apache2::Const::REMOTE_HOST&quot;</dt> 
<dd>returns the hostname, or &quot;undef&quot; if the hostname lookup fails. It will force a DNS lookup according to the &quot;HostnameLookups&quot; setting.</dd> 
<dt>&quot;Apache2::Const::REMOTE_NAME&quot;</dt> 
<dd>returns the hostname, or the dotted quad if the hostname lookup fails. It will force a DNS lookup according to the &quot;HostnameLookups&quot; setting.</dd> 
<dt>&quot;Apache2::Const::REMOTE_NOLOOKUP&quot;</dt> 
<dd>is like &quot;Apache2::Const::REMOTE_NAME&quot; except that a DNS lookup is never forced.</dd>
</dl> <p>Default value is &quot;Apache2::Const::REMOTE_NAME&quot;.</p> <dl> 
<dt>opt arg2: $dir_config ( &quot;Apache2::ConfVector object&quot; )</dt> 
<dd>The directory config vector from the request. It's needed to find the container in which the directive &quot;HostnameLookups&quot; is set. To get one for the current request use &quot;$r-&gt;per_dir_config&quot;. <p>By default, &quot;undef&quot; is passed, in which case it's the same as if &quot;HostnameLookups&quot; was set to &quot;Off&quot;.</p> </dd> 
<dt>ret: $remote_host ( string/undef )</dt> 
<dd>The remote hostname. If the configuration directive <b>HostNameLookups</b> is set to off, this returns the dotted decimal representation of the client's IP address instead. Might return &quot;undef&quot; if the hostname is not known.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>The result of &quot;get_remote_host&quot; call is cached in &quot;$c-&gt;remote_host&quot;. If the latter is set, &quot;get_remote_host&quot; will return that value immediately, w/o doing any checkups.</p> <h3>&quot;id&quot;</h3>
<p>ID of this connection; unique at any point in time</p>

<pre>  $id = $c-&gt;id();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $id (integer)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;input_filters&quot;</h3>
<p>Get/set the first filter in a linked list of protocol level input filters:</p>

<pre>  $input_filters      = $c-&gt;input_filters();
  $prev_input_filters = $c-&gt;input_filters($new_input_filters);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_input_filters</dt> 
<dd>Set a new value</dd> 
<dt>ret: $input_filters ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter in the connection input filters chain. <p>If $new_input_filters was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For an example see: Bucket Brigades-based Protocol Module</p> <h3>&quot;keepalive&quot;</h3>
<p>This method answers the question: Should the the connection be kept alive for another HTTP request after the current request is completed?</p>

<pre>  $status = $c-&gt;keepalive();
  $status = $c-&gt;keepalive($new_status);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_status ( &quot;:conn_keepalive constant&quot; )</dt> 
<dd>Normally you should not mess with setting this option when handling the HTTP protocol. If you do (for example when sending your own headers set with &quot;$r-&gt;assbackwards&quot;) -- take a look at the <b>ap_set_keepalive()</b> function in <i>httpd-2.0/modules/http/http_protocol.c</i>.</dd> 
<dt>ret: $status ( &quot;:conn_keepalive constant&quot; )</dt> 
<dd>The method does <b>not</b> return true or false, but one of the states which can be compared against (&quot;:conn_keepalive constants&quot;).</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Unless you set this value yourself when implementing non-HTTP protocols, it's only relevant for HTTP requests.</p>
<p>For example:</p>

<pre>  use Apache2::RequestRec ();
  use Apache2::Connection ();
  
  use Apache2::Const -compile =&gt; qw(:conn_keepalive);
  ...
  my $c = $r-&gt;connection;
  if ($c-&gt;keepalive == Apache2::Const::CONN_KEEPALIVE) {
      # do something
  }
  elsif ($c-&gt;keepalive == Apache2::Const::CONN_CLOSE) {
      # do something else
  }
  elsif ($c-&gt;keepalive == Apache2::Const::CONN_UNKNOWN) {
      # do yet something else
  }
  else {
      # die &quot;unknown state&quot;;
  }
</pre>
<p>Notice that new states could be added later by Apache, so your code should make no assumptions and do things only if the desired state matches.</p> <h3>&quot;keepalives&quot;</h3>
<p>How many requests were already served over the current connection.</p>

<pre>  $served = $c-&gt;keepalives();
  $served = $c-&gt;keepalives($new_served);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_served (integer)</dt> 
<dd>Set the number of served requests over the current connection. Normally you won't do that when handling HTTP requests. (But see below a note regarding &quot;$r-&gt;assbackwards&quot;).</dd> 
<dt>ret: $served (integer)</dt> 
<dd>How many requests were already served over the current connection. <p>In most handlers, but HTTP output filter handlers, that value doesn't count the current request. For the latter it'll count the current request.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method is only relevant for keepalive connections. The core connection output filter &quot;ap_http_header_filter&quot; increments this value when the response headers are sent and it decides that the connection should not be closed (see ap_set_keepalive()).</p>
<p>If you send your own set of HTTP headers with &quot;$r-&gt;assbackwards&quot;, which includes the &quot;Keep-Alive&quot; HTTP response header, you must make sure to increment the &quot;keepalives&quot; counter.</p> <h3>&quot;local_addr&quot;</h3>
<p>Get this connection's local socket address</p>

<pre>  $local_sa = $c-&gt;local_addr();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $local_sa ( &quot;APR::SockAddr object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;local_host&quot;</h3>
<p>used for ap_get_server_name when UseCanonicalName is set to DNS (ignores setting of HostnameLookups)</p>

<pre>  $local_host = $c-&gt;local_host();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $local_host (string)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: you probably shouldn't use this method, but ( &quot;get_server_name&quot; ) if inside request and $r is available.</p> <h3>&quot;local_ip&quot;</h3>
<p>server IP address</p>

<pre>  $local_ip = $c-&gt;local_ip();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $local_ip (string)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;notes&quot;</h3>
<p>Get/set text notes for the duration of this connection. These notes can be passed from one module to another (not only mod_perl, but modules in any other language):</p>

<pre>  $notes      = $c-&gt;notes();
  $prev_notes = $c-&gt;notes($new_notes);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_notes ( &quot;APR::Table object&quot; )</dt> 
 
<dt>ret: $notes ( &quot;APR::Table object&quot; )</dt> 
<dd>the current notes table. <p>if the $new_notes argument was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Also see &quot;$r-&gt;notes&quot;</p> <h3>&quot;output_filters&quot;</h3>
<p>Get the first filter in a linked list of protocol level output filters:</p>

<pre>  $output_filters = $c-&gt;output_filters();
  $prev_output_filters = $r-&gt;output_filters($new_output_filters);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_output_filters</dt> 
<dd>Set a new value</dd> 
<dt>ret: $output_filters ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter in the connection output filters chain. <p>If $new_output_filters was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For an example see: Bucket Brigades-based Protocol Module</p> <h3>&quot;pool&quot;</h3>
<p>Pool associated with this connection</p>

<pre>  $p = $c-&gt;pool();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $p ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;remote_addr&quot;</h3>
<p>Get this connection's remote socket address</p>

<pre>  $remote_sa = $c-&gt;remote_addr();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $remote_sa ( &quot;APR::SockAddr object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;remote_ip&quot;</h3>
<p>Client's IP address</p>

<pre>  $remote_ip      = $c-&gt;remote_ip();
  $prev_remote_ip = $c-&gt;remote_ip($new_remote_ip);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $new_remote_ip ( string )</dt> 
<dd>If passed a new value will be set</dd> 
<dt>ret: $remote_ip ( string )</dt> 
<dd>current remote ip address <p>if the optional argument $new_remote_ip was passed the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;remote_host&quot;</h3>
<p>Client's DNS name:</p>

<pre>  $remote_host = $c-&gt;remote_host();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $remote_host ( string/undef )</dt> 
<dd>If &quot;$c-&gt;get_remote_host&quot; was run it returns the cached value, which is a client DNS name or &quot;&quot; if it wasn't found. If the check wasn't run -- &quot;undef&quot; is returned.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>It's best to to call &quot;$c-&gt;get_remote_host&quot; instead of directly accessing this variable.</p> <h2>Unsupported API</h2>
<p>&quot;Apache2::Connection&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;conn_config&quot;</h3>
<p>Config vector containing pointers to connections per-server config structures</p>

<pre>  $ret = $c-&gt;conn_config();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $ret ( &quot;Apache2::ConfVector object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;sbh&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>handle to scoreboard information for this connection</p>

<pre>  $sbh = $c-&gt;sbh();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>ret: $sbh (XXX)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: Not sure how this can be used from mod_perl at the moment. Unless &quot;Apache2::Scoreboard&quot; is extended to provide a hook to read from this variable.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
