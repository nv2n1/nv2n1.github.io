---
title: "pagekite(1)"
name: "pagekite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pagekite/"
description: "pagekite – Make localhost servers publicly visible"
---

<p>pagekite – Make localhost servers publicly visible</p>
 <h2>SYNOPSIS</h2>
<pre><code>pagekite [--options] [service] kite-name [+flags]</code></pre><h2>DESCRIPTION</h2>
<p>PageKite is a system for exposing <i>localhost</i> servers to the public Internet. It is most commonly used to make local web servers or SSH servers publicly visible, although almost any TCP-based protocol can work if the client knows how to use an HTTP proxy.</p>
<p>PageKite uses a combination of tunnels and reverse proxies to compensate for the fact that <i>localhost</i> usually does not have a public IP address and is often subject to adverse network conditions, including aggressive firewalls and multiple layers of NAT.</p>
<p>This program implements both ends of the tunnel: the local &quot;back-end&quot; and the remote &quot;front-end&quot; reverse-proxy relay. For convenience, <b>pagekite</b> also includes a basic HTTP server for quickly exposing files and directories to the World Wide Web for casual sharing and collaboration.</p>
 <h2>BASIC USAGE</h2>
<pre>Basic usage, gives <i>http://localhost:80/</i> a public name:
$ pagekite NAME.pagekite.me
To expose specific folders, files or use alternate local ports:
$ pagekite /a/path/ NAME.pagekite.me +indexes  # built-in HTTPD
$ pagekite *.html   NAME.pagekite.me           # built-in HTTPD
$ pagekite 3000     NAME.pagekite.me           # HTTPD on 3000
To expose multiple local servers (SSH and HTTP):
$ pagekite ssh://NAME.pagekite.me AND 3000 NAME.pagekite.me</pre>

 <h2>SERVICES AND KITES</h2>
<p>The most comman usage of <b>pagekite</b> is as a back-end, where it is used to expose local services to the outside world.</p>
<p>Examples of services are: a local HTTP server, a local SSH server, a folder or a file.</p>
<p>A service is exposed by describing it on the command line, along with the desired public kite name. If a kite name is requested which does not already exist in the configuration file and program is run interactively, the user will be prompted and given the option of signing up and/or creating a new kite using the <b>pagekite.net</b> service.</p>
<p>Multiple services and kites can be specified on a single command-line, separated by the word 'AND' (note capital letters are required). This may cause problems if you have many files and folders by that name, but that should be relatively rare. :-)</p>
 <h2>KITE CONFIGURATION</h2>
<p>The options <b>--list</b>, <b>--add</b>, <b>--disable</b> and <b>--remove</b> can be used to manipulate the kites and service definitions in your configuration file, if you prefer not to edit it by hand. Examples:</p>

<pre>Adding new kites
$ pagekite --add /a/path/ NAME.pagekite.me +indexes
$ pagekite --add 80 OTHER-NAME.pagekite.me
To display the current configuration
$ pagekite --list
Disable or delete kites (--add re-enables)
$ pagekite --disable OTHER-NAME.pagekite.me
$ pagekite --remove NAME.pagekite.me</pre>

 <h2>FLAGS</h2>
<p>Flags are used to tune the behavior of a particular kite, for example by enabling access controls or specific features of the built-in HTTP server.</p>
 <h3>Common flags</h3>
