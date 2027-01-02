---
title: "gdnsd(8)"
name: "gdnsd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd/"
description: "gdnsd – An authoritative DNS daemon"
---

<p>gdnsd – An authoritative DNS daemon</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: gdnsd [-c /etc/gdnsd] [-D] [-l] [-S] [-R | -i] &lt;action&gt;
    -c - Configuration directory (default /etc/gdnsd)
    -D - Enable verbose debug output
    -l - Send logs to syslog rather than stderr
    -S - Force 'zones_strict_data = true' for this invocation
    -R - Attempt downtimeless replacement of another instance
    -i - Idempotent mode for start/daemonize: exit 0 if already running
         (-R and -i cannot be used together)
  Actions:
    checkconf - Checks validity of config and zone files
    start - Start as a regular foreground process
    daemonize - Start as a background daemon (implies -l)</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd</b> is very fast, light, and pluggable authoritative DNS daemon.</p> <h2>BASIC CONFIGURATION</h2>
<p>The primary configuration file is the file named <i>config</i> in the configuration directory.</p>
<p>Note that the configuration file does not have to exist for successful startup. Without a configuration file, gdnsd will load all of the zones in the zones directory (default &quot;/etc/gdnsd/zones/&quot;) and listen on port 53 of 0.0.0.0 and &quot;::&quot; using default settings.</p> <h2>COMMANDLINE OPTION FLAGS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Set the configuration directory, defaults to <i>/etc/gdnsd</i>. The zones directory is the <i>zones/</i> subdirectory of the configuration directory.</dd> 
<dt><b>-D</b></dt> 
<dd>Enables additional debug-level log output as appropriate.</dd> 
<dt><b>-l</b></dt> 
<dd>Sends log output to syslog rather than the default stderr. This is implicitly turned on by the &quot;daemonize&quot; action, and is recommended when running as a systemd service as well, to capture priority information.</dd> 
<dt><b>-S</b></dt> 
<dd>Forces the &quot;zones_strict_data&quot; configuration option to true for this invocation, regardless of the setting in the config file. This is mostly useful for validation during the &quot;checkconf&quot; option.</dd> 
<dt><b>-R</b></dt> 
<dd>Replace mode for &quot;start&quot; and &quot;daemonize&quot;: <p>Normally, if another server instance has the server control socket locked, a &quot;start&quot; or &quot;daemonize&quot; attempt will fail. With this flag set, the new server will connect to the old over its control socket and attempt a downtime-less, graceful takeover of operations. This allows for both code and configuration changes to happen without losing requests in most cases and is in general fairly seamless. See the <b>gdnsdctl</b>(8) documentation for &quot;replace&quot; for more information, as that is the preferred interface to this functionality.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Idempotent mode for &quot;start&quot; and &quot;daemonize&quot;: <p>Normally, if another server instance has the server control socket locked, a &quot;start&quot; or &quot;daemonize&quot; attempt will fail. With this flag set, if another instance is already running, this instance will report success and exit with status zero immediately.</p> </dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>checkconf</b></dt> 
<dd>Checks the validity of the configuration file and zonefiles, setting the exit status appropriately (0 for success). The same code executes implicitly during startup; checkconf just exits at the last point before real runtime actions need to be taken, such as acquiring sockets.</dd> 
<dt><b>start</b></dt> 
<dd>Starts gdnsd as a runtime DNS server foreground process, emitting log output to stderr.</dd> 
<dt><b>daemonize</b></dt> 
<dd>Starts gdnsd as a detached background daemonize process in a new session, parented to PID 1 (init), emitting log output to directly to syslog. The initial foreground process will emit no terminal output on success, but will wait for the background daemon to complete startup operations successfully before exiting with status zero (or not, in which case it will exit non-zero and emit some kind of failure output to either stderr or syslog).</dd>
</dl>
<p>Any other commandline option will be treated as invalid, which will result in displaying a short help text to <i>STDERR</i> and exiting with a non-zero exit status. This includes things like the ubiquitous <b>--help</b> and <b>--version</b>.</p> <h2>PRIVILEGES</h2>
<p>This service pays no attention to, nor does it attempt to check or modify, anything about the runtime security environment or privilege set, or whether or not it happens to be running as &quot;root&quot;, or attempt any actions that would commonly require &quot;root&quot; privileges, such as altering its own memlock rlimits or raising its own process priority. The lone exception is that the code blindly assumes that binding its DNS listening ports, which default to being in the privileged range, will Just Work.</p>
<p>It expects all such things to be managed managed by external mechanisms: either a systemd-like init system which can do it all declaratively, or a combination of tooling in an initscript for a traditional init system to take care of the necessary privileged settings and/or security-jailing / ACLs, etc,</p> <h2>SYSTEMD COMPATIBILITY</h2>
<p>When run as a systemd service, &quot;start&quot; should be used rather than &quot;daemonize&quot;, the &quot;-l&quot; flag should be used, and the type should be set to &quot;Type=notify&quot; with &quot;NotifyAccess=all&quot;. The latter bits will cause systemd to set $NOTIFY_SOCKET for the daemon, and the daemon in turn will use this to send a readiness notification when it's done with initial startup tasks and ready to service requests. &quot;gdnsdctl -l stop&quot; should be used for the &quot;ExecStop=&quot; command.</p>
<p>The source tree contains an example systemd unit file with reasonable defaults for a production deployment.</p> <h2>ZONE FILES - RFC1035</h2>
<p>The directory for standard RFC1035 zone files (the default zone data backend) is the subdirectory named <i>zones/</i> in the configuration directory, so the default would be <i>/etc/gdnsd/zones/</i>.</p>
<p>RFC1035 zone files are the traditional zone file format that one typically uses with e.g. BIND. For more information on the internal format and processing of these files, see <b>gdnsd.zonefile</b>(5). This section is about how the directory itself is managed.</p>
<p>All files in the zones directory are considered zone files. In general there should be exactly one file per zone, and the filename should match the zone name. Filenames beginning with &quot;.&quot; are ignored. All zone file must be regular files (as opposed to directories, symlinks, sockets, etc).</p>
<p>In order to better support the special case of RFC 2137 -style classless in-addr.arpa delegation zones (which contain forward slashes), any &quot;@&quot; symbol in the filename will be translated to a forward slash (&quot;/&quot;) when transforming a filename into its corresponding zone name.</p>
<p>For similar reasons, if your server is intended to serve the root of the DNS, the filename for the root zone should be the special filename <i>ROOT_ZONE</i>, rather than the impossible literal filename <i>.</i>. Because authoritative servers cannot serve two domains which have a parent&lt;-&gt;child relationship correctly, a root server cannot serve any other zone, so this would be the sole zonefile.</p>
<p>The standard DNS zone file escape sequences are recognized within the filenames (e.g. &quot;\.&quot; for a dot within a label, or &quot;\NNN&quot; where NNN is a decimal integer in the range 0 - 255), if for some reason you need a strange character in your zone name.</p>
<p>Trailing dots on zonefile names are ignored; e.g. <i>example.com</i> and <i>example.com.</i> are functionally equivalent.</p>
<p>Duplicate zones (e.g. having both of the above representations of &quot;example.com&quot; present in the zones directory, and/or adding a different case-mapping such as <i>EXample.Com</i>) are illegal.</p>
<p>Subzones (e.g. having zonefiles for both &quot;example.com&quot; and &quot;subz.example.com&quot;) are also illegal.</p> <h2>ZONE FILES - RELOADING</h2>
<p>&quot;gdnsdctl reload-zones&quot; triggers re-loading all zone data. The reload operation is done in a separate thread from the main server and doesn't interrupt DNS request flow.</p>
<p>&quot;gdnsdctl&quot; will wait for the server to complete the load operation and report back the success or failure of the reload transaction via stdout and its process exit status.</p>
<p>If any failure occurs during the reload operation, the entire reload transaction is discarded with no effect on the previous runtime data still in use to answer ongoing queries.</p> <h2>DIRECTORIES</h2>
<p>Important directory paths for the core daemon code:</p>
<dl> 
<dt><i>/etc/gdnsd</i></dt> 
<dd>Default configuration directory, unless overridden via &quot;-c&quot;. The primary configuration file is always the file <i>config</i> in the configuration directory.</dd> 
<dt><i>/run/gdnsd</i></dt> 
<dd>Default run_dir. This is where the daemon's control socket and lock files are created. See the entry for &quot;run_dir&quot; in the <b>gdnsd.config</b>(5) manpage for more information about this directory.</dd> 
<dt><i>/var/lib/gdnsd</i></dt> 
<dd>Default state_dir. The <i>admin_state</i> file is read from this directory for administrative state-overrides on monitored resources, see below in the FILES section. See the entry for &quot;state_dir&quot; in the <b>gdnsd.config</b>(5) manpage for more information about this directory.</dd> 
<dt><i>/usr/libexec/gdnsd</i></dt> 
<dd>This is the default path for daemon-private executables that users should not run. The only current case is <i>gdnsd_extmon_helper</i> for the extmon plugin and the path for this can be overridden in that plugin's configuration, documented in <b>gdnsd-plugin-extmon</b>(8).</dd>
</dl> <h2>ADMIN STATE FILE - <i>/var/lib/gdnsd/admin_state</i></h2>
<p>This file is the input for administrative state overrides affecting plugin resolution decisions. The intent of this file is to allow explicit, human administrative decisions to temporarily override the states affecting plugin decision-making on issues of failover and/or geographic distribution. A non-existent file is treated the same as an empty file. The file is watched at runtime for changes, and any overridden state found is applied quickly. The file is expected to persist reboots and daemon restarts in order to preserve the administrator's intent through these events.</p>
<p>A basic understanding of how both monitoring and resolution plugins in gdnsd work is assumed (see <b>gdnsd.config</b>(5)). This file is parsed as a vscf hash data structure (again, see <b>gdnsd.config</b>(5) for deeper details of that format). The keys are the names of monitored or virtual resources, and the values are forced state values (optionally with monitored-TTL values as well). Keys can also be wildcards using the shell glob syntax which affect multiple resources.</p>
<p>For normal monitored resources, the typical form of a key would be &quot;THING/service_type&quot;, where &quot;THING&quot; is the monitored address or CNAME value and &quot;service_type&quot; is the service_type configured to monitor that address or CNAME value by one or more resolver plugins. The value portion takes the form of &quot;STATE[/TTL]&quot;, where &quot;STATE&quot; is &quot;UP&quot; or &quot;DOWN&quot; and the TTL portion is an optional override of the monitored TTL.</p>
<p>The order of the lines in the file is important; they are processed and applied in-order such that later lines can override the actions of earlier lines. This is especially handy for making exceptions to glob-matches.</p>
<p>Example:</p>

