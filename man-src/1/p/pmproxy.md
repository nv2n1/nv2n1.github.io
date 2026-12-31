---

title: "pmproxy(1)"
name: "pmproxy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmproxy/"
description: "pmproxy – proxy for performance metrics collector and querying"
---

<p><b>pmproxy</b> - proxy for performance metrics collector and querying</p> <h2>SYNOPSIS</h2>
<pre><code>pmproxy [-AdfFt?] [-c conffile] [-D debug] [-h host[,host ...] [-i ipaddress] [-l logfile] [-L bytes] [-p port[,port ...] [-r port[,port ...] [-s sockname] [-U username] [-x outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmproxy</b> acts as a protocol proxy, allowing Performance Co-Pilot (PCP) monitoring clients to connect to one or more <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and/or key-value servers (such as <b>https://valkey.io/</b>) indirectly.</p>
<p>In its default mode of operation <b>pmproxy</b> provides the REST API for PCP services (see <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3) for details). This includes provision of an Open Metrics - <i>https://openmetrics.io</i> - text interface for PCP metrics at <i>/metrics</i>, real-time access to PCP metrics through the <i>/pmapi</i> interfaces, and access to the fast, scalable PCP time series query capabilities offered in conjunction with a key-value server (see <b>pmseries</b>(1) for details) via the <i>/query</i> REST interfaces.</p>
<p><b>pmproxy</b> can be deployed in a firewall domain, or on a cluster ``head'' node where the IP (Internet Protocol) address of the hosts where <b>pmcd</b> and/or a key-value server (such as <b>https://valkey.io/</b>) are running may be unknown to the PCP monitoring clients, but where the IP address of the host running <b>pmproxy</b> is known to these clients. Similarly, the clients may have network connectivity only to the host where <b>pmproxy</b> is running, while there is network connectivity from that host to the hosts of interest where <b>pmcd</b> and/or a key-value server are running.</p>
<p>The behaviour of the PCP monitoring clients is controlled by either the <b>PMPROXY_HOST</b> environment variable or through the extended hostname specification (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for details). If neither of these mechanisms is used, clients will make their <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) connections directly to <b>pmcd</b>. If the proxy hostname syntax is used or <b>PMPROXY_HOST</b> is set, then this should be the hostname or IP address of the system where <b>pmproxy</b> is running, and the clients will connect to <b>pmcd</b> or a key-value server indirectly through the protocol proxy services of <b>pmproxy.</b></p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>Disable service advertisement. By default, <b>pmproxy</b> will advertise its presence on the network using any available mechanisms, assisting remote monitoring tools with finding it. These mechanisms are disabled with this option.</dd> 
<dt><b>-c</b> <i>conffile</i>, <b>--config</b>=<i>conffile</i></dt> 
<dd>Specify the path to an optional configuration <i>conffile</i>, with format as described in the ``CONFIGURATION'' section. This option implies <b>pmproxy</b> is running in <b>timeseries</b> mode.</dd> 
<dt><b>-d</b>, <b>--deprecated</b></dt> 
<dd>By default <b>pmproxy</b> prefers to run in the new <b>timeseries</b> mode, providing REST APIs, asynchronous network I/O, scalable time series, and secure connections using OpenSSL. However, legacy deployments may wish to use the original synchronous <b>pmproxy</b> implementation using libpcp networking; this can be achieved using this option. Note that the <b>-d</b> and <b>-t</b> options are mutually exclusive.</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>By default <b>pmproxy</b> is started as a daemon. The <b>-f</b> option indicates that it should run in the foreground. This is most useful when trying to diagnose problems with establishing connections.</dd> 
<dt><b>-F</b>, <b>--managed</b></dt> 
<dd>Like <b>-f</b>, the <b>-F</b> option runs <b>pmproxy</b> in the foreground, but also does some housekeeping (like create a ``pid'' file and change user id). This is intended for use when <b>pmproxy</b> is launched from <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>launchd</b>(1) and the daemonising has already been done by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b>launchd</b>(1) and does not need to be done again by <b>pmproxy</b>, which is the case when neither <b>-f</b> nor <b>-F</b> is specified.</dd>
</dl> <p>At most one of <b>-f</b> and <b>-F</b> may be specified.</p> <dl> 
<dt><b>-h</b> <i>host</i>, <b>--keyhost</b>=<i>host</i></dt> 
<dd>Specify an alternate key-value server <i>host</i> to connect to for time series querying, overriding any configuration file settings. This option implies <b>pmproxy</b> is running in <b>timeseries</b> mode.</dd> 
<dt><b>-i</b> <i>ipaddress</i>, <b>--interface</b>=<i>ipaddress</i></dt> 
<dd>This option is usually only used on hosts with more than one network interface (very common for firewall and ``head'' node hosts where <b>pmproxy</b> is likely to be deployed to arbitrate access to an internal network). If no <b>-i</b> options are specified <b>pmproxy</b> accepts PCP client connections on any of its host's IP addresses. The <b>-i</b> option is used to specify explicitly an IP address that PCP client connections should be accepted on. <i>ipaddress</i> should be in the standard dotted form (e.g. 100.23.45.6). The <b>-i</b> option may be used multiple times to define a list of IP addresses. When one or more <b>-i</b> options is specified, attempted connections made on any other IP addresses will be refused.</dd> 
<dt><b>-l</b> <i>logfile</i>, <b>--log</b>=<i>logfile</i></dt> 
<dd>By default a log file named <i>pmproxy.log</i> is written in the current directory. The <b>-l</b> option causes the log file to be written to a given <i>logfile</i> instead of the default. If this <i>logfile</i> cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-L</b> <i>bytes</i></dt> 
<dd><i>PDU</i>s received by <b>pmproxy</b> from PCP monitoring clients are restricted to a maximum size of 65536 bytes by default to defend against Denial of Service attacks. The <b>-L</b> option may be used to change the maximum incoming <i>PDU</i> size.</dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>Specify an alternate <i>port</i> number to listen on for client connections. The default value is 44322.</dd> 
<dt><b>-Q</b>, <b>--certreqd</b></dt> 
<dd>Require that all client connections provide a trusted client certificate.</dd> 
<dt><b>-r</b> <i>port</i>, <b>--keyport</b>=<i>port</i></dt> 
<dd>Specify an alternate key-value server <i>port</i> number to connect to for time series querying, overriding any configuration file settings. This option implies <b>pmproxy</b> is running in <b>timeseries</b> mode.</dd> 
<dt><b>-s</b> <i>sockname</i>, <b>--socket</b>=<i>sockname</i></dt> 
<dd>Specify the path to a local unix domain socket (for platforms supporting this socket family only). The default value is <i>$PCP_RUN_DIR/pmproxy.socket</i>. This option implies <b>pmproxy</b> is running in <b>timeseries</b> mode.</dd> 
<dt><b>-S</b>, <b>--reqauth</b></dt> 
<dd>Require that all client connections be authenticated.</dd> 
<dt><b>-t</b>, <b>--timeseries</b></dt> 
<dd>Operate in automatic archive timeseries discovery mode. This mode of operation will enable the <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3) REST APIs, dynamically and automatically detect active system archives being written by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and import them into a key-value server (such as <b>https://valkey.io/</b>), for fast, scalable time series querying described in <b>pmseries</b>(1). Note that in this mode of operation, <b>pmproxy</b> only &quot;log-tails&quot; and ingests actively growing archives, e.g. as written by one or more <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instances. When an archive is first discovered (usually but not limited to <b>pmproxy</b> startup), all metadata is loaded and sent to the configured key-value server however note that only <b>new</b> archive metric value data from the tail end of each archive is ingested. Compressed archives never grow and so are ignored. See the <b>--load</b> option to <b>pmseries</b>(1) for a supported mechanism for manually loading all of the metric value data from previously collected (inactive) archives, whether compressed or not. It would be normal, though not mandated, for a set of archives being manually loaded to cover the same time period, e.g. archive data for a particular week for one or more hosts in the same data-centre.</dd> 
<dt><b>-U</b> <i>username</i>, <b>--username</b>=<i>username</i></dt> 
<dd>Assume the identity of the given <i>username</i> before starting to accept incoming packets from PCP monitoring clients.</dd> 
<dt><b>-x</b> <i>outfile</i></dt> 
<dd>Before the <b>pmproxy</b> <i>logfile</i> can be opened, <b>pmproxy</b> may encounter a fatal error which prevents it from starting. By default the output describing this error is sent to <b>/dev/tty</b> but it may redirected to <i>outfile</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>When running in the <b>timeseries</b> mode of operation, runtime configuration is relatively complex and typically handled via the <i>$PCP_SYSCONF_DIR/pmproxy/pmproxy.conf</i> file. This file is in the common ``ini'' format, with section headers and individual variables and values with each section. The configuration file installed as part of PCP documents every available section and option.</p>
<p>At a high level, the <i>[pmproxy]</i> section can be used to explicitly enable or disable each of the different protocols.</p>
<p>The <i>[http]</i> section provides fine-tuning over HTTP server settings used by <b>pmproxy.</b> <i>chunksize</i> sets the chunked transfer encoding buffer size, and defaults to the system pagesize. Access control HTTP protocol settings can be adjusted using the <i>Access-Control-Allow-Headers</i> and <i>Access-Control-Max-Age</i> options. Discussion of these HTTP protocol headers is beyond the scope of this document, but suitable default values are described within the <i>pmproxy.conf</i> configuration file.</p>
<p>The <i>[keys]</i> section allows connection information for one or more backing key-value server processes to be configured (hostnames and ports). Note to access multiple (scalable) key-value servers, the <i>servers</i> variable in this section can be a comma-separated list of hostname:port pairs. Alternatively, it can be a single key-value server host that will be queried using the &quot;CLUSTER INFO&quot; command to automatically configure multiple backing hosts.</p>
<p>In earlier versions of PCP (before 6) an alternative configuration setting section was used for this purpose - key-value <i>servers</i> were specified in the <i>[pmseries]</i> section and this is still accepted as a fallback for backwards compatibility.</p> <h2>STARTING AND STOPPING PMPROXY</h2>
<p>Normally, <b>pmproxy</b> is started automatically at boot time and stopped when the system is being brought down. Under certain circumstances it is necessary to start or stop <b>pmproxy</b> manually. To do this one must become superuser and type</p>
<p># $PCP_RC_DIR/pmproxy start</p>
<p>to start <b>pmproxy</b>, or</p>
<p># $PCP_RC_DIR/pmproxy stop</p>
<p>to stop <b>pmproxy</b>. Starting <b>pmproxy</b> when it is already running is the same as stopping it and then starting it again.</p>
<p>Normally <b>pmproxy</b> listens for PCP client connections on TCP/IP port number 44322 (as well as 44323 with <b>timeseries</b> enabled) registered at <b>https://www.iana.org/</b>. Either the environment variable <b>PMPROXY_PORT</b> or the <b>-p</b> command line option may be used to specify alternative port number(s) when <b>pmproxy</b> is started; in each case, the specification is a comma-separated list of one or more numerical port numbers. Should both methods be used or multiple <b>-p</b> options appear on the command line, <b>pmproxy</b> will listen on the union of the set of ports specified via all <b>-p</b> options and the <b>PMPROXY_PORT</b> environment variable. If non-default ports are used with <b>pmproxy</b> care should be taken to ensure that <b>PMPROXY_PORT</b> is also set in the environment of any client application that will connect to <b>pmproxy</b>, or that the extended host specification syntax is used (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for details).</p> <h2>DIAGNOSTICS</h2>
<p>If <b>pmproxy</b> is already running the message &quot;Error: OpenRequestSocket bind: Address already in use&quot; will appear. This may also appear if <b>pmproxy</b> was shutdown with an outstanding request from a client. In this case, a request socket has been left in the TIME_WAIT state and until the system closes it down (after some timeout period) it will not be possible to run <b>pmproxy</b>.</p>
<p>In addition to the standard <b>PCP</b> debugging options, see <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b>pmproxy</b> currently supports the debugging option <b>context</b> for tracing client connections and disconnections.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMPROXYOPTIONS_PATH</i></dt> 
<dd>command line options for <b>pmproxy</b> when launched from <b>$PCP_RC_DIR/pmproxy</b> All the command line option lines should start with a hyphen as the first character.</dd> 
<dt><i>$PCP_SYSCONFIG_DIR/pmproxy</i></dt> 
<dd>Environment variables that will be set when <b>pmproxy</b> executes. Only settings of the form &quot;PMPROXY_VARIABLE=value&quot; will be honoured.</dd> 
<dt><i>./pmproxy.log</i></dt> 
<dd>(or <b>$PCP_LOG_DIR/pmproxy/pmproxy.log</b> when started automatically) <br/> All messages and diagnostics are directed here</dd> 
<dt><i>/etc/pki/tls</i></dt> 
<dd>default OpenSSL certificate database directory, optionally used for Secure Socket Layer connection in <b>timeseries</b> mode of operation. These certificates can be created and queried using the <b>openssl</b> tool, amongst others.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>In addition to the PCP environment variables described in the <b>PCP ENVIRONMENT</b> section below, there are several environment variables that influence the interactions between a PCP monitoring client, <b>pmproxy</b> and <b>pmcd</b>.</p>
<dl> 
<dt><b>PMCD_PORT</b></dt> 
<dd>For the PCP monitoring client this (or the default port number) is passed to <b>pmproxy</b> and used to connect to <b>pmcd</b>. In the environment of <b>pmproxy</b> <b>PMCD_PORT is not used.</b></dd> 
<dt><b>PMPROXY_HOST</b></dt> 
<dd>For the PCP monitoring client this is the hostname or IP address of the host where <b>pmproxy</b> is running. In recent versions of PCP (since version 3) this has been superseded by the extended hostname syntax (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for details).</dd> 
<dt><b>PMPROXY_PORT</b></dt> 
<dd>For the PCP monitoring client this is the port on which <b>pmproxy</b> will accept connections. The default is 44322, as well as 44323 with <b>timeseries</b> enabled.</dd> 
<dt><b>PMCD_CONNECT_TIMEOUT</b>, <b>PMCD_RECONNECT_TIMEOUT</b> and <b>PMCD_REQUEST_TIMEOUT</b></dt> 
<dd>(see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)) For the PCP monitoring client, setting these environment variables will modify the timeouts used for interactions between the client and <b>pmproxy</b> (independent of which <b>pmcd</b> is being used). For <b>pmproxy</b> these same environment variables control the timeouts between <b>pmproxy</b> and all <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) instances (independent of which monitoring client is involved).</dd>
</dl>
<p>If set to the value 1, the <b>PMPROXY_LOCAL</b> environment variable will cause <b>pmproxy</b> to run in a localhost-only mode of operation, where it binds only to the loopback interface.</p>
<p>The <b>PMPROXY_MAXPENDING</b> variable can be set to indicate the maximum length to which the queue of pending client connections may grow.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmproxy</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>client connections and disconnections</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>desperate logging mode, where a period followed by the PID of <b>pmproxy</b> is inserted in the name of <i>Rlogfile</i> before the last period, so for example pmproxy.log becomes pmproxy.&lt;pid&gt;.log</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>log incoming HTTP URLs (this is also enabled by the <b>http</b> debugging option, but the latter has broader scope because it turns on debugging in the libraries that <b>pmproxy</b> uses)</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b>pmseries</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3), <b>pmGetOptions</b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
