---
title: "mtpolicyd(1)"
name: "mtpolicyd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtpolicyd/"
description: "mtpolicyd – a modular policy daemon for postfix"
---

<p>mtpolicyd – the mtpolicyd executable</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>mtpolicyd is a policy daemon for postfix access delegation.</p>
<p>It can be configured to accept connections on several ports from a postfix MTA. For each port a VirtualHost can be configured and for each VirtualHost several Plugins can be configured.</p> <h2>NAME</h2>
<p>mtpolicyd - a modular policy daemon for postfix</p> <h2>EXAMPLE</h2>
<p>In postfix main.cf:</p>

<pre>  smtpd_recipient_restrictions = check_policy_service inet:127.0.0.1:12345
</pre>
<p>In mtpolicyd.conf:</p>

<pre>  # listen on port 12345 (multiple ports can be separated by ',')
  port=&quot;127.0.0.1:12345&quot;
  # defined host for this port
  &lt;VirtualHost 12345&gt;
    name=example_vhost
    &lt;Plugin spamhaus_bl&gt;
      module=&quot;RBL&quot;
      domain=&quot;sbl.spamhaus.org&quot;
      mode=reject
    &lt;/Plugin&gt;
  &lt;/VirtualHost&gt;
</pre>
<p>This check will execute a simple RBL lookup against dbl.spamhaus.org.</p> <h2>COMMANDLINE OPTIONS</h2>
<pre>  mtpolicyd
    [-h|--help]
    [-c|--config=&lt;file&gt;]
    [-f|--foreground]
    [-l|--loglevel=&lt;level&gt;]
    [-d|--dump_vhosts]
</pre>
<dl> 
<dt>-h --help</dt> 
<dd>Show available command line options.</dd> 
<dt>-c --config=&lt;file&gt; (default: /etc/mtpolicyd/mtpolicyd.conf)</dt> 
<dd>Specify the path to the configuration file.</dd> 
<dt>-f --foreground</dt> 
<dd>Do not fork to background and log to stdout.</dd> 
<dt>-l --loglevel=&lt;level&gt;</dt> 
<dd>Overwrite the log level specified in the configuration with the specified level.</dd> 
<dt>-d --dump_vhosts</dt> 
<dd>Parse VirtualHosts configuration, print it to stdout and exit.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file is implementend with Config::General which allows apache style configuration files.</p>
<p>mtpolicyd accepts global configuration parameters in the style:</p>

<pre>  key=value
</pre>
<p>Comments begin with '#'.</p>
<p>VirtualHosts must be configured with VirtualHost sections:</p>

<pre>  &lt;VirtualHost &lt;portnumber&gt;&gt;
    name=&lt;name of the vhost&gt;
  &lt;/VirtualHost&gt;
</pre>
<p>Each VirtualHost should contain at least on Plugin.</p>

<pre>  &lt;VirtualHost &lt;portnumber&gt;&gt;
    name=&lt;name of the vhost&gt;
    &lt;Plugin &lt;name of check&gt; &gt;
      module = &quot;&lt;name of plugin&gt;&quot;
      # plugin options
      key=value
    &lt;/Plugin&gt;
  &lt;/VirtualHost&gt;
</pre>
<p>For individual plugin configuration options see the man page of the plugin:</p>

<pre>  Mail::MtPolicyd::Plugin::&lt;name of plugin&gt;
</pre> <h3>GLOBAL CONFIGURATION OPTIONS</h3>
<dl> 
<dt>user</dt> 
<dd>user id to run as</dd> 
<dt>group</dt> 
<dd>group id to run as</dd> 
<dt>pid_file</dt> 
<dd>location of the pid file</dd> 
<dt>log_level</dt> 
<dd>Verbosity of logging: 0=&gt;'err', 1=&gt;'warning', 2=&gt;'notice', 3=&gt;'info', 4=&gt;'debug'</dd> 
<dt>host</dt> 
<dd>ip address to bind to.</dd> 
<dt>port</dt> 
<dd>comma separated list of ports to listen on.</dd> 
<dt>min_servers (default: 4)</dt> 
<dd>The minimum number of client processes to start.</dd> 
<dt>min_spare_servers (default: 4)</dt> 
<dd>The minimum number of client processes that should hanging around idle and wait for new connections. <p>If the number of free processes is below this threshold mtpolicyd will start to create new child processes.</p> </dd> 
<dt>max_spare_servers (default: 12)</dt> 
<dd>The maximum number of idle processes. <p>If the number of idle processes is over this threshold mtpolicyd will start to shutdown child processes.</p> </dd> 
<dt>max_servers (default: 25)</dt> 
<dd>The absolute maximum number of child processes to start.</dd> 
<dt>max_requests (default: 1000)</dt> 
 