<dl> 
<dt><b>+ip</b>/<i>1.2.3.4</i> </dt> 
<dd>Enable connections only from this IP address.</dd> 
<dt><b>+ip</b>/<i>1.2.3</i> </dt> 
<dd>Enable connections only from this /24 netblock.  </dd>
</dl> <h3>HTTP protocol flags</h3>
<dl> 
<dt><b>+password</b>/<i>name</i>=<i>pass</i></dt> 
<dd>Require a username and password (HTTP Basic Authentication)  </dd> 
<dt><b>+rewritehost</b> </dt> 
<dd>Rewrite the incoming Host: header.</dd> 
<dt><b>+rewritehost</b>=<i>N</i> </dt> 
<dd>Replace Host: header value with N.</dd> 
<dt><b>+rawheaders</b> </dt> 
<dd>Do not rewrite (or add) any HTTP headers at all.</dd> 
<dt><b>+proxyproto</b> </dt> 
<dd>Use HAProxy's PROXY Protocol (v1) to relay IPs etc.</dd> 
<dt><b>+insecure</b> </dt> 
<dd>Allow access to phpMyAdmin, /admin, etc. (per kite).  </dd>
</dl> <h3>Built-in HTTPD flags</h3>
<dl> 
<dt><b>+indexes </b></dt> 
<dd>Enable directory indexes.</dd> 
<dt><b>+indexes</b>=<i>all</i> </dt> 
<dd>Enable directory indexes including hidden (dot-) files.</dd> 
<dt><b>+hide </b></dt> 
<dd>Obfuscate URLs of shared files.</dd> 
<dt><b>+uploads </b></dt> 
<dd>Accept file uploads.</dd> 
<dt><b>+uploads</b>=<i>RE</i> </dt> 
<dd>Accept uploads to paths matching regexp RE.</dd> 
<dt><b>+ul_filenames</b>=<i>P</i>Upload naming policy. P = overwrite, keep or rename</dt> 
 
<dt><b>+cgi</b>=<i>list</i></dt> 
<dd>A list of extensions, for which files should be treated as CGI scripts (example: <i>+cgi=cgi,pl,sh</i>).  </dd> 
<dt><b>+photobackup</b>=<i>password</i></dt> 
<dd>Enable built-in PhotoBackup server with the given password. See https://photobackup.github.io/ for details.  </dd>
</dl> <h2>OPTIONS</h2>
<p>The full power of <b>pagekite</b> lies in the numerous options which can be specified on the command line or in a configuration file (see below).</p>
<p>Note that many options, especially the service and domain definitions, are additive and if given multiple options the program will attempt to obey them all. Options are processed in order and if they are not additive then the last option will override all preceding ones.</p>
<p>Although <b>pagekite</b> accepts a great many options, most of the time the program defaults will Just Work.</p>
 <h3>Common options</h3>