<pre>    /var/lib/gdnsd/admin_state:
        2001:db8::2:123/my_http_check =&gt; DOWN # down a specific res+stype
        foo.example.com./extmon_ping =&gt; UP # up a specific res+stype
        192.0.2.1/* =&gt; DOWN # down all service_types for this address
        */xmpp =&gt; UP/30 # up all resources monitored by xmpp w/ TTL 30 ...
        192.0.2.2/xmpp =&gt; DOWN # ... except this one
</pre>
<p>Some resolution plugins can also register virtual resources (which are not monitored by any &quot;service_type&quot;) solely for the purpose of administrative override of decision-making. Currently the geoip and metafo plugins do this for their &quot;datacenters&quot;, and the keys they create take the form of &quot;plugin_name/resname/dcname&quot; to force a datacenter's state at the per-resource level. The geoip plugin also supports keys of the form &quot;plugin_name/mapname/dcname&quot; to force a datacenter's state at the per-map level. These forcings override the aggregate state passed up to geoip/metafo from per-datacenter plugins (e.g. multifo or weighted monitoring several addresses in a datacenter), and in the geoip case the more-specific per-resource forced state will override any per-map forced state.</p>
<p>Example:</p>

<pre>    /var/lib/gdnsd/admin_state:
        geoip/map3/dc-us =&gt; DOWN # down dc-us in geoip map3
        */dc-jp =&gt; DOWN # down all datacenters named dc-jp for geoip and metafo
        metafo/res_www/dc-jp =&gt; UP # exception to above