<dt>max_keepalive (default: 0)</dt> 
<dd>Number of requests after that mtpolicyd closes the connection or no limit if set to zero. <p>Should be the same value as smtpd_policy_service_reuse_count_limit (postfix &gt;2.12) in postfix/smtpd configuration.</p> </dd> 
<dt>vhost_by_policy_context (default: 0)</dt> 
<dd>Select VirtualHost by 'policy_context' request field. <p>The policy_context will be matched against the 'name' field of the VirtualHost.</p> <p>For example in postfix main.cf use advanced syntax:</p>  <pre>  check_policy_service { inet:localhost:12345, policy_context=reputation }
  ...
  check_policy_service { inet:localhost:12345, policy_context=accounting }
    </pre> <p>In mtpolicyd.conf:</p>  <pre>  port=&quot;127.0.0.1:12345&quot; # only 1 port
  vhost_by_policy_context=1
  &lt;VirtualHost 12345&gt;
    name=reputation
    ... plugins ...
  &lt;/VirtualHost&gt;
  &lt;VirtualHost 12345&gt;
    name=accounting
    ... plugins ...
  &lt;/VirtualHost&gt;
    </pre> <p>The policy_context feature will be available in postfix 3.1 and later.</p> <p>If you just need small differentiations consider using the Mail::MtPolicyd::Plugin::Condition plugin to match against plugin_context field.</p> </dd> 
<dt>request_timeout</dt> 
<dd>Maximum total time for one request.</dd>
</dl> <h2>CONFIGURE CONNECTIONS</h2>
<p>mtpolicyd has a global per process connection pool.</p>
<p>Connections could be registered within the connection pool using a &lt;Connection&gt; block within the configuration. You must at least specify the name of the connection and the module for the connection type.</p>

<pre>  &lt;Connection [name of connection]&gt;
    module = &quot;[connection type]&quot;
    # ... addditional parameters
  &lt;/Connection&gt;
</pre>
<p>Connection modules may require additional parameters.</p>
<p>Currently supported connection modules:</p>
<dl> 
<dt>Sql</dt> 
<dd>Perl DBI based connections for SQL databases. <p>Mail::MtPolicyd::Connection::Sql</p> </dd> 
<dt>Memcached</dt> 
<dd>Connection to a memcached server/cluster. <p>Mail::MtPolicyd::Connection::Memcached</p> </dd> 
<dt>Ldap</dt> 
<dd>Connection to an LDAP directory server. <p>Mail::MtPolicyd::Connection::Ldap</p> </dd>
</dl> <h2>SESSION MANAGEMENT</h2>
<p>mtpolicyd implements session managemend to cache data across different checks for requests with the same instance id.</p>
<p>mtpolicy is able to generate a session for each mail passed to it and store it within the session cache. The attached session information will be available to all following plugins across child processes, virtual hosts and ports.</p>
<p>Plugins will use this session information to cache lookup etc. across multiple requests for the same mail. Postfix will send a query for each recipient and for each configured check_policy_service call.</p>
<p>To enable the SessionCache specify a &lt;SessionCache&gt; block within your configuration:</p>

<pre>  &lt;SessionCache&gt;
    module = &quot;Memcached&quot;
    expire = &quot;300&quot;
    lock_wait=50
    lock_max_retry=50
    lock_timeout=10
  &lt;/SessionCache&gt;
</pre>
<p>The example requires that a connection of type &quot;Memcached&quot; and the name &quot;memcached&quot; is configured within the connection pool. For details read Mail::MtPolicyd::SessionCache::Memcached.</p>
<p>As of version 2.00 it is possible to implement different session caches.</p>
<p>Currently there are 2 session cache modules:</p>
<dl> 
<dt>Mail::MtPolicyd::SessionCache::Memcached</dt> 
 
<dt>Mail::MtPolicyd::SessionCache::Redis</dt> 