<dl> 
<dt><b>--clean </b></dt> 
<dd>Skip loading the default configuration file.</dd> 
<dt><b>--signup </b></dt> 
<dd>Interactively sign up for pagekite.net service.</dd> 
<dt><b>--defaults </b></dt> 
<dd>Set defaults for use with pagekite.net service.</dd> 
<dt><b>--whitelabel=D </b></dt> 
<dd>Set defaults for pagekite.net white-labels.</dd> 
<dt><b>--whitelabels=D</b></dt> 
<dd>Set defaults for pagekite.net white-labels (with TLS).</dd> 
<dt><b>--nocrashreport</b></dt> 
<dd>Don't send anonymous crash reports to pagekite.net.  </dd>
</dl> <h3>Back-end options</h3>
<dl> 
<dt><b>--shell </b></dt> 
<dd>Run PageKite in an interactive shell.</dd> 
<dt><b>--nullui </b></dt> 
<dd>Silent UI for scripting. Assumes Yes on all questions.  </dd> 
<dt><b>--list </b></dt> 
<dd>List all configured kites.</dd> 
<dt><b>--add </b></dt> 
<dd>Add (or enable) the following kites, save config.</dd> 
<dt><b>--remove </b></dt> 
<dd>Remove the following kites, save config.</dd> 
<dt><b>--disable </b></dt> 
<dd>Disable the following kites, save config.</dd> 
<dt><b>--only </b></dt> 
<dd>Disable all but the following kites, save config.  </dd> 
<dt><b>--insecure </b></dt> 
<dd>Allow access to phpMyAdmin, /admin, etc. (global).  </dd> 
<dt><b>--local</b>=<i>ports</i> </dt> 
<dd>Configure for local serving only (no remote front-end).</dd> 
<dt><b>--watch</b>=<i>N</i> </dt> 
<dd>Display proxied data (higher N = more verbosity).  </dd> 
<dt><b>--noproxy </b></dt> 
<dd>Ignore system (or config file) proxy settings.  </dd> 
<dt><b>--proxy</b>=<i>type</i>:<i>server</i>:<i>port</i>, <b>--socksify</b>=<i>server</i>:<i>port</i>, <b>--torify</b>=<i>server</i>:<i>port</i></dt> 
<dd>Connect to the front-ends using SSL, an HTTP proxy, a SOCKS proxy, or the Tor anonymity network. The type can be any of 'ssl', 'http' or 'socks5'. The server name can either be a plain hostname, user@hostname or user:password@hostname. For SSL connections the user part may be a path to a client cert PEM file. If multiple proxies are defined, they will be chained one after another.  </dd> 
<dt><b>--service_on</b>=<i>proto</i>:<i>kitename</i>:<i>host</i>:<i>port</i>:<i>secret</i></dt> 
<dd>Explicit configuration for a service kite. Generally kites are created on the command-line using the service short-hand described above, but this syntax is used in the config file. The kitename `unknown`, if allowed by the front-end, represents a backend of last resort for requests with no other match.  </dd> 
<dt><b>--authdomain</b>=<i>DNS-suffix</i>, <b>--authdomain</b>=<i>/path/to/app</i>, <b>--authdomain</b>=<i>kite-domain</i>:<i>DNS-suffix</i>, <b>--authdomain</b>=<i>kite-domain</i>:<i>/path/to/app</i></dt> 
<dd>Use <i>DNS-suffix</i> for remote DNS-based authentication of incoming tunnel requests, or invoke an external application for this purpose. If no <i>kite-domain</i> is given, use this as the default authentication method. See the section below on tunnel authentication for further details. In order for the app path to be recognized as such, it must contain at least one / character.  </dd> 
<dt><b>--auththreads</b>=<i>N</i></dt> 
<dd>Start N threads to process auth requests. Default is 1.  </dd> 
<dt><b>--authfail_closed</b></dt> 
<dd>If authentication fails, reject tunnel requests. The default is to fail open and allow tunnels if the auth checks are broken.   </dd> 
<dt><b>--service_off</b>=<i>proto</i>:<i>kitename</i>:<i>host</i>:<i>port</i>:<i>secret</i></dt> 
<dd>Same as --service_on, except disabled by default.  </dd> 
<dt><b>--service_cfg</b>=<i>...</i>, <b>--webpath</b>=<i>...</i></dt> 
<dd>These options are used in the configuration file to store service and flag settings (see above). These are both likely to change in the near future, so please just pretend you didn't notice them.  </dd> 
<dt><b>--frontend</b>=<i>host</i>:<i>port</i></dt> 
<dd>Connect to the named front-end server. If this option is repeated, multiple connections will be made.  </dd> 
<dt><b>--frontends</b>=<i>num</i>:<i>dns-name</i>:<i>port</i></dt> 
<dd>Choose <i>num</i> front-ends from the A records of a DNS domain name, using the given port number. Default behavior is to probe all addresses and use the fastest one.  </dd> 
<dt><b>--frontends</b>=<i>num</i>:<i>@/path/to/file</i>:<i>port</i></dt> 
<dd>Same as above, except the IP address list will be loaded from a file (and reloaded periodically), instead of using DNS.  </dd> 
<dt><b>--nofrontend</b>=<i>ip</i>:<i>port</i></dt> 
<dd>Never connect to the named front-end server. This can be used to exclude some front-ends from auto-configuration.  </dd> 
<dt><b>--fe_certname</b>=<i>domain</i></dt> 
<dd>Connect using SSL, accepting valid certs for this domain. If this option is repeated, any of the named certificates will be accepted, but the first will be preferred.  </dd> 
<dt><b>--fe_nocertcheck</b></dt> 
<dd>Connect using SSL/TLS, but do not verify the remote certificate. This is largely insecure but still thwarts passive attacks and prevents routers and firewalls from corrupting the PageKite tunnel.  </dd> 
<dt><b>--ca_certs</b>=<i>/path/to/file</i></dt> 
<dd>Path to your trusted root SSL certificates file.  </dd> 
<dt><b>--dyndns</b>=<i>X</i></dt> 
<dd>Register changes with DynDNS provider X. X can either be simply the name of one of the 'built-in' providers, or a URL format string for ad-hoc updating.  </dd> 
<dt><b>--keepalive</b>=<i>N</i></dt> 
<dd>Force traffic over idle tunnels every N seconds, to cope with firewalls that kill idle TCP connections. Backend only: if set to &quot;auto&quot; (the default), the interval will be adjusted automatically in response to disconnects.  </dd> 
<dt><b>--all </b></dt> 
<dd>Terminate early if any tunnels fail to register.</dd> 
<dt><b>--new </b></dt> 
<dd>Don't attempt to connect to any kites' old front-ends.</dd> 
<dt><b>--noprobes </b></dt> 
<dd>Reject all probes for service state.  </dd>
</dl> <h3>Front-end options</h3>
<dl> 
<dt><b>--isfrontend </b></dt> 
<dd>Enable front-end operation.  </dd> 
<dt><b>--domain</b>=<i>proto,proto2,pN</i>:<i>domain</i>:<i>secret</i></dt> 
<dd>Accept tunneling requests for the named protocols and specified domain, using the given secret. A * may be used as a wildcard for subdomains or protocols. This is for static configurations, for dynamic access controls use the `--authdomain` mechanism. The domain `unknown`, if configured, represents a backend of last resort for incoming requests with no other match.  </dd> 
<dt><b>--authdomain</b>=<i>DNS-suffix</i>, <b>--authdomain</b>=<i>/path/to/app</i>, <b>--authdomain</b>=<i>kite-domain</i>:<i>DNS-suffix</i>, <b>--authdomain</b>=<i>kite-domain</i>:<i>/path/to/app</i></dt> 
<dd>Use <i>DNS-suffix</i> for remote DNS-based authentication of incoming tunnel requests, or invoke an external application for this purpose. If no <i>kite-domain</i> is given, use this as the default authentication method. See the section below on tunnel authentication for further details. In order for the app path to be recognized as such, it must contain at least one / character.  </dd> 
<dt><b>--auththreads</b>=<i>N</i></dt> 
<dd>Start N threads to process auth requests. Default is 1.  </dd> 
<dt><b>--authfail_closed</b></dt> 
<dd>If authentication fails, reject tunnel requests. The default is to fail open and allow tunnels if the auth checks are broken.  </dd> 
<dt><b>--motd</b>=<i>/path/to/motd</i></dt> 
<dd>Send the contents of this file to new back-ends as a &quot;message of the day&quot;.  </dd> 
<dt><b>--host</b>=<i>hostname</i>Listen on the given hostname only.</dt> 
 
