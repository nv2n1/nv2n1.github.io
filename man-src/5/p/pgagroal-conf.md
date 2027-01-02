---
title: "pgagroal.conf(5)"
name: "pgagroal-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgagroal-conf/"
description: "pgagroal.conf – Main configuration file for pgagroal"
---

<p>pgagroal.conf - Main configuration file for pgagroal</p> <h2>DESCRIPTION</h2>
<p>pgagroal.conf is the main configuration file for pgagroal.</p>
<p>The file is split into different sections specified by the <b>[</b> and <b>]</b> characters. The main section is called <b>[pgagroal]</b>.</p>
<p>Other sections specifies the PostgreSQL server configuration.</p>
<p>All properties are in the format <b>key = value</b>.</p>
<p>The characters <b>#</b> and <b>;</b> can be used for comments; must be the first character on the line. The <b>Bool</b> data type supports the following values: <b>on</b>, <b>1</b>, <b>true</b>, <b>off</b>, <b>0</b> and <b>false</b>.</p> <h2>OPTIONS</h2>
<p>The options for the main section are</p> <dl> 
<dt><b>host</b></dt> 
<dd>The bind address for pgagroal. Mandatory</dd> 
<dt><b>port</b></dt> 
<dd>The bind port for pgagroal. Mandatory</dd> 
<dt><b>unix_socket_dir</b></dt> 
<dd>The Unix Domain Socket location. Mandatory</dd> 
<dt><b>metrics</b></dt> 
<dd>The metrics port. Default is 0 (disabled)</dd> 
<dt><b>metrics_cache_max_age</b></dt> 
<dd>The amount of time to keep a Prometheus (metrics) response in cache. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 0 (disabled)</dd> 
<dt><b>metrics_cache_max_size</b></dt> 
<dd>The maximum amount of data to keep in cache when serving Prometheus responses. Changes require restart. This parameter determines the size of memory allocated for the cache even if <b>metrics_cache_max_age</b> or <b>metrics</b> are disabled. Its value, however, is taken into account only if <b>metrics_cache_max_age</b> is set to a non-zero value. Supports suffixes: <b>B</b> (bytes), the default if omitted, <b>K</b> or <b>KB</b> (kilobytes), <b>M</b> or <b>MB</b> (megabytes), <b>G</b> or <b>GB</b> (gigabytes). Default is 256k</dd> 
<dt><b>management</b></dt> 
<dd>The remote management port. Default is 0 (disabled)</dd> 
<dt><b>log_type</b></dt> 
<dd>The logging type (console, file, syslog). Default is console</dd> 
<dt><b>log_level</b></dt> 
<dd>The logging level, any of the (case insensitive) strings <b>FATAL</b>, <b>ERROR</b>, <b>WARN</b>, <b>INFO</b> and <b>DEBUG</b> (that can be more specific as <b>DEBUG1</b> thru <b>DEBUG5</b>). Debug level greater than 5 will be set to <b>DEBUG5</b>. Not recognized values will make the <b>log_level</b> be <b>INFO</b>. Default is info</dd> 
<dt><b>log_path</b></dt> 
<dd>The log file location. Default is pgagroal.log. Can be a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) compatible string</dd> 
<dt><b>log_rotation_age</b></dt> 
<dd>The amount of time after which log file rotation is triggered. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 0 (disabled)</dd> 
<dt><b>log_rotation_size</b></dt> 
<dd>The size of the log file that will trigger a log rotation. Supports suffixes: <b>B</b> (bytes), the default if omitted, <b>K</b> or <b>KB</b> (kilobytes), <b>M</b> or <b>MB</b> (megabytes), <b>G</b> or <b>GB</b> (gigabytes). A value of <b>0</b> (with or without suffix) disables. Default is 0</dd> 
<dt><b>log_line_prefix</b></dt> 
<dd>A <a href="/docs/linux/man/3-strftime/">strftime</a>(3) compatible string to use as prefix for every log line. Must be quoted if contains spaces. Default is <b>%Y-%m-%d %H:%M:%S</b></dd> 
<dt><b>log_mode</b></dt> 
<dd>Append to or create the log file (append, create). Default is append</dd> 
<dt><b>log_connections</b></dt> 
<dd>Log connects. Default is off</dd> 
<dt><b>log_disconnections</b></dt> 
<dd>Log disconnects. Default is off</dd> 
<dt><b>blocking_timeout</b></dt> 
<dd>The amount of time the process will be blocking for a connection. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. (disable = 0) Default is 30</dd> 
<dt><b>idle_timeout</b></dt> 
<dd>The amount of time a connection is kept alive. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 0 (disabled)</dd> 
<dt><b>rotate_frontend_password_timeout</b></dt> 
<dd>The amount of time after which the passwords of frontend users are updated periodically. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 0 (disabled)</dd> 
<dt><b>rotate_frontend_password_length</b></dt> 
<dd>The length of randomized frontend passwords. Default is 8</dd> 
<dt><b>max_connection_age</b></dt> 
<dd>The maximum amount of time that a connection will live. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 0 (disabled)</dd> 
<dt><b>validation</b></dt> 
<dd>Should connection validation be performed. Valid options: off, foreground and background. Default is off</dd> 
<dt><b>background_interval</b></dt> 
<dd>The interval between background validation scans. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 300</dd> 
<dt><b>max_retries</b></dt> 
<dd>The maximum number of iterations to obtain a connection. Default is 5</dd> 
<dt><b>max_connections</b></dt> 
<dd>The maximum number of connections (max 10000). Default is 100</dd> 
<dt><b>allow_unknown_users</b></dt> 
<dd>Allow unknown users to connect. Default is true</dd> 
<dt><b>authentication_timeout</b></dt> 
<dd>The amount of time the process will wait for valid credentials. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 5</dd> 
<dt><b>pipeline</b></dt> 
<dd>The pipeline type. Valid options are auto, performance, session and transaction. Default is auto</dd> 
<dt><b>auth_query</b></dt> 
<dd>Enable authentication query. Default is false</dd> 
<dt><b>failover</b></dt> 
<dd>Enable failover support. Default is false</dd> 
<dt><b>failover_script</b></dt> 
<dd>The failover script</dd> 
<dt><b>tls</b></dt> 
<dd>Enable Transport Layer Security (TLS). Default is false. Changes require restart in the server section.</dd> 
<dt><b>tls_cert_file</b></dt> 
<dd>Certificate file for TLS. Changes require restart in the server section.</dd> 
<dt><b>tls_key_file</b></dt> 
<dd>Private key file for TLS. Changes require restart in the server section.</dd> 
<dt><b>tls_ca_file</b></dt> 
<dd>Certificate Authority (CA) file for TLS. Changes require restart in the server section.</dd> 
<dt><b>metrics_cert_file</b></dt> 
<dd>Certificate file for TLS for Prometheus metrics</dd> 
<dt><b>metrics_key_file</b></dt> 
<dd>Private key file for TLS for Prometheus metrics</dd> 
<dt><b>metrics_ca_file</b></dt> 
<dd>Certificate Authority (CA) file for TLS for Prometheus metrics</dd> 
<dt><b>ev_backend</b></dt> 
<dd>The event handling backend to use. Valid options are auto, io_uring, epoll, and kqueue. Default is auto</dd> 
<dt><b>keep_alive</b></dt> 
<dd>Have SO_KEEPALIVE on sockets. Default is on</dd> 
<dt><b>nodelay</b></dt> 
<dd>Have TCP_NODELAY on sockets. Default is on</dd> 
<dt><b>backlog</b></dt> 
<dd>The backlog for listen(). Minimum 16. Default is max_connections / 4</dd> 
<dt><b>hugepage</b></dt> 
<dd>Huge page support. Default is try</dd> 
<dt><b>tracker</b></dt> 
<dd>Track connection lifecycle. Default is off</dd> 
<dt><b>track_prepared_statements</b></dt> 
<dd>Track prepared statements (transaction pooling). Default is off</dd> 
<dt><b>pidfile</b></dt> 
<dd>Path to the PID file. If omitted, automatically set to <b>unix_socket_dir/pgagroal.port.pid</b></dd> 
<dt><b>update_process_title</b></dt> 
<dd>The behavior for updating the operating system process title, mainly related to connection processes. Allowed settings are: <b>never</b> (or <b>off</b>), does not update the process title; <b>strict</b> to set the process title without overriding the existing initial process title length; <b>minimal</b> to set the process title to <b>username/database</b>; <b>verbose</b> (or <b>full</b>) to set the process title to <b>user@host:port/database</b>. Please note that <b>strict</b> and <b>minimal</b> are honored only on those systems that do not provide a native way to set the process title (e.g., Linux). On other systems, there is no difference between <b>strict</b> and <b>minimal</b> and the assumed behaviour is <b>minimal</b> even if <b>strict</b> is used. <b>never</b> and <b>verbose</b> are always honored, on every system. On Linux systems the process title is always trimmed to 255 characters, while on system that provide a natve way to set the process title it can be longer</dd>
</dl><p>Danger zone</p> <dl> 
<dt><b>disconnect_client</b></dt> 
<dd>Disconnect clients that have been idle for more than the specified seconds. This setting DOES NOT take long running transactions into account. Default is 0</dd> 
<dt><b>disconnect_client_force</b></dt> 
<dd>Disconnect clients that have been active for more than the specified seconds. This setting DOES NOT take long running transactions into account. Default is off</dd>
</dl><p>The options for the PostgreSQL section are</p> <dl> 
<dt><b>host</b></dt> 
<dd>The address of the PostgreSQL instance. Mandatory</dd> 
<dt><b>port</b></dt> 
<dd>The port of the PostgreSQL instance. Mandatory</dd> 
<dt><b>primary</b></dt> 
<dd>Identify the instance as the primary instance (hint)</dd> 
<dt><b>tls</b></dt> 
<dd>Enable Transport Layer Security (TLS) support (Experimental - no pooling). Default is off</dd>
</dl><h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal_hba.conf(5), pgagroal_databases.conf(5), pgagroal_vault.conf(5), pgagroal(1), pgagroal-cli(1), pgagroal-admin(1), pgagroal-vault(1)</p>
