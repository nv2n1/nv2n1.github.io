---

title: "transmission-daemon(1)"
name: "transmission-daemon"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-daemon/"
description: "transmission-daemon – a bittorrent client"
---

<p> <code>transmission-daemon</code> &#8211; a bittorrent client</p>
<h2>SYNOPSIS</h2>
<p> -words <code>transmission-daemon</code> &#8211;<code>h</code><br/>
<code>transmission-daemon</code> [-<code>a </code><i>x.x.x.x,&#8230;</i> ] [-<code>b | B</code> ] [-<code>c </code><i>directory</i> ] [-<code>C</code> ] [-<code>d</code> ] [-<code>f</code> ] [-<code>g </code><i>directory</i> ] [-<code>h</code> ] [-<code>p </code><i>port</i> ] [-<code>t | T</code> ] [-<code>u </code><i>username</i> ] [-<code>v </code><i>password</i> ] [-<code>P </code><i>port</i> ] [-<code>m | M</code> ] [-<code>l </code><i>limit</i> ] [-<code>L </code><i>limit</i> ] [-<code>er | ep | et</code> ] [-<code>utp | no-utp</code> ] [-<code>V</code> ] [-<code>w </code><i>download-dir</i> ] [-<code>e </code><i>logfile</i> ] [-<code>log-error | log-info | log-debug</code> ]</p>
<h2>DESCRIPTION</h2>
<p> <code>transmission-daemon</code> is a daemon-based Transmission session that can be controlled via RPC commands from transmission&#8217;s web interface or transmission-remote1.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-a --allowed </code><i>x.x.x.x,&#8230;</i></dt>
<dd> Allow RPC access to a comma-delimited whitelist of IP addresses. Wildcards can be specified in an address by using &#8216;*&#8217;. Default: &quot;127.0.0.1&quot; Example: &quot;127.0.0.*,192.168.1.*&quot;</dd>
<dt><code>-b --blocklist</code></dt>
<dd> Enable peer blocklists. Transmission understands the bluetack blocklist file format. New blocklists can be added by copying them into the config-dir&#8217;s &quot;blocklists&quot; subdirectory.</dd>
<dt><code>-c </code><i>directory</i></dt>
<dd> Directory to watch for new .torrent files to be added. As they are added to this directory, the daemon will load them into Transmission.</dd>
<dt><code>-C</code></dt>
<dd> Do not watch for new .torrent files.</dd>
<dt><code>-B --no-blocklist</code></dt>
<dd> Disble blocklists.</dd>
<dt><code>-d</code></dt>
<dd> Dump transmission-daemon&#8217;s settings to stderr.</dd>
<dt><code>-f --foreground</code></dt>
<dd> Run in the foreground and print errors to stderr.</dd>
<dt><code>-g --config-dir </code><i>directory</i></dt>
<dd> Where to look for configuration files. This can be used to swap between using the cli, daemon, gtk, and qt clients. See <a rel="nofollow" href="http://trac.transmissionbt.com/wiki/ConfigFiles">http://trac.transmissionbt.com/wiki/ConfigFiles</a> for more information.</dd>
<dt><code>-er --encryption-required</code></dt>
<dd> Encrypt all peer connections.</dd>
<dt><code>-ep --encryption-preferred</code></dt>
<dd> Prefer encrypted peer connections.</dd>
<dt><code>-et --encryption-tolerated</code></dt>
<dd> Prefer unencrypted peer connections.</dd>
<dt><code>-gsr --global-seedratio </code><i>ratio</i></dt>
<dd> All torrents, unless overridden by a per-torrent setting, should seed until a specific <i>ratio</i></dd>
<dt><code>-GSR --no-global-seedratio</code></dt>
<dd> All torrents, unless overridden by a per-torrent setting, should seed regardless of ratio</dd>
<dt><code>-h --help</code></dt>
<dd> Print command-line option descriptions.</dd>
<dt><code>--incomplete-dir </code><i>dir</i></dt>
<dd> When adding new torrents, store their contents in <i>directory</i> until the torrent is done.</dd>
<dt><code>--no-incomplete-dir</code></dt>
<dd> Don&#8217;t store incomplete torrents in a different directory.</dd>
<dt><code>-i --bind-address-ipv4</code></dt>
<dd> Listen for IPv4 BitTorrent connections on a specific address. Only one IPv4 listening address is allowed. Default: 0.0.0.0 (All addresses)</dd>
<dt><code>-I --bind-address-ipv6</code></dt>
<dd> Listen for IPv6 BitTorrent connections on a specific address. Only one IPv6 listening address is allowed. Default: :: (All addresses)</dd>
<dt><code>-r --rpc-bind-address</code></dt>
<dd> Listen for RPC connections on a specific address. This must be an IPv4 address. Only one RPC listening address is allowed. Default: 0.0.0.0 (All addresses)</dd>
<dt><code>--paused</code></dt>
<dd> Pause all torrents on startup</dd>
<dt><code>-L --peerlimit-global </code><i>limit</i></dt>
<dd> Overall peer limit. Useful on embedded systems where the default might be unsuitable. Default: 240</dd>
<dt><code>-l --peerlimit-torrent </code><i>limit</i></dt>
<dd> Peer limit per torrent. Useful on embedded systems where the default might be unsuitable. Default: 60</dd>
<dt><code>-m --portmap</code></dt>
<dd> Enable portmapping via NAT-PMP or UPnP</dd>
<dt><code>-M --no-portmap</code></dt>
<dd> Disable portmapping</dd>
<dt><code>-o --dht</code></dt>
<dd> Enable distributed hash table (DHT).</dd>
<dt><code>-O --no-dht</code></dt>
<dd> Disable distribued hash table (DHT).</dd>
<dt><code>-p --port </code><i>port</i></dt>
<dd> Port to open and listen for RPC requests on. Default: 9091</dd>
<dt><code>-P, -peerport </code><i>port</i></dt>
<dd> Port to listen for incoming peers on. Default: 51413</dd>
<dt><code>-t --auth</code></dt>
<dd> Require clients to authenticate themselves. This doesn&#8217;t do much good unless <i>username</i> and <i>password</i> are also set.</dd>
<dt><code>-T --no-auth</code></dt>
<dd> Don&#8217;t require authentication from clients.</dd>
<dt><code>-u --username </code><i>username</i></dt>
<dd> Used for client authentication.</dd>
<dt><code>-v --password </code><i>password</i></dt>
<dd> Used for client authentication.</dd>
<dt><code>-V --version</code></dt>
<dd> Show version number and exit</dd>
<dt><code>--utp</code></dt>
<dd> Enable uTP for peer connections.</dd>
<dt><code>--no-utp</code></dt>
<dd> Disable uTP for peer connections.</dd>
<dt><code>-w --download-dir</code></dt>
<dd> Where to store downloaded data.</dd>
<dt><code>-e --logfile</code></dt>
<dd> Where to store transmission&#8217;s log messages.</dd>
<dt><code>--log-error</code></dt>
<dd> Show error messages</dd>
<dt><code>--log-info</code></dt>
<dd> Show error and info messages</dd>
<dt><code>--log-debug</code></dt>
<dd> Show error, info, and debug messages</dd></dl>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>http_proxy</code></dt>
<dd> libcurl uses this environment variable when performing tracker announces.</dd>
<dt><code>TRANSMISSION_HOME</code></dt>
<dd> Sets the default config-dir.</dd></dl>
<h2>FILES</h2>
<dl>
<dt><code>~/.config/transmission-daemon</code></dt>
<dd> The config-dir used when neither [<code>TRANSMISSION_HOME</code> ] nor [-<code>g</code> ] is specified. See <a rel="nofollow" href="http://trac.transmissionbt.com/wiki/ConfigFiles">http://trac.transmissionbt.com/wiki/ConfigFiles</a> for more information.</dd></dl>
<h2>AUTHORS</h2>
<p> An -nosplit An Jordan Lee , An Josh Elsasser , An Eric Petit , and An Mitchell Livingston .</p>
<h2>SEE ALSO</h2>
<p> transmission-create1, transmission-daemon1, transmission-edit1, transmission-gtk1, transmission-qt1, transmission-remote1, transmission-show1 </p>
<p> <a rel="nofollow" href="http://www.transmissionbt.com/">http://www.transmissionbt.com/</a> </p>