</dl> <h2>PROCESSING OF REQUEST</h2>
<p>The policy daemon will process all plugins in the order they appear in the configuration file. It will stop as soon as a plugin returns an action and will return this action to the MTA.</p> <h2>SCORING</h2>
<p>Most plugins can be configured to not return an action if the performed check matched.</p>
<p>For example the RBL module could be set to passive mode and instead a score could be applied to the request:</p>

<pre>  &lt;Plugin spamhaus&gt;
    module = &quot;RBL&quot;
    mode = &quot;passive&quot;
    domain=&quot;zen.spamhaus.org&quot;
    score=5
  &lt;/Plugin&gt;
</pre>
<p>Check the documentation of the plugin for certain score/mode parameters. Plugin may provide more than one mode/score parameters if the do several checks.</p>
<p>Now if you configure more than one RBL check the score will add up. Later an action can be taken based on the score. The ScoreAction plugin will return an action based on the score and the AddScoreHeader plugin will prepend the score as a header to the mail:</p>

<pre>  &lt;Plugin ScoreReject&gt;
    module = &quot;ScoreAction&quot;
    threshold = 15
    action = &quot;reject sender ip %IP% is blocked (score=%SCORE%%SCORE_DETAIL%)&quot;
  &lt;/Plugin&gt;
  &lt;Plugin ScoreTag&gt;
    module = &quot;AddScoreHeader&quot;
    spam_score=5
  &lt;/Plugin&gt;
</pre> <h2>UPGRADING</h2> <h3>FROM 1.x to 2.x</h3>
<p>With mtpolicyd 2.x configuration of connections and session cache has been changed.</p>
<p><i>Database Connections</i></p>
<p>In mtpolicyd 2.00 the connections defined globaly in the configuration file have been replaced by a dynamic connection pool.</p>
<p>The global options db_* ldap_* and memcached_* have been removed.</p>
<p>Instead connections are registered within a connection pool.</p>
<p>You can define them using &lt;Connection&gt; blocks:</p>

<pre>  &lt;Connection myconn&gt;
    module = &quot;&lt;adapter&gt;&quot;
    # parameter = &quot;value&quot;
    # ...
  &lt;/Connection&gt;
</pre>
<p>In mtpolicyd 1.x:</p>

<pre>  db_dsn=DBI:mysql:mtpolicyd
  db_user=mtpolicyd
  db_password=secret
</pre>
<p>In mtpolicyd 2.x:</p>

<pre>  &lt;Connection db&gt;
     dsn = &quot;DBI:mysql:mtpolicyd&quot;
     user = &quot;mtpolicyd&quot;
     password = &quot;secret&quot;
  &lt;/Connection&gt;
</pre>
<p>All SQL modules will by default use the connection registered as &quot;db&quot;.</p>
<p>See modules in Mail::MtPolicyd::Connection::* for available connection adapters.</p>
<p><i>Session Cache</i></p>
<p>Starting with mtpolicyd 2.x it is possible to use other session caches then memcached.</p>
<p>The global session_* parameters have been removed.</p>
<p>Instead the session cache is defined by a &lt;SessionCache&gt; block:</p>

<pre>  &lt;SessionCache&gt;
    module = &quot;&lt;module&gt;&quot;
    # parameter = &quot;value&quot;
    # ...
  &lt;/SessionCache&gt;
</pre>
<p>A memcached session cache in mtpolicyd v1.x:</p>

<pre>  memcached_servers=&quot;127.0.0.1:11211&quot;
  session_lock_wait=50
  session_lock_max_retry=50
  session_lock_timeout=10
</pre>
<p>In mtpolicyd 2.x:</p>

<pre>  &lt;Connection memcached&gt;
    servers = &quot;127.0.0.1:11211&quot;
  &lt;/Connection&gt;
  &lt;SessionCache&gt;
    module = &quot;Memcached&quot;
    # defaults to connection &quot;memcached&quot;
    # memcached = &quot;memcached&quot;
    lock_wait = &quot;50&quot;
    lock_max_retry = &quot;50&quot;
    lock_timeout = &quot;10&quot;
  &lt;/SessionCache&gt;
</pre>
<p>If no &lt;SessionCache&gt; is defined it will default to the dummy session cache module &quot;None&quot;.</p>
<p>See modules in Mail::MtPolicyd::SessionCache::* for available session cache modules.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
