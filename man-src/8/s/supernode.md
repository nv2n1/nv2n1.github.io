---
title: "supernode(8)"
name: "supernode"
section: "8"
letter: "s"
url: "/docs/linux/man/8-supernode/"
description: "supernode – n2n supernode daemon"
---

<p>supernode – n2n supernode daemon</p> <h2>SYNOPSIS</h2>
<pre><code>supernode &lt;config file&gt;
supernode [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>N2N is a peer-to-peer VPN system. Supernode is a node introduction registry, broadcast conduit and packet relay node for the n2n system. On startup supernode begins listening on the specified UDP port for node registrations, and other packets to route. The supernode can service any number of communities and routes packets only between members of the same community. The supernode does not hold the community encryption key and so cannot snoop or inject packets into the community.</p>
<p>Supernode can service a number of n2n communities concurrently. Traffic does not cross between communities.</p>
<p>All logging goes to stdout.</p>
<p>The config file is similar to the command line, with one option per line. Lines starting with a &quot;#&quot; are ignored. An equal sign ('=') should be used between key and value. Example: -p=7777</p> <h2>OPTIONS FOR THE UNDERLYING NETWORK CONNECTION</h2>
<dl> 
<dt><b>-p </b>&lt;<i>local_port</i>&gt;, <b>--local-port</b>=&lt;<i>local_port</i>&gt;</dt> 
<dd>listen on this fixed local UDP port, defaults to 7654</dd> 
<dt><b>-F </b>&lt;<i>fed_name</i>&gt;</dt> 
<dd>name of the supernode's federation, defaults to '*Federation' (see also N2N_FEDERATION in ENVIRONMENT)</dd> 
<dt><b>-l </b>&lt;<i>host:port</i>&gt;</dt> 
<dd>ip address or name, and port of known supernode</dd> 
<dt><b>-m </b>&lt;<i>mac_address</i>&gt;</dt> 
<dd>fixed MAC address for the supernode, e.g. <br/> '-m 10:20:30:40:50:60', random otherwise</dd> 
<dt><b>-M</b></dt> 
<dd>disable MAC and IP address spoofing protection for all non-username-password-authenticating communities</dd> 
<dt><b>-V </b>&lt;<i>version_string</i>&gt;</dt> 
<dd>modify the supernode version string which is distributed to the edges and shown at their management port output, up to 19 characters</dd>
</dl> <h2>TAP DEVICE AND OVERLAY NETWORK CONFIGURATION</h2>
<dl> 
<dt><b>-c </b>&lt;<i>path</i>&gt;, <b>--communities</b>=&lt;<i>path</i>&gt;</dt> 
<dd>file containing the allowed communities and any User / Password based authentication details (See ALLOWED COMMUNITIES FILE section)</dd> 
<dt><b>-a </b>&lt;<i>net-net/n</i>&gt;, <b>--autoip</b>=&lt;net-net/n&gt;</dt> 
<dd>subnet range for auto ip address service, <br/> e.g. '-a 192.168.0.0-192.168.255.0/24', <br/> defaults to '10.128.255.0-10.255.255.0/24'</dd>
</dl> <h2>LOCAL OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>disable daemon mode (UNIX) and run in foreground.</dd> 
<dt><b>-t </b>&lt;<i>port</i>&gt;, <b>--mgmt-port</b>=&lt;<i>port</i>&gt;</dt> 
<dd>management UDP port, for multiple supernodes on a machine, defaults to 5645</dd> 
<dt><b>--management-password </b>&lt;<i>password</i>&gt;</dt> 
<dd>sets the password for access to JSON API at the management port, defaults to 'n2n'. The password has to be provided for relevant access to JSON API at the management port.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>use verbose logging</dd> 
<dt><b>-u </b>&lt;<i>UID</i>&gt;</dt> 
<dd>numeric user ID to use when privileges are dropped</dd> 
<dt><b>-g </b>&lt;<i>GID</i>&gt;</dt> 
<dd>numeric group ID to use when privileges are dropped</dd> 
<dt><b>-h</b></dt> 
<dd>shows a quick reference including all available options</dd> 
<dt><b>--help</b></dt> 
<dd>shows detailed parameter description  </dd>
</dl> <h2>ALLOWED COMMUNITIES FILE</h2>
<p>This file is a plain text file. Comments are introduced with a hash at the beginning of the line. A line that begins with an asterisk is a user authentication definition and adds an allowed user to the most recently defined community. Allowed communities can be specified with a regular expression.</p>
<p>Example community file:</p>
 <pre># List of allowed communities
mynetwork
netleo
* logan nHWum+r42k1qDXdIeH-WFKeylK5UyLStRzxofRNAgpG
* sister HwHpPrdMft+38tFDDiunUds6927t0+zhCMMkQdJafcC</pre> 
<p>More details on creating the allowed communities file are found in the Communities.md and Authentication.md documentation included with this package.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>N2N_FEDERATION</b></dt> 
<dd>set the federation name so it is not visible at the command line</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>supernode -p 7654 -v</b></dt> 
<dd>Start supernode listening on UDP port 7654 with verbose output.</dd> 
<dt><b>echo | nc -w1 -u 127.0.0.1 5645</b></dt> 
<dd>Shows the management status of a running supernode.</dd>
</dl> <h2>RESTART</h2>
<p>When supernode restarts it loses all registration information from associated edge nodes. It can take up to five minutes for the edge nodes to re-register and normal traffic flow to resume.</p> <h2>EXIT STATUS</h2>
<p>supernode is a daemon and any exit is an error</p> <h2>AUTHOR</h2>
<p>Luca Deri ( deri (at) ntop.org ), Richard Andrews ( andrews (at) ntop.org ), Don Bindner</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) edge(8) <br/> the documentation contained in the source code <br/> the extensive documentation found in n2n's <b>doc/</b> folder</p>
