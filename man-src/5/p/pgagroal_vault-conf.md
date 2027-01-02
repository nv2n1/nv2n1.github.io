---
title: "pgagroal_vault.conf(5)"
name: "pgagroal_vault-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgagroal_vault-conf/"
description: "pgagroal_vault.conf – Main configuration file for pgagroal-vault"
---

<p>pgagroal_vault.conf - Main configuration file for pgagroal-vault</p> <h2>DESCRIPTION</h2>
<p>pgagroal_vault.conf is the main configuration file for pgagroal-vault.</p>
<p>The file is split into different sections specified by the <b>[</b> and <b>]</b> characters. The main section is called <b>[pgagroal-vault]</b>.</p>
<p>Other sections (generally called the <b>main</b> section) specifies the <b>pgagroal</b> remote management configuration.</p>
<p>All properties are in the format <b>key = value</b>.</p>
<p>The characters <b>#</b> and <b>;</b> can be used for comments; must be the first character on the line. The <b>Bool</b> data type supports the following values: <b>on</b>, <b>1</b>, <b>true</b>, <b>off</b>, <b>0</b> and <b>false</b>.</p> <h2>OPTIONS</h2>
<p>The options for the pgagroal-vault section are</p> <dl> 
<dt><b>host</b></dt> 
<dd>The bind address for pgagroal-vault. Mandatory</dd> 
<dt><b>port</b></dt> 
<dd>The bind port for pgagroal-vault. Mandatory</dd> 
<dt><b>metrics</b></dt> 
<dd>The metrics port. Default is 0 (disabled)</dd> 
<dt><b>metrics_cache_max_age</b></dt> 
<dd>The amount of time to keep a Prometheus (metrics) response in cache. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 0 (disabled)</dd> 
<dt><b>metrics_cache_max_size</b></dt> 
<dd>The maximum amount of data to keep in cache when serving Prometheus responses. Changes require restart. This parameter determines the size of memory allocated for the cache even if <b>metrics_cache_max_age</b> or <b>metrics</b> are disabled. Its value, however, is taken into account only if <b>metrics_cache_max_age</b> is set to a non-zero value. Supports suffixes: <b>B</b> (bytes), the default if omitted, <b>K</b> or <b>KB</b> (kilobytes), <b>M</b> or <b>MB</b> (megabytes), <b>G</b> or <b>GB</b> (gigabytes). Default is 256k</dd> 
<dt><b>log_type</b></dt> 
<dd>The logging type (console, file, syslog). Default is console</dd> 
<dt><b>log_level</b></dt> 
<dd>The logging level, any of the (case insensitive) strings <b>FATAL</b>, <b>ERROR</b>, <b>WARN</b>, <b>INFO</b> and <b>DEBUG</b> (that can be more specific as <b>DEBUG1</b> thru <b>DEBUG5</b>). Debug level greater than 5 will be set to <b>DEBUG5</b>. Not recognized values will make the <b>log_level</b> be <b>INFO</b>. Default is info</dd> 
<dt><b>log_path</b></dt> 
<dd>The log file location. Default is pgagroal-vault.log. Can be a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) compatible string</dd> 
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
<dt><b>authentication_timeout</b></dt> 
<dd>The amount of time the process will wait for valid credentials. If this value is specified without units, it is taken as seconds. It supports the following units as suffixes: 'S' for seconds (default), 'M' for minutes, 'H' for hours, 'D' for days, and 'W' for weeks. Default is 5</dd> 
<dt><b>hugepage</b></dt> 
<dd>Huge page support. Default is try</dd> 
<dt><b>tls</b></dt> 
<dd>Enable Transport Layer Security (TLS). Default is false. Changes require restart in the server section.</dd> 
<dt><b>tls_cert_file</b></dt> 
<dd>Certificate file for TLS. Changes require restart in the server section.</dd> 
<dt><b>tls_key_file</b></dt> 
<dd>Private key file for TLS. Changes require restart in the server section.</dd> 
<dt><b>tls_ca_file</b></dt> 
<dd>Certificate Authority (CA) file for TLS. Changes require restart in the server section.</dd> 
<dt><b>tls_cert_auth_mode</b></dt> 
<dd>Certificate authentication mode when tls_ca_file is set. <b>verify-ca</b> verifies only the CA signature. <b>verify-full</b> additionally verifies that the certificate's CN or SAN matches the username. Default is verify-ca</dd>
</dl><p>The options for the main section are</p> <dl> 
<dt><b>host</b></dt> 
<dd>The address of the pgagroal instance running the management server. Mandatory</dd> 
<dt><b>port</b></dt> 
<dd>The management port of pgagroal. Mandatory</dd> 
<dt><b>user</b></dt> 
<dd>The admin user of the pgagroal remote management service. Mandatory</dd>
</dl><h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_hba.conf(5), pgagroal_databases.conf(5), pgagroal(1), pgagroal-cli(1), pgagroal-admin(1), pgagroal-vault(1)</p>
