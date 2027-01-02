---
title: "pgagroal-cli(1)"
name: "pgagroal-cli"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgagroal-cli/"
description: "pgagroal-cli – Command line utility for pgagroal"
---

<p>pgagroal-cli - Command line utility for pgagroal</p> <h2>SYNOPSIS</h2>
<pre><code>pgagroal-cli [ -c CONFIG_FILE ] [ COMMAND ]</code></pre><h2>DESCRIPTION</h2>
<p>pgagroal-cli is a command line utility for pgagroal.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c,<b></b></b><i><b>--config</b></i><b><b> CONFIG_FILE</b></b></dt> 
<dd>Set the path to the pgagroal.conf file</dd> 
<dt><b>-h<b>,</b><b></b></b><i><b>--host</b></i><b><b> HOST</b></b></dt> 
<dd>Set the host name</dd> 
<dt><b>-p<b>,</b><b></b></b><i><b>--port</b></i><b><b> PORT</b></b></dt> 
<dd>Set the port number</dd> 
<dt><b>-U<b>,</b><b></b></b><i><b>--user</b></i><b><b> USERNAME</b></b></dt> 
<dd>Set the user name</dd> 
<dt><b>-P<b>,</b><b></b></b><i><b>--password</b></i><b><b> PASSWORD</b></b></dt> 
<dd>Set the password</dd> 
<dt><b>-L<b>,</b><b></b></b><i><b>--logfile</b></i><b><b> FILE</b></b></dt> 
<dd>Set the logfile</dd>
</dl><dl> 
<dt><b>-F, --format text|json|raw</b></dt> 
<dd>Set the output format</dd> 
<dt><b>-C, --compress none|gz|zstd|lz4|bz2</b></dt> 
<dd>Compress the wire protocol</dd> 
<dt><b>-E, --encrypt none|aes|aes256|aes192|aes128</b></dt> 
<dd>Encrypt the wire protocol</dd>
</dl><dl> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Output text string of result</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Display version information</dd>
</dl><dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display help</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>flush [mode] [database]</b></dt> 
<dd>Flush connections according to [mode]. Allowed modes are:</dd>
</dl> <ul> <li>'gracefully' (default) to flush all connections gracefully</li> <li>'idle' to flush only idle connections</li> <li>'all' to flush all connections. USE WITH CAUTION!</li>
</ul>
<p>If no [database] name is specified, applies to all databases.</p>
<dl> 
<dt><b>ping</b></dt> 
<dd>Verifies if pgagroal is up and running and checks connectivity to configured PostgreSQL servers. With JSON output, the response includes per-server Host, Port, Status, Primary, and <b>Behind</b> on standbys.</dd> 
<dt><b>enable [database]</b></dt> 
<dd>Enable the specified database, or all databases if not specified</dd> 
<dt><b>disable [database]</b></dt> 
<dd>Disable the specified database, or all databases if not specified</dd> 
<dt><b>shutdown [mode]</b></dt> 

</dl> <dl> 
<dt><b>Stops pgagroal pooler. The [mode] can be:</b></dt> 

</dl> <ul> <li>'gracefully' (default): waits for active connections to quit</li> <li>'immediate': forces connections to close and terminate</li> <li>'cancel': avoid a previously issued 'shutdown gracefully'</li>
</ul>
<dl> 
<dt><b>status [details]</b></dt> 
<dd>Status of pgagroal, with optional details. Per-server fields match <b>ping</b>. <b>details</b> adds limits and per-connection rows.</dd> 
<dt><b>switch-to &lt;server&gt;</b></dt> 
<dd>Switches to the specified primary server</dd> 
<dt><b>conf &lt;action&gt;</b></dt> 

</dl> <dl> 
<dt><b>Manages the configuration. &lt;action&gt; can be:</b></dt> 

</dl> <ul> <li>'reload': issue a configuration reload</li> <li>'ls': list the configuration files used</li> <li>'get': obtain information about a runtime configuration value Usage: conf get &lt;parameter_name&gt;</li> <li>'set': modify a configuration value Usage: conf set &lt;parameter_name&gt; &lt;parameter_value&gt;</li>
</ul>
<dl> 
<dt><b>clear &lt;what&gt;</b></dt> 
<dd>Resets either the Prometheus statistics or the specified server. &lt;what&gt; can be:</dd>
</dl> <ul> <li>'server' (default) followed by a server name</li> <li>a server name on its own</li> <li>'prometheus' to reset the Prometheus metrics</li>
</ul>
<h2>REPORTING BUGS</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_hba.conf(5), pgagroal_databases.conf(5), pgagroal_vault.conf(5), pgagroal(1), pgagroal-admin(1), pgagroal-vault(1)</p>
