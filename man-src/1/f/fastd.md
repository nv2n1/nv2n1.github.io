---

title: "fastd(1)"
name: "fastd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastd/"
description: "fastd – Fast and Secure Tunnelling Daemon"
---

<p>fastd – Fast and Secure Tunnelling Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>fastd OPTION...</code></pre><h2>DESCRIPTION</h2>
<p>fastd is a very small VPN daemon which tunnels IP packets and Ethernet frames over UDP. It supports various modern encryption and authentication schemes and can be used in many different network topologies (1:1, 1:n, meshed).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Shows a help text.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Shows the fastd version.</dd> 
<dt><b>--daemon</b>, <b>-d</b></dt> 
<dd>Runs fastd in the background.</dd> 
<dt><b>--pid-file</b> &lt;filename&gt;</dt> 
<dd>Writes fastd's PID to the specified file.</dd> 
<dt><b>--status-socket</b> &lt;socket&gt;</dt> 
<dd>Configure a socket to get fastd's status.</dd> 
<dt><b>--config</b>, <b>-c</b> &lt;filename&gt;</dt> 
<dd>Loads a config file. - can be specified to read a config file from stdin. More than one config file can be loaded.</dd> 
<dt><b>--config-peer</b> &lt;filename&gt;</dt> 
<dd>Loads a config file for a single peer. The filename will be used as the peer name.</dd> 
<dt><b>--config-peer-dir</b> &lt;dir&gt;</dt> 
<dd>Loads all files from a directory as peer configs. On <b>SIGHUP</b> fastd will reload peer directories.</dd> 
<dt><b>--user</b> &lt;user&gt;</dt> 
<dd>Sets the user to run fastd as.</dd> 
<dt><b>--group</b> &lt;group&gt;</dt> 
<dd>Sets the group to run fastd as.</dd> 
<dt><b>--log-level</b> error|warn|info|verbose|debug|debug2</dt> 
<dd>Sets the stderr log level; default is <i>info</i> if no alternative log destination is configured.</dd> 
<dt><b>--syslog-level</b> error|warn|info|verbose|debug|debug2</dt> 
<dd>Sets the log level for syslog output; default is not to use syslog.</dd> 
<dt><b>--syslog-ident</b> &lt;ident&gt;</dt> 
<dd>Sets the syslog identification; default is <i>fastd</i>.</dd> 
<dt><b>--hide-ip-addresses</b></dt> 
<dd>Hides IP addresses in log output.</dd> 
<dt><b>--hide-mac-addresses</b></dt> 
<dd>Hides MAC addresses in log output.</dd> 
<dt><b>--mode</b>, <b>-m</b> tap|multitap|tun</dt> 
<dd>Sets the mode of the interface; default is TAP mode.</dd> 
<dt><b>--interface</b>, <b>-i</b> &lt;name&gt;</dt> 
<dd>Sets the name of the TUN/TAP interface to use. If not specified, default names specified by the system will be used.</dd> 
<dt><b>--mtu</b>, <b>-M</b> &lt;mtu&gt;</dt> 
<dd>Sets the MTU; must be at least 576.</dd> 
<dt><b>--bind</b>, <b>-b</b> &lt;address&gt;[:&lt;port&gt;]</dt> 
<dd>Sets the bind address. Address can be an IPv4 address or an IPv6 address, or the keyword any. IPv6 addresses must be put in square brackets. <p>By default fastd will to bind to a random port for both IPv4 and IPv6. It is currently not possible to specify an IPv6 link-local address on the command line.</p> </dd> 
<dt><b>--protocol</b>, <b>-p</b> &lt;protocol&gt;</dt> 
<dd>Sets the handshake protocol. Currently the only protocol available is <i>ec25519-fhmqvc</i>, which provides a secure authentication of peers based on public/secret keys.</dd> 
<dt><b>--method</b> &lt;method&gt;</dt> 
<dd>Sets the encryption method.</dd> 
<dt><b>--forward</b></dt> 
<dd>Enables forwarding of packets between peers; read the full documentation before use!</dd> 
<dt><b>--on-pre-up</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute before interface creation.</dd> 
<dt><b>--on-up</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute after interface creation.</dd> 
<dt><b>--on-down</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute before interface destruction.</dd> 
<dt><b>--on-post-down</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute after interface destruction.</dd> 
<dt><b>--on-connect</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute when a handshake is sent to establish a new connection.</dd> 
<dt><b>--on-establish</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute when a new connection is established.</dd> 
<dt><b>--on-disestablish</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute when a connection is lost.</dd> 
<dt><b>--on-verify</b> &lt;command&gt;</dt> 
<dd>Sets a shell command to execute to check a connection attempt by an unknown peer.</dd> 
<dt><b>--verify-config</b></dt> 
<dd>Checks the configuration and exits.</dd> 
<dt><b>--generate-key</b></dt> 
<dd>Generates a new keypair.</dd> 
<dt><b>--show-key</b></dt> 
<dd>Shows the public key corresponding to the configured secret.</dd> 
<dt><b>--machine-readable</b></dt> 
<dd>Suppresses output of explaining text in the <b>--show-key</b> and <b>--generate-key</b> commands.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>fastd</b> is available online at <i>https://gluon.readthedocs.io/</i>.</p>
<p>Additional resources can be found in the Wiki at <i>https://github.com/NeoRaider/fastd/wiki</i>.</p>
