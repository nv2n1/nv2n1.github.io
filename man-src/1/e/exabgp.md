---
title: "exabgp(1)"
name: "exabgp"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exabgp/"
description: "exabgp – Influence or control network using BGP"
---

<p><code>exabgp</code> – Influence or control network using BGP</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>exabgp</code></td> <td>[<code>--help</code> | <code>-h</code>] [<code>--version</code> | <code>-v</code>] [<code>--env</code> <var>env-config</var> | <code>-e</code> <var>env-config</var>] [<code>--full-ini</code> | <code>--fi</code>] [<code>--diff-ini</code> | <code>--di</code>] [<code>--full-env</code> | <code>--fe</code>] [<code>--diff-env</code> | <code>--de</code>] [<code>--debug</code> | <code>-d</code>] [<code>--signal</code> <var>time</var>] [<code>--once</code> | <code>-1</code>] [<code>--pdb</code> | <code>-p</code>] [<code>--memory</code> | <code>-s</code>] [<code>--profile</code> <var>profile</var>] [<code>--validate</code>] [<code>--test</code> | <code>-t</code>] [<code>--decode</code> <var>hex-message</var> | <code>-x</code> <var>hex-message</var>] [<var>configuration ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>exabgp</code> allows engineers to control their network from commodity servers. Possible uses include DDoS mitigation, network visualisation, service high availability and implementing anycast. <code>exabgp</code> does not perform any FIB manipulation on the system it runs on; if you need that this is not the program for you. <code>exabgp</code> can also print received BGP messages into readable plain text or JSON formatted text.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><code>--env</code> <var>env-config</var> | <code>-e</code> <var>env-config</var></dt> 
<dd>Specify where the environment configuration file can be found.</dd> 
<dt><code>--full-env</code> | <code>--fe</code></dt> 
<dd>Display the full environment configuration on stdout using the env format.</dd> 
<dt><code>--diff-env</code> | <code>--de</code></dt> 
<dd>Display the non-default environment configuration on stdout using the env format.</dd> 
<dt><code>--full-ini</code> | <code>--fi</code></dt> 
<dd>Display the full environment configuration used on stdout using the ini format.</dd> 
<dt><code>--diff-ini</code> | <code>--di</code></dt> 
<dd>Display the non-default environment configuration on stdout using the ini format.</dd> 
<dt><code>--debug</code> | <code>-d</code></dt> 
<dd>Start the python debugger on serious logging and on reception of the SIGTERM signal. This implies exabgp.log.all=true and exabgp.log.level=DEBUG.</dd> 
<dt><code>--signal</code> <var>time</var></dt> 
<dd>Issue a SIGUSR1 signal to reload the configuration after the specified number of seconds, only useful for code debugging.</dd> 
<dt><code>--once</code> | <code>-1</code></dt> 
<dd>Only perform one attempt to connect to peers, used mostly for debugging.</dd> 
<dt><code>--pdb</code> | <code>-p</code></dt> 
<dd>Start the python debugger on critical logging, reception of SIGTERM, and on uncaught python exceptions. This is a shortcut for exabgp.pdb.enable=true.</dd> 
<dt><code>--memory</code> | <code>-s</code></dt> 
<dd>Display memory usage information on program exit.</dd> 
<dt><code>--profile</code> <var>profile</var></dt> 
<dd>Enable collection of profiling information to the given file. This is a shortcut for exabgp.profile.enable=true and exabgp.profile.file=profile.</dd> 
<dt><code>--test</code> | <code>-t</code></dt> 
<dd>Only do a configuration validity check.</dd> 
<dt><code>--validate</code></dt> 
<dd>Validate the configuration file format only.</dd> 
<dt><code>--decode</code> <var>hex-message</var> | <code>-x</code> <var>hex-message</var></dt> 
<dd>Decode a raw route packet in hexadecimal string.</dd> 
<dt><code>--help</code> | <code>-h</code></dt> 
<dd>Display summary of usage and configuration of exabgp.</dd> 
<dt><code>--version</code> | <code>-v</code></dt> 
<dd>Display the <code>exabgp</code> version number and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The configuration of exabgp is split in two:</p>

<ul> <li>The environment configuration which controls the basic execution of <code>exabgp</code> such as logging, daemonizing, pid-file, profiling etc.</li> <li>The BGP configuration of exabgp, which specifies which neighbors it should talk BGP with and all other aspects of the BGP configuration.</li>
</ul>
<p>The environment configuration can be specified a number of different ways, with different priority:</p>

<ol> <li>Command line values using dot-separated notation.</li> <li>Environment variables using dot-separated notation.</li> <li>Command line values using underscore-separated notation.</li> <li>Environment variables using underscore-separated notation.</li> <li>The values from the ini configuration file, /etc/exabgp/exabgp.env</li> <li>The built-in default values.</li>
</ol>
<p>The following environment variables can be used to configure the basic execution of <code>exabgp</code>:</p>
<dl> 
<dt>exabgp.api.ack</dt> 
<dd>Acknowledge api comman(s) and report issues. Default: true.</dd> 
<dt>exabgp.api.chunk</dt> 
<dd>Maximum number of lines to print before yielding in &quot;show routes&quot; api. Default: 1.</dd> 
<dt>exabgp.api.cli</dt> 
<dd>Determines if <code>exabgp</code> should create a named pipe for the CLI. Default: true.</dd> 
<dt>exabgp.api.compact</dt> 
<dd>Determines whether <code>exabgp</code> should use shorter JSON encoding for IPv4/IPv6 unicast NLRI. Default: false.</dd> 
<dt>exabgp.api.encoder</dt> 
<dd>(experimental) default encoder to use with external API (text or json). Default: text.</dd> 
<dt>exabgp.api.pipename</dt> 
<dd>Base name to be used for the <code>exabgp</code> pipe for the CLI interface. Default: exabgp.</dd> 
<dt>exabgp.api.respawn</dt> 
<dd>Controls whether to respawn a helper process if it dies. Default: false.</dd> 
<dt>exabgp.api.terminate</dt> 
<dd>Controls whether to exit if any helper process dies. Default: false.</dd> 
<dt>exabgp.bgp.openwait</dt> 
<dd>Controls how many seconds we should wait for a BGP open message once the TCP session is established. Default: 60 seconds.</dd> 
<dt>exabgp.cache.attributes</dt> 
<dd>Controls whether all attributes (configuration and wire) should be cached for faster parsing. Default: true.</dd> 
<dt>exabgp.cache.nexthops</dt> 
<dd>(deprecated, next-hops are always cached) Default: true.</dd> 
<dt>exabgp.daemon.daemonize</dt> 
<dd>Controls whether <code>exabgp</code> should run in the background. Default: false.</dd> 
<dt>exabgp.daemon.drop</dt> 
<dd>Determines if <code>exabgp</code> should drop privileges before forking processes. Default: true.</dd> 
<dt>exabgp.daemon.pid</dt> 
<dd>Where to save the PID of <code>exabgp</code> if we manage it. Default: '' (not set).</dd> 
<dt>exabgp.daemon.umask</dt> 
<dd>Controls umask to set, controls permissions of created files, e.g. logs. Default: 0137.</dd> 
<dt>exabgp.daemon.user</dt> 
<dd>The user to run <code>exabgp</code> as. Should be an unprivileged user. Default: nobody.</dd> 
<dt>exabgp.log.all</dt> 
<dd>Controls whether debug logging should be done for everything. Default: false.</dd> 
<dt>exabgp.log.configuration</dt> 
<dd>Controls whether logging should be done for the configuration and command parsing. Default: true.</dd> 
<dt>exabgp.log.daemon</dt> 
<dd>Controls whether logging should be done for PID change, forking, etc. Default: true.</dd> 
<dt>exabgp.log.destination</dt> 
<dd>Controls where logging should be sent. syslog (or no setting) sends the data to the local syslog server with the LOG_DAEMON facility (used to be LOG_USER). host:&lt;location&gt; sends the data to a remote syslog server. stdout sends the data to stdout. stderr sends the data to stderr. &lt;filename&gt; sends the data to the named file. Default: stdout.</dd> 
<dt>exabgp.log.enable</dt> 
<dd>Controls whether logging should be done. Default: true.</dd> 
<dt>exabgp.log.level</dt> 
<dd>Sets the minimum severity level to log. Default: INFO.</dd> 
<dt>exabgp.log.message</dt> 
<dd>Controls logging of changes in route announcement in config reload. Default: false.</dd> 
<dt>exabgp.log.network</dt> 
<dd>Controls logging of networking information (TCP/IP state, network state etc.). Default: true.</dd> 
<dt>exabgp.log.statistics</dt> 
<dd>Controls logging of packet statistics (counters). Default: true.</dd> 
<dt>exabgp.log.packets</dt> 
<dd>Controls logging of BGP packets sent and received. Default: false.</dd> 
<dt>exabgp.log.parser</dt> 
<dd>Controls logging of BGP message parsing details. Default: false.</dd> 
<dt>exabgp.log.processes</dt> 
<dd>Controls logging of forked processes. Default: true.</dd> 
<dt>exabgp.log.reactor</dt> 
<dd>Controls logging of signals received and command reload. Default: true.</dd> 
<dt>exabgp.log.rib</dt> 
<dd>Controls logging of changes in locally configured routes. Default: false.</dd> 
<dt>exabgp.log.routes</dt> 
<dd>Controls logging of received routes. Default: false.</dd> 
<dt>exabgp.log.short</dt> 
<dd>Coontrols whether to use long or short log format (not prepended with time, level, pid and source). Default: false.</dd> 
<dt>exabgp.log.timers</dt> 
<dd>Controls logging of keepalive timers. Default: false.</dd> 
<dt>exabgp.pdb.enable</dt> 
<dd>Controls whether pdb, the python interactive debugger should be started on program faults. Default: false.</dd> 
<dt>exabgp.profile.enable</dt> 
<dd>Controls whether profiling of the code should be done. Default: false.</dd> 
<dt>exabgp.profile.file</dt> 
<dd>Controls where profiling results should be written. None/empty means stdout. Default: empty.</dd> 
<dt>exabgp.reactor.speed</dt> 
<dd>Controls the time of one reactor loop. Use only if you understand the code. Default: 1.0.</dd> 
<dt>exabgp.tcp.acl</dt> 
<dd>(experimental, unimplemented). Default: empty.</dd> 
<dt>exabgp.tcp.bind</dt> 
<dd>List of IP addresses to bind to when listening (no ip to disable). Default: empty.</dd> 
<dt>exabgp.tcp.delay</dt> 
<dd>Start to announce routes when the minutes in the hour is a modulo of this number. Default: 0.</dd> 
<dt>exabgp.tcp.once</dt> 
<dd>Only perform one TCP connection attempt per peer, for debugging scripts. Default: false.</dd> 
<dt>exabgp.tcp.port</dt> 
<dd>Port to bind to when listening. Default: 179.</dd>
</dl> <h2>FILES</h2>
<p>/etc/exabgp/exabgp.env is the default file for setting the &quot;environment&quot; variables controlling the execution of <code>exabgp</code>. An alaternative &quot;env&quot; configuration file can be supplied via the <code>--env</code> <var>env-config</var> argument. The format of this file is &quot;Windows INI format&quot;. All the default settings can be shown with the <code>exabgp</code> <code>--test</code> <code>--full-init</code> command, an example showing parts of this output is:</p> <pre>[exabgp.api]
encoder = text
respawn = false

[exabgp.bgp]
openwait = 60</pre> <p>Additionally, the user will need to supply a configuration file controlling the BGP configuration of <code>exabgp</code>, in the format described in exabgp.conf(5).</p> <h2>SIGNALS</h2>
<p><code>exabgp</code> catches a few different signals to control specific actions. They are:</p>

<dl> 
<dt>ALRM</dt> 
<dd>Restarts <code>exabgp</code>.</dd> 
<dt>USR1</dt> 
<dd>Causes <code>exabgp</code> to reload the configuration.</dd> 
<dt>USR2</dt> 
<dd>Causes <code>exabgp</code> to reload the configuration and restart any forked processes.</dd> 
<dt>TERM</dt> 
<dd>Terminates <code>exabgp</code>.</dd> 
<dt>HUP</dt> 
<dd>Also terminates <code>exabgp</code> (does <i>not</i> reload the configuration anymore).</dd>
</dl>
<p>Reloading large configurations using signals is currently <i>not</i> recommended, because the configuration parsing code is currently blocking. Therefore if you have a large configuration change, it could cause the peer to miss some keepalive and cause a session flap.</p> <h2>DIAGNOSTICS</h2>
<p>The <code>--test</code> argument is useful to validate the syntax of the configuration file. The <code>--debug</code> flag will provide copious debug output to wherever the various exabgp.log variable settings dictate.</p> <h2>SEE ALSO</h2>
<p>exabgp.conf(5)</p> <h2>STANDARDS</h2>
<p>A list of the standards <code>exabgp</code> implements which is indicative of the features implemented is:</p>

<dl> 
<dt>RFC 4893</dt> 
<dd>BGP Support for Four-octet AS Number Space</dd> 
<dt>RFC 4760</dt> 
<dd>Multiprotocol Extension for BGP-4</dd> 
<dt>RFC 4659</dt> 
<dd>BGP-MPLS IP Virtual Private Network (VPN) Extension for IPv6 VPN</dd> 
<dt>RFC 4762</dt> 
<dd>Virtual Private LAN Service (VPLS) Using Label Distribution Protocol (LDP) Signalling</dd> 
<dt>RFC 5575</dt> 
<dd>Dissemination of Flow Specification Rules</dd> 
<dt>RFC 4724</dt> 
<dd>Graceful Restart Mechanism for BGP</dd> 
<dt>RFC 7313</dt> 
<dd>Enhanced Route Refresh Capability for BGP-4</dd> 
<dt>RFC 7311</dt> 
<dd>The Accumulated IGP Metric Attribute for BGP</dd> 
<dt>draft-raszuk-idr-flow-spec-v6-03</dt> 
<dd>(draft-ietf-idr-flow-spec-v6-06), Dissemination of Flow Specification Rules for IPv6</dd> 
<dt>draft-simpson-idr-flowspec-redirect-00 (-02)</dt> 
<dd>BGP Flow-Spec Redirect to IP Action</dd> 
<dt>draft-ietf-idr-flowspec-redirect-00 (-02)</dt> 
<dd>BGP Flow-Spec Redirect to IP Action</dd> 
<dt>draft-ietf-idr-add-paths-08 (-10)</dt> 
<dd>Advertisement of Multiple Paths in BGP</dd> 
<dt>draft-ietf-idr-bgp-multisession-07 (??)</dt> 
 
<dt>draft-scudder-bmp-01 (??)</dt> 

</dl>
<p>A list of other more basic BGP-related standard entirely or partially implemented is:</p>

<dl> 
<dt>RFC 1997</dt> 
<dd>BGP Communities Attribute</dd> 
<dt>RFC 8092</dt> 
<dd>BGP Large Communities Attribute</dd> 
<dt>RFC 2385</dt> 
<dd>Protection of BGP Sessions via the TCP MD5 Signature</dd> 
<dt>RFC 2545</dt> 
<dd>Use of BGP-4 Multiprotocol Extensions for IPv6 Inter-Domain Routing</dd> 
<dt>RFC 2918</dt> 
<dd>Route Refresh Capability for BGP-4</dd> 
<dt>RFC 3107</dt> 
<dd>Carrying Label Information in BGP-4</dd> 
<dt>RFC 3765</dt> 
<dd>NOPEER Community for Border Gateway Protocol (BGP) Route Scope Control</dd> 
<dt>RFC 7999</dt> 
<dd>BLACKHOLE BGP Community for Blackholing</dd> 
<dt>RFC 4271</dt> 
<dd>A Border Gateway Protocol 4 (BGP-4)</dd> 
<dt>RFC 4360</dt> 
<dd>BGP Extended Communities Attribute</dd> 
<dt>RFC 4364</dt> 
<dd>Constrained Route Distribution for BGP/MPLS IP VPNs</dd> 
<dt>RFC 4456</dt> 
<dd>BGP Route Reflection: An Alternative to Full Mesh Internal BGP (iBGP)</dd> 
<dt>RFC 5396</dt> 
<dd>Textual Representation of Autonomous System (AS) Numbers</dd> 
<dt>RFC 5492</dt> 
<dd>Capabilities Advertisement with BGP-4</dd> 
<dt>RFC 6286</dt> 
<dd>Autonomous-System-Wide Unique BGP Identifier for BGP-4</dd> 
<dt>RFC 6608</dt> 
<dd>Subcodes for BGP Finite State Machine Error</dd> 
<dt>RFC 7752</dt> 
<dd>North-Bound Distribution of Link-State and Traffic Engineering (TE) Information Using BGP</dd> 
<dt>draft-gredler-idr-bgp-ls-segment-routing-ext-03</dt> 
<dd>BGP Link-State extensions for Segment Routing</dd> 
<dt>draft-ietf-idr-bgp-prefix-sid-05</dt> 
<dd>Segment Routing Prefix SID extensions for BGP</dd>
</dl>