</pre>
<p>All of the available monitored and virtual keys that can be matched in this file, as well as their current monitored and/or forced states, are visible in the output of &quot;gdnsdctl states&quot; in JSON format.</p> <h2>SIGNALS</h2>
<p>Any signal not explicitly mentioned is not explicitly handled. That is to say, they will have their default actions, which often include aborting execution.</p>
<dl> 
<dt><b>SIGTERM</b>, <b>SIGINT</b></dt> 
<dd>Causes the daemon to exit gracefully with accompanying log output. The exit status will reflect the terminating signal appropriately.</dd> 
<dt><b>SIGPIPE</b></dt> 
<dd>Ignored.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>If started via &quot;daemonize&quot;, &quot;SIGHUP&quot; is explicitly ignored by the background daemon, but not by the temporary foreground process during initialization. When started via &quot;start&quot;, &quot;SIGHUP&quot; handling is left at defaults, which will normally result in unclean process termination on reception.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>This signal is &quot;handled&quot; by the main daemon for compatibility reasons, as previous versions used it to request asynchronous zone data reloads. It merely logs an error now which notes the new &quot;gdnsdctl&quot; mechanism, and has no real effect. This compatibility handling may be removed in a future major version update.</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Used internally as an inter-thread signal, no documented use from the outside. Do not send this signal to any thread of the daemon.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>An exit status of zero indicates success, anything else indicates failure.</p>
<p>For &quot;daemonize&quot;, the exit status of the initial foreground process will indicate whether the background daemon launched successfully.</p>
<p>For &quot;start&quot;, the initial foreground process <b>is</b> the daemon, and exit status will reflect the terminating signal appropriately even in a clean shutdown case, or be zero if cleanly shut down by non-signal mechanisms.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