<dt><b>--ports</b>=<i>list</i> </dt> 
<dd>Listen on a comma-separated list of ports.</dd> 
<dt><b>--portalias</b>=<i>A:B</i>Report port A as port B to backends (because firewalls).</dt> 
 
<dt><b>--protos</b>=<i>list</i> </dt> 
<dd>Accept the listed protocols for tunneling.  </dd> 
<dt><b>--rawports</b>=<i>list</i></dt> 
<dd>Listen for raw connections these ports. The string '%s' allows arbitrary ports in HTTP CONNECT.  </dd> 
<dt><b>--overload</b>=<i>baseline</i>, <b>--overload_cpu</b>=<i>fraction, 0-1</i>, <b>--overload_mem</b>=<i>fraction, 0-1</i></dt> 
<dd>Enable &quot;overload&quot; calculations, which cause the front-end to recommend back-ends go elsewhere if possible, once connection counts go above a certain number. The baseline is the initial overload level, but it will be adjusted dynamically based on load average (CPU use) and memory usage. This will really only work well on Linux and if PageKite is the only thing happening on the machine. Setting both fractions to 0 disables dynamic scaling.  </dd> 
<dt><b>--overload_file</b>=<i>/path/to/baseline/file</i></dt> 
<dd>Path to a file, the contents of which overrides all overload calculations. This can be used to manage load calculations using an external process (or by hand, e.g. to prepare for maintenance). Note that <i>overload</i> must specify a non-zero baseline, otherwise this setting is ignored.  </dd> 
<dt><b>--ratelimit_ips</b>=<i>IPs/seconds</i>, <b>--ratelimit_ips</b>=<i>kitename</i>:<i>IPs/seconds</i></dt> 
<dd>Limit how many different clients (IPs) can request data from a tunnel within a given window of time, e.g. 5/3600. This is useful as either a crude form of DDoS mitigation, or as a mechanism to make public kite services unusable for phishing. Note that limits are enforced per-tunnel (not per kite), and tunnels serving multiple kites will use the settings of the strictest kite. Limits apply to subdomains as well. A single IP may be counted more than once if request headers (such as User-Agent) differ.  </dd> 
<dt><b>--accept_acl_file</b>=<i>/path/to/file</i></dt> 
<dd>Consult an external access control file before accepting an incoming connection. Quick'n'dirty for mitigating abuse. The format is one rule per line: `rule policy comment` where a rule is an IP or regexp and policy is 'allow' or 'deny'.  </dd> 
<dt><b>--client_acl</b>=<i>policy</i>:<i>regexp</i>, <b>--tunnel_acl</b>=<i>policy</i>:<i>regexp</i></dt> 
<dd>Add a client connection or tunnel access control rule. Policies should be 'allow' or 'deny', the regular expression should be written to match IPv4 or IPv6 addresses. If defined, access rules are checkd in order and if none matches, incoming connections will be rejected.  </dd> 
<dt><b>--tls_default</b>=<i>name</i></dt> 
<dd>Default name to use for SSL, if SNI (Server Name Indication) is missing from incoming HTTPS connections.  </dd> 
<dt><b>--tls_endpoint</b>=<i>name</i>:<i>/path/to/file</i></dt> 
<dd>Terminate SSL/TLS for a name using key/cert from a file.  </dd>
</dl> <h3>System options</h3>
<dl> 
<dt><b>--optfile</b>=<i>/path/to/file</i></dt> 
<dd>Read settings from file X. Default is <i>~/.pagekite.rc</i>.  </dd> 
<dt><b>--optdir</b>=<i>/path/to/directory</i></dt> 
<dd>Read settings from <i>/path/to/directory/*.rc</i>, in lexicographical order.  </dd> 
<dt><b>--savefile</b>=<i>/path/to/file</i></dt> 
<dd>Saved settings will be written to this file.  </dd> 
<dt><b>--save </b></dt> 
<dd>Save the current configuration to the savefile.  </dd> 
<dt><b>--settings</b></dt> 
<dd>Dump the current settings to STDOUT, formatted as a configuration file would be.  </dd> 
<dt><b>--nopyopenssl </b></dt> 
<dd>Avoid use of the pyOpenSSL library (not in config file)</dd> 
<dt><b>--nossl </b></dt> 
<dd>Avoid use SSL entirely (not allowed in config file)  </dd> 
<dt><b>--nozchunks </b></dt> 
<dd>Disable zlib tunnel compression.</dd> 
<dt><b>--sslzlib </b></dt> 
<dd>Enable zlib compression in OpenSSL.</dd> 
<dt><b>--buffers</b>=<i>N</i> </dt> 
<dd>Buffer at most N kB of data before blocking.</dd> 
<dt><b>--logfile</b>=<i>F</i> </dt> 
<dd>Log to file F, <i>stdio</i> means standard output.</dd> 
<dt><b>--daemonize </b></dt> 
<dd>Run as a daemon.</dd> 
<dt><b>--runas</b>=<i>U</i>:<i>G</i> </dt> 
<dd>Set UID:GID after opening our listening sockets.</dd> 
<dt><b>--pidfile</b>=<i>P</i> </dt> 
<dd>Write PID to the named file.</dd> 
<dt><b>--errorurl</b>=<i>U</i> </dt> 
<dd>URL to redirect to when back-ends are not found.</dd> 
<dt><b>--errorurl</b>=<i>D:U</i>Custom error URL for domain D.</dt> 
 
<dt><b>--selfsign</b></dt> 
<dd>Configure the built-in HTTP daemon for HTTPS, first generating a new self-signed certificate using <b>openssl</b> if necessary.  </dd> 
<dt><b>--httpd</b>=<i>X</i>:<i>P</i>, <b>--httppass</b>=<i>X</i>, <b>--pemfile</b>=<i>X</i></dt> 
<dd>Configure the built-in HTTP daemon. These options are likely to change in the near future, please pretend you didn't see them.  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>If you are using <b>pagekite</b> as a command-line utility, it will load its configuration from a file in your home directory. The file is named <i>.pagekite.rc</i> on Unix systems (including Mac OS X), or <i>pagekite.cfg</i> on Windows.</p>
<p>If you are using <b>pagekite</b> as a system-daemon which starts up when your computer boots, it is generally configured to load settings from <i>/etc/pagekite.d/*.rc</i> (in lexicographical order).</p>
<p>In both cases, the configuration files contain one or more of the same options as are used on the command line, with the difference that at most one option may be present on each line, and the parser is more tolerant of white-space. The leading '--' may also be omitted for readability and blank lines and lines beginning with '#' are treated as comments.</p>
<p><b>NOTE:</b> When using <b>-o</b>, <b>--optfile</b> or <b>--optdir</b> on the command line, it is advisable to use <b>--clean</b> to suppress the default configuration.</p>
 <h2>SECURITY</h2>
<p>Please keep in mind, that whenever exposing a server to the public Internet, it is important to think about security. Hacked webservers are frequently abused as part of virus, spam or phishing campaigns and in some cases security breaches can compromise the entire operating system.</p>
<p>Some advice:</p>
<pre>* Switch PageKite off when not using it.
* Use the built-in access controls and SSL encryption.
* Leave the firewall enabled unless you have good reason not to.
* Make sure you use good passwords everywhere.
* Static content is very hard to hack!
* Always, always make frequent backups of any important work.</pre>

<p>Note that as of version 0.5, <b>pagekite</b> includes a very basic request firewall, which attempts to prevent access to phpMyAdmin and other sensitive systems. If it gets in your way, the <b>+insecure</b> flag or <b>--insecure</b> option can be used to turn it off.</p>
<p>For more, please visit: &lt;https://pagekite.net/support/security/&gt;</p>
 <h2>TUNNEL REQUEST AUTHENTICATION</h2>
<p>When running <b>pagekite</b> as a front-end relay, you can enable dynamic authentication of incoming tunnel requests in two ways.</p>
<p>One uses a DNS-based protocol for delegating authentication to a remote server. The nice thing about this, is relays can be deployed without any direct access to your user account databases - in particular, a zero-knowlege challenge/response protocol is used which means the relay never sees the shared secret used to authenticate the kite.</p>
<p>The second method delegates authentication to an external app; this external app can be written in any language you like, as long as it implements the following command-line arguments:</p>

<dl> 
<dt><b>--capabilities Print a list of capabilities to STDOUT and exit</b></dt> 
 
<dt><b>--server Run as a &quot;server&quot;, reading queries on STDIN and</b></dt> 
<dd> <pre>sending one-line replies to STDOUT.</pre> </dd> 
<dt><b>--auth &lt;domain&gt; Return JSON formatted auth and quota details</b></dt> 
 
<dt><b>--zk-auth &lt;query&gt; Implement the DNS-based zero-knowlege protocol</b></dt> 
<dd>  <p>The recognized capabilities are SERVER, ZK-AUTH and AUTH. One of AUTH or ZK-AUTH is required.</p> <p>The JSON `--auth` responses should be dictionaries which have at least one element, `secret` or `error`. The secret is the shared secret to be used to authenticate the tunnel. The dictionary may also contain advisory quota values (`quota_kb`, `quota_days` and `quota_conns`), and IP rate limiting parameters (`ips_per_sec-ips` and `ips_per_sec-secs`).</p> <p>The source distribution of <b>pagekite</b> includes a script named `demo_auth_app.py` which implements this protocol.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Using <b>pagekite</b> as a front-end relay with the native Python SSL module may result in poor performance. Please use the pyOpenSSL wrappers instead.</p>
 <h2>SEE ALSO</h2>
<p>lapcat(1), &lt;http://pagekite.org/&gt;, &lt;https://pagekite.net/&gt;</p>
 <h2>CREDITS</h2>
<pre>- Bjarni R. Einarsson &lt;http://bre.klaki.net/&gt;
- The Beanstalks Project ehf. &lt;https://pagekite.net/company/&gt;
- The Rannis Technology Development Fund &lt;http://www.rannis.is/&gt;
- Joar Wandborg &lt;http://wandborg.se/&gt;
- Luc-Pierre Terral</pre>

 <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020, the Beanstalks Project ehf. and Bjarni R. Einarsson.</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see: &lt;http://www.gnu.org/licenses/&gt;</p>
