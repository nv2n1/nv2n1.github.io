---

title: "transmission-daemon(1)"
name: "transmission-daemon"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-daemon/"
description: "transmission-daemon – a bittorrent client"
---

<p><code>transmission-daemon</code> – a bittorrent client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-daemon</code></td> <td><code>-h</code></td> </tr>
</table><table> <tr> <td><code>transmission-daemon</code></td> <td>[<code>-a</code> <var>x.x.x.x,...</var>] [<code>-b</code> | <code>-B</code>] [<code>-c</code> <var>directory</var>] [<code>-C</code>] [<code>-d</code>] [<code>-f</code>] [<code>-g</code> <var>directory</var>] [<code>-h</code>] [<code>-p</code> <var>port</var>] [<code>-t</code> | <code>-T</code>] [<code>-u</code> <var>username</var>] [<code>-v</code> <var>password</var>] [<code>-P</code> <var>port</var>] [<code>-m</code> | <code>-M</code>] [<code>-l</code> <var>limit</var>] [<code>-L</code> <var>limit</var>] [<code>-er</code> | <code>-ep</code> | <code>-et</code>] [<code>-utp</code> | <code>-no-utp</code>] [<code>-V</code>] [<code>-w</code> <var>download-dir</var>] [<code>-e</code> <var>logfile</var>] [<code>-x</code> <var>pid-file</var>] [<code>-log-error</code> | <code>-log-info</code> | <code>-log-debug</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>transmission-daemon</code> is a daemon-based Transmission session that can be controlled via RPC commands from transmission's web interface or <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> <code>--allowed</code> <var>x.x.x.x,...</var></dt> 
<dd>Allow RPC access to a comma-delimited whitelist of IP addresses. Wildcards can be specified in an address by using '*'. Default: &quot;127.0.0.1,::1&quot; Example: &quot;127.0.0.*,192.168.1.*&quot;</dd> 
<dt><code>-b</code> <code>--blocklist</code></dt> 
<dd>Enable peer blocklists. Transmission understands the bluetack blocklist file format. New blocklists can be added by copying them into the config-dir's &quot;blocklists&quot; subdirectory.</dd> 
<dt><code>-c</code> <code>--watch-dir</code> <var>directory</var></dt> 
<dd>Directory to watch for new .torrent files to be added. As they are added to this directory, the daemon will load them into Transmission.</dd> 
<dt><code>-C</code></dt> 
<dd>Do not watch for new .torrent files.</dd> 
<dt><code>-B</code> <code>--no-blocklist</code></dt> 
<dd>Disable blocklists.</dd> 
<dt><code>-d</code> <code>--dump-settings</code></dt> 
<dd>Dump transmission-daemon's settings to stderr.</dd> 
<dt><code>-f</code> <code>--foreground</code></dt> 
<dd>Run in the foreground and print errors to stderr.</dd> 
<dt><code>-g</code> <code>--config-dir</code> <var>directory</var></dt> 
<dd>Where to look for configuration files. This can be used to swap between using the cli, daemon, gtk, and qt clients. See https://github.com/transmission/transmission/blob/main/docs/Configuration-Files.md for more information.</dd> 
<dt><code>-er</code> <code>--encryption-required</code></dt> 
<dd>Encrypt all peer connections.</dd> 
<dt><code>-ep</code> <code>--encryption-preferred</code></dt> 
<dd>Prefer encrypted peer connections.</dd> 
<dt><code>-et</code> <code>--encryption-tolerated</code></dt> 
<dd>Prefer unencrypted peer connections.</dd> 
<dt><code>-gsr</code> <code>--global-seedratio</code> <var>ratio</var></dt> 
<dd>All torrents, unless overridden by a per-torrent setting, should seed until a specific <var>ratio</var></dd> 
<dt><code>-GSR</code> <code>--no-global-seedratio</code></dt> 
<dd>All torrents, unless overridden by a per-torrent setting, should seed regardless of ratio</dd> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Print command-line option descriptions.</dd> 
<dt><code>--incomplete-dir</code> <var>dir</var></dt> 
<dd>When adding new torrents, store their contents in <var>directory</var> until the torrent is done.</dd> 
<dt><code>--no-incomplete-dir</code></dt> 
<dd>Don't store incomplete torrents in a different directory.</dd> 
<dt><code>-i</code> <code>--bind-address-ipv4</code></dt> 
<dd>Listen for IPv4 BitTorrent connections on a specific address. Only one IPv4 listening address is allowed. Default: 0.0.0.0 (All addresses)</dd> 
<dt><code>-I</code> <code>--bind-address-ipv6</code></dt> 
<dd>Listen for IPv6 BitTorrent connections on a specific address. Only one IPv6 listening address is allowed. Default: :: (All addresses)</dd> 
<dt><code>-r</code> <code>--rpc-bind-address</code></dt> 
<dd>Listen for RPC connections on a specific address. This must be an IPv4 or IPv6 address. Only one RPC listening address is allowed. Default: 0.0.0.0 (All IPv4 addresses)</dd> 
<dt><code>--paused</code></dt> 
<dd>Pause all torrents on startup</dd> 
<dt><code>-L</code> <code>--peerlimit-global</code> <var>limit</var></dt> 
<dd>Overall peer limit. Useful on embedded systems where the default might be unsuitable. Default: 240</dd> 
<dt><code>-l</code> <code>--peerlimit-torrent</code> <var>limit</var></dt> 
<dd>Peer limit per torrent. Useful on embedded systems where the default might be unsuitable. Default: 60</dd> 
<dt><code>-m</code> <code>--portmap</code></dt> 
<dd>Enable portmapping via NAT-PMP or UPnP</dd> 
<dt><code>-M</code> <code>--no-portmap</code></dt> 
<dd>Disable portmapping</dd> 
<dt><code>-o</code> <code>--dht</code></dt> 
<dd>Enable distributed hash table (DHT).</dd> 
<dt><code>-O</code> <code>--no-dht</code></dt> 
<dd>Disable distributed hash table (DHT).</dd> 
<dt><code>-p</code> <code>--port</code> <var>port</var></dt> 
<dd>Port to open and listen for RPC requests on. Default: 9091</dd> 
<dt><code>-P</code> <code>--peerport</code> <var>port</var></dt> 
<dd>Port to listen for incoming peers on. Default: 51413</dd> 
<dt><code>-t</code> <code>--auth</code></dt> 
<dd>Require clients to authenticate themselves. This doesn't do much good unless <var>username</var> and <var>password</var> are also set.</dd> 
<dt><code>-T</code> <code>--no-auth</code></dt> 
<dd>Don't require authentication from clients.</dd> 
<dt><code>-u</code> <code>--username</code> <var>username</var></dt> 
<dd>Used for client authentication.</dd> 
<dt><code>-v</code> <code>--password</code> <var>password</var></dt> 
<dd>Used for client authentication.</dd> 
<dt><code>-V</code> <code>--version</code></dt> 
<dd>Show version number and exit</dd> 
<dt><code>--utp</code></dt> 
<dd>Enable uTP for peer connections.</dd> 
<dt><code>--no-utp</code></dt> 
<dd>Disable uTP for peer connections.</dd> 
<dt><code>-w</code> <code>--download-dir</code></dt> 
<dd>Where to store downloaded data.</dd> 
<dt><code>-e</code> <code>--logfile</code></dt> 
<dd>Where to store transmission's log messages.</dd> 
<dt><code>--log-level</code> <var>level</var></dt> 
<dd>Log level. Must be 'critical', 'error', 'warn', 'info', 'debug', or 'trace'.</dd> 
<dt><code>--log-error</code></dt> 
<dd>Deprecated. Use --log-level=error</dd> 
<dt><code>--log-info</code></dt> 
<dd>Deprecated. Use --log-level=info</dd> 
<dt><code>--log-debug</code></dt> 
<dd>Deprecated. Use --log-level=debug</dd> 
<dt><code>-x</code> <code>--pid-file</code></dt> 
<dd>Name of PID file</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>http_proxy</code></dt> 
<dd>libcurl uses this environment variable when performing tracker announces.</dd> 
<dt><code>TRANSMISSION_HOME</code></dt> 
<dd>Sets the default config-dir.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.config/transmission-daemon</dt> 
<dd>The config-dir used when neither [<code>TRANSMISSION_HOME</code>] nor [<code>-g</code>] is specified. See https://github.com/transmission/transmission/blob/main/docs/Configuration-Files.md for more information.</dd>
</dl> <h2>AUTHORS</h2>
<p>Charles Kerr, Josh Elsasser, Eric Petit, Mitchell Livingston, and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
