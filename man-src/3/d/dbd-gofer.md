---
title: "DBD::Gofer(3)"
name: "dbd-gofer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer/"
description: "DBD::Gofer – A stateless-proxy driver for communicating with a remote DBI"
---

<p>DBD::Gofer – A stateless-proxy driver for communicating with a remote DBI</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  $original_dsn = "dbi:..."; # your original DBI Data Source Name
  $dbh = DBI-&gt;connect("dbi:Gofer:transport=$transport;...;dsn=$original_dsn",
                      $user, $passwd, \%attributes);
  ... use $dbh as if it was connected to $original_dsn ...</code></pre><p>The "transport=$transport" part specifies the name of the module to use to transport the requests to the remote DBI. If $transport doesn't contain any double colons then it's prefixed with "DBD::Gofer::Transport::".</p><p>The "dsn=$original_dsn" part must be the last element of the DSN because everything after "dsn=" is assumed to be the DSN that the remote DBI should use.</p><p>The "..." represents attributes that influence the operation of the Gofer driver or transport. These are described below or in the documentation of the transport module being used.</p><h2>DESCRIPTION</h2>
<p>DBD::Gofer is a DBI database driver that forwards requests to another DBI driver, usually in a separate process, often on a separate machine. It tries to be as transparent as possible so it appears that you are using the remote driver directly.</p>
<p>DBD::Gofer is very similar to DBD::Proxy. The major difference is that with DBD::Gofer no state is maintained on the remote end. That means every request contains all the information needed to create the required state. (So, for example, every request includes the DSN to connect to.) Each request can be sent to any available server. The server executes the request and returns a single response that includes all the data.</p>
<p>This is very similar to the way http works as a stateless protocol for the web. Each request from your web browser can be handled by a different web server process.</p> <h3>Use Cases</h3>
<p>This may seem like pointless overhead but there are situations where this is a very good thing. Let's consider a specific case.</p>
<p>Imagine using DBD::Gofer with an http transport. Your application calls <b>connect()</b>, prepare(&quot;select * from table where foo=?&quot;), <b>bind_param()</b>, and <b>execute()</b>. At this point DBD::Gofer builds a request containing all the information about the method calls. It then uses the httpd transport to send that request to an apache web server.</p>
<p>This 'dbi execute' web server executes the request (using DBI::Gofer::Execute and related modules) and builds a response that contains all the rows of data, if the statement returned any, along with all the attributes that describe the results, such as $sth-&gt;{NAME}. This response is sent back to DBD::Gofer which unpacks it and presents it to the application as if it had executed the statement itself.</p> <h3>Advantages</h3>
<p>Okay, but you still don't see the point? Well let's consider what we've gained:</p>
<p><i>Connection Pooling and Throttling</i></p>
<p>The 'dbi execute' web server leverages all the functionality of web infrastructure in terms of load balancing, high-availability, firewalls, access management, proxying, caching.</p>
<p>At its most basic level you get a configurable pool of persistent database connections.</p>
<p><i>Simple Scaling</i></p>
<p>Got thousands of processes all trying to connect to the database? You can use DBD::Gofer to connect them to your smaller pool of 'dbi execute' web servers instead.</p>
<p><i>Caching</i></p>
<p>Client-side caching is as simple as adding &quot;&quot;cache=1&quot;&quot; to the DSN. This feature alone can be worth using DBD::Gofer for.</p>
<p><i>Fewer Network Round-trips</i></p>
<p>DBD::Gofer sends as few requests as possible (dependent on the policy being used).</p>
<p><i>Thin Clients / Unsupported Platforms</i></p>
<p>You no longer need drivers for your database on every system. DBD::Gofer is pure perl.</p> <h2>CONSTRAINTS</h2>
<p>There are some natural constraints imposed by the DBD::Gofer 'stateless' approach. But not many:</p> <h3>You can't change database handle attributes after <b>connect()</b></h3>
<p>You can't change database handle attributes after you've connected. Use the <b>connect()</b> call to specify all the attribute settings you want.</p>
<p>This is because it's critical that when a request is complete the database handle is left in the same state it was when first connected.</p>
<p>An exception is made for attributes with names starting &quot;&quot;private_&quot;&quot;: They can be set after <b>connect()</b> but the change is only applied locally.</p> <h3>You can't change statement handle attributes after <b>prepare()</b></h3>
<p>You can't change statement handle attributes after prepare.</p>
<p>An exception is made for attributes with names starting &quot;&quot;private_&quot;&quot;: They can be set after <b>prepare()</b> but the change is only applied locally.</p> <h3>You can't use transactions</h3>
<p>AutoCommit only. Transactions aren't supported.</p>
<p>(In theory transactions could be supported when using a transport that maintains a connection, like &quot;stream&quot; does. If you're interested in this please get in touch via dbi-dev@perl.org)</p> <h3>You can't call driver-private sth methods</h3>
<p>But that's rarely needed anyway.</p> <h2>GENERAL CAVEATS</h2>
<p>A few important things to keep in mind when using DBD::Gofer:</p> <h3>Temporary tables, locks, and other per-connection persistent state</h3>
<p>You shouldn't expect any per-session state to persist between requests. This includes locks and temporary tables.</p>
<p>Because the server-side may execute your requests via a different database connections, you can't rely on any per-connection persistent state, such as temporary tables, being available from one request to the next.</p>
<p>This is an easy trap to fall into. A good way to check for this is to test your code with a Gofer policy package that sets the &quot;connect_method&quot; policy to 'connect' to force a new connection for each request. The &quot;pedantic&quot; policy does this.</p> <h3>Driver-private Database Handle Attributes</h3>
<p>Some driver-private dbh attributes may not be available if the driver has not implemented the <b>private_attribute_info()</b> method (added in DBI 1.54).</p> <h3>Driver-private Statement Handle Attributes</h3>
<p>Driver-private sth attributes can be set in the <b>prepare()</b> call. TODO</p>
<p>Some driver-private sth attributes may not be available if the driver has not implemented the <b>private_attribute_info()</b> method (added in DBI 1.54).</p> <h3>Multiple Resultsets</h3>
<p>Multiple resultsets are supported only if the driver supports the <b>more_results()</b> method (an exception is made for DBD::Sybase).</p> <h3>Statement activity that also updates dbh attributes</h3>
<p>Some drivers may update one or more dbh attributes after performing activity on a child sth. For example, DBD::mysql provides $dbh-&gt;{mysql_insertid} in addition to $sth-&gt;{mysql_insertid}. Currently mysql_insertid is supported via a hack but a more general mechanism is needed for other drivers to use.</p> <h3>Methods that report an error always return undef</h3>
<p>With DBD::Gofer, a method that sets an error always return an undef or empty list. That shouldn't be a problem in practice because the DBI doesn't define any methods that return meaningful values while also reporting an error.</p> <h3>Subclassing only applies to client-side</h3>
<p>The RootClass and DbTypeSubclass attributes are not passed to the Gofer server.</p> <h2>CAVEATS FOR SPECIFIC METHODS</h2> <h3>last_insert_id</h3>
<p>To enable use of last_insert_id you need to indicate to DBD::Gofer that you'd like to use it. You do that my adding a &quot;go_last_insert_id_args&quot; attribute to the <b>do()</b> or <b>prepare()</b> method calls. For example:</p>

<pre>    $dbh-&gt;do($sql, { go_last_insert_id_args =&gt; [...] });
</pre>
<p>or</p>

<pre>    $sth = $dbh-&gt;prepare($sql, { go_last_insert_id_args =&gt; [...] });
</pre>
<p>The array reference should contains the args that you want passed to the <b>last_insert_id()</b> method.</p> <h3>execute_for_fetch</h3>
<p>The array methods <b>bind_param_array()</b> and <b>execute_array()</b> are supported. When <b>execute_array()</b> is called the data is serialized and executed in a single round-trip to the Gofer server. This makes it very fast, but requires enough memory to store all the serialized data.</p>
<p>The <b>execute_for_fetch()</b> method currently isn't optimised, it uses the DBI fallback behaviour of executing each tuple individually. (It could be implemented as a wrapper for <b>execute_array()</b> - patches welcome.)</p> <h2>TRANSPORTS</h2>
<p>DBD::Gofer doesn't concern itself with transporting requests and responses to and fro. For that it uses special Gofer transport modules.</p>
<p>Gofer transport modules usually come in pairs: one for the 'client' DBD::Gofer driver to use and one for the remote 'server' end. They have very similar names:</p>

<pre>    DBD::Gofer::Transport::&lt;foo&gt;
    DBI::Gofer::Transport::&lt;foo&gt;
</pre>
<p>Sometimes the transports on the DBD and DBI sides may have different names. For example DBD::Gofer::Transport::http is typically used with DBI::Gofer::Transport::mod_perl (DBD::Gofer::Transport::http and DBI::Gofer::Transport::mod_perl modules are part of the GoferTransport-http distribution).</p> <h3>Bundled Transports</h3>
<p>Several transport modules are provided with DBD::Gofer:</p>
<p><i>null</i></p>
<p>The null transport is the simplest of them all. It doesn't actually transport the request anywhere. It just serializes (freezes) the request into a string, then thaws it back into a data structure before passing it to DBI::Gofer::Execute to execute. The same freeze and thaw is applied to the results.</p>
<p>The null transport is the best way to test if your application will work with Gofer. Just set the DBI_AUTOPROXY environment variable to &quot;&quot;dbi:Gofer:transport=null;policy=pedantic&quot;&quot; (see &quot;Using DBI_AUTOPROXY&quot; below) and run your application, or ideally its test suite, as usual.</p>
<p>It doesn't take any parameters.</p>
<p><i>pipeone</i></p>
<p>The pipeone transport launches a subprocess for each request. It passes in the request and reads the response.</p>
<p>The fact that a new subprocess is started for each request ensures that the server side is truly stateless. While this does make the transport <i>very</i> slow, it is useful as a way to test that your application doesn't depend on per-connection state, such as temporary tables, persisting between requests.</p>
<p>It's also useful both as a proof of concept and as a base class for the stream driver.</p>
<p><i>stream</i></p>
<p>The stream driver also launches a subprocess and writes requests and reads responses, like the pipeone transport. In this case, however, the subprocess is expected to handle more that one request. (Though it will be automatically restarted if it exits.)</p>
<p>This is the first transport that is truly useful because it can launch the subprocess on a remote machine using &quot;ssh&quot;. This means you can now use DBD::Gofer to easily access any databases that's accessible from any system you can login to. You also get all the benefits of ssh, including encryption and optional compression.</p>
<p>See &quot;Using DBI_AUTOPROXY&quot; below for an example.</p> <h3>Other Transports</h3>
<p>Implementing a Gofer transport is <i>very</i> simple, and more transports are very welcome. Just take a look at any existing transports that are similar to your needs.</p>
<p><i>http</i></p>
<p>See the GoferTransport-http distribution on CPAN: http://search.cpan.org/dist/GoferTransport-http/</p>
<p><i>Gearman</i></p>
<p>I know Ask Bjørn Hansen has implemented a transport for the &quot;gearman&quot; distributed job system, though it's not on CPAN at the time of writing this.</p> <h2>CONNECTING</h2>
<p>Simply prefix your existing DSN with &quot;&quot;dbi:Gofer:transport=$transport;dsn=&quot;&quot; where $transport is the name of the Gofer transport you want to use (see &quot;TRANSPORTS&quot;). The &quot;transport&quot; and &quot;dsn&quot; attributes must be specified and the &quot;dsn&quot; attributes must be last.</p>
<p>Other attributes can be specified in the DSN to configure DBD::Gofer and/or the Gofer transport module being used. The main attributes after &quot;transport&quot;, are &quot;url&quot; and &quot;policy&quot;. These and other attributes are described below.</p> <h3>Using DBI_AUTOPROXY</h3>
<p>The simplest way to try out DBD::Gofer is to set the DBI_AUTOPROXY environment variable. In this case you don't include the &quot;dsn=&quot; part. For example:</p>

<pre>    export DBI_AUTOPROXY=&quot;dbi:Gofer:transport=null&quot;
</pre>
<p>or, for a more useful example, try:</p>

<pre>    export DBI_AUTOPROXY=&quot;dbi:Gofer:transport=stream;url=ssh:user@example.com&quot;
</pre> <h3>Connection Attributes</h3>
<p>These attributes can be specified in the DSN. They can also be passed in the \%attr parameter of the DBI connect method by adding a &quot;&quot;go_&quot;&quot; prefix to the name.</p>
<p><i>transport</i></p>
<p>Specifies the Gofer transport class to use. Required. See &quot;TRANSPORTS&quot; above.</p>
<p>If the value does not include &quot;::&quot; then &quot;&quot;DBD::Gofer::Transport::&quot;&quot; is prefixed.</p>
<p>The transport object can be accessed via $h-&gt;{go_transport}.</p>
<p><i>dsn</i></p>
<p>Specifies the DSN for the remote side to connect to. Required, and must be last.</p>
<p><i>url</i></p>
<p>Used to tell the transport where to connect to. The exact form of the value depends on the transport used.</p>
<p><i>policy</i></p>
<p>Specifies the policy to use. See &quot;CONFIGURING BEHAVIOUR POLICY&quot;.</p>
<p>If the value does not include &quot;::&quot; then &quot;&quot;DBD::Gofer::Policy&quot;&quot; is prefixed.</p>
<p>The policy object can be accessed via $h-&gt;{go_policy}.</p>
<p><i>timeout</i></p>
<p>Specifies a timeout, in seconds, to use when waiting for responses from the server side.</p>
<p><i>retry_limit</i></p>
<p>Specifies the number of times a failed request will be retried. Default is 0.</p>
<p><i>retry_hook</i></p>
<p>Specifies a code reference to be called to decide if a failed request should be retried. The code reference is called like this:</p>

<pre>  $transport = $h-&gt;{go_transport};
  $retry = $transport-&gt;go_retry_hook-&gt;($request, $response, $transport);
</pre>
<p>If it returns true then the request will be retried, up to the &quot;retry_limit&quot;. If it returns a false but defined value then the request will not be retried. If it returns undef then the default behaviour will be used, as if &quot;retry_hook&quot; had not been specified.</p>
<p>The default behaviour is to retry requests where $request-&gt;is_idempotent is true, or the error message matches &quot;/induced by DBI_GOFER_RANDOM/&quot;.</p>
<p><i>cache</i></p>
<p>Specifies that client-side caching should be performed. The value is the name of a cache class to use.</p>
<p>Any class implementing get($key) and set($key, $value) methods can be used. That includes a great many powerful caching classes on CPAN, including the Cache and Cache::Cache distributions.</p>
<p>You can use &quot;&quot;cache=1&quot;&quot; is a shortcut for &quot;&quot;cache=DBI::Util::CacheMemory&quot;&quot;. See DBI::Util::CacheMemory for a description of this simple fast default cache.</p>
<p>The cache object can be accessed via $h-&gt;go_cache. For example:</p>

<pre>    $dbh-&gt;go_cache-&gt;clear; # free up memory being used by the cache
</pre>
<p>The cache keys are the frozen (serialized) requests, and the values are the frozen responses.</p>
<p>The default behaviour is to only use the cache for requests where $request-&gt;is_idempotent is true (i.e., the dbh has the ReadOnly attribute set or the SQL statement is obviously a SELECT without a FOR UPDATE clause.)</p>
<p>For even more control you can use the &quot;go_cache&quot; attribute to pass in an instantiated cache object. Individual methods, including <b>prepare()</b>, can also specify alternative caches via the &quot;go_cache&quot; attribute. For example, to specify no caching for a particular query, you could use</p>

<pre>    $sth = $dbh-&gt;prepare( $sql, { go_cache =&gt; 0 } );
</pre>
<p>This can be used to implement different caching policies for different statements.</p>
<p>It's interesting to note that DBD::Gofer can be used to add client-side caching to any (gofer compatible) application, with no code changes and no need for a gofer server. Just set the DBI_AUTOPROXY environment variable like this:</p>

<pre>    DBI_AUTOPROXY='dbi:Gofer:transport=null;cache=1'
</pre> <h2>CONFIGURING BEHAVIOUR POLICY</h2>
<p>DBD::Gofer supports a 'policy' mechanism that allows you to fine-tune the number of round-trips to the Gofer server. The policies are grouped into classes (which may be subclassed) and referenced by the name of the class.</p>
<p>The DBD::Gofer::Policy::Base class is the base class for all the policy packages and describes all the available policies.</p>
<p>Three policy packages are supplied with DBD::Gofer:</p>
<p>DBD::Gofer::Policy::pedantic is most 'transparent' but slowest because it makes more round-trips to the Gofer server.</p>
<p>DBD::Gofer::Policy::classic is a reasonable compromise - it's the default policy.</p>
<p>DBD::Gofer::Policy::rush is fastest, but may require code changes in your applications.</p>
<p>Generally the default &quot;classic&quot; policy is fine. When first testing an existing application with Gofer it is a good idea to start with the &quot;pedantic&quot; policy first and then switch to &quot;classic&quot; or a custom policy, for final testing.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The development of DBD::Gofer and related modules was sponsored by Shopzilla.com (&lt;http://Shopzilla.com&gt;), where I currently work.</p> <h2>SEE ALSO</h2>
<p>DBI::Gofer::Request, DBI::Gofer::Response, DBI::Gofer::Execute.</p>
<p>DBI::Gofer::Transport::Base, DBD::Gofer::Policy::Base.</p>
<p>DBI</p> <h2>Caveats for specific drivers</h2>
<p>This section aims to record issues to be aware of when using Gofer with specific drivers. It usually only documents issues that are not natural consequences of the limitations of the Gofer approach - as documented above.</p> <h2>TODO</h2>
<p>This is just a random brain dump... (There's more in the source of the Changes file, not the pod)</p>
<p>Document policy mechanism</p>
<p>Add mechanism for transports to list config params and for Gofer to apply any that match (and warn if any left over?)</p>
<p>Driver-private sth attributes - set via <b>prepare()</b> - change DBI spec</p>
<p>add hooks into transport base class for checking &amp; updating a result set cache <br/> ie via a standard cache interface such as: <br/> http://search.cpan.org/~robm/Cache-FastMmap/FastMmap.pm <br/> http://search.cpan.org/~bradfitz/Cache-Memcached/lib/Cache/Memcached.pm <br/> http://search.cpan.org/~dclinton/Cache-Cache/ <br/> http://search.cpan.org/~cleishman/Cache/ Also caching instructions could be passed through the httpd transport layer in such a way that appropriate http cache headers are added to the results so that web caches (squid etc) could be used to implement the caching. (MUST require the use of GET rather than POST requests.)</p>
<p>Rework handling of installed_methods to not piggyback on dbh_attributes?</p>
<p>Perhaps support transactions for transports where it's possible (ie null and stream)? Would make stream transport (ie ssh) more useful to more people.</p>
<p>Make sth_result_attr more like dbh_attributes (using '*' etc)</p>
<p>Add @val = FETCH_many(@names) to DBI in C and use in Gofer/Execute?</p>
<p>Implement _new_sth in C.</p>
