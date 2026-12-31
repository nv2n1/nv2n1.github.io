---

title: "transmission-cli(1)"
name: "transmission-cli"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-cli/"
description: "transmission-cli – a bittorrent client"
---

<p><code>transmission-cli</code> – a bittorrent client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-cli</code></td> <td><code>-h</code> <br/> <table> <tr> <td><code>transmission-cli</code></td> <td>[<code>-b</code> | <code>-B</code>] [<code>-d</code> <var>number</var> | <code>-D</code>] [<code>-er</code> | <code>-ep</code> | <code>-et</code>] [<code>-f</code> <var>script</var>] [<code>-g</code> <var>directory</var>] [<code>-h</code>] [<code>-m</code> | <code>-M</code>] [<code>-p</code> <var>port</var>] [<code>--tos</code> <var>tos</var>] [<code>-u</code> <var>number</var> | <code>-U</code>] [<code>-v</code>] [<code>-w</code> <var>directory</var>] <var>torrent-file</var></td> </tr> </table> </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>transmission-cli</code> program is a lightweight, command-line BitTorrent client with scripting capabilities.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code> <code>--blocklist</code></dt> 
<dd>Enable peer blocklists. Transmission understands the bluetack blocklist file format. New blocklists can be added by copying them into the config-dir's &quot;blocklists&quot; subdirectory.</dd> 
<dt><code>-B</code> <code>--no-blocklist</code></dt> 
<dd>Disable blocklists.</dd> 
<dt><code>-d</code> <code>--downlimit</code> <var>number</var></dt> 
<dd>Set the maximum download speed in KB/s</dd> 
<dt><code>-D</code> <code>--no-downlimit</code></dt> 
<dd>Don't limit the download speed</dd> 
<dt><code>-er</code> <code>--encryption-required</code></dt> 
<dd>Encrypt all peer connections.</dd> 
<dt><code>-ep</code> <code>--encryption-preferred</code></dt> 
<dd>Prefer encrypted peer connections.</dd> 
<dt><code>-et</code> <code>--encryption-tolerated</code></dt> 
<dd>Prefer unencrypted peer connections.</dd> 
<dt><code>-f</code> <code>--finish</code> <var>script</var></dt> 
<dd>Set a script to run when the torrent finishes</dd> 
<dt><code>-g</code> <code>--config-dir</code> <var>directory</var></dt> 
<dd>Where to look for configuration files. This can be used to swap between using the cli, daemon, gtk, and qt clients. See https://github.com/transmission/transmission/blob/main/docs/Configuration-Files.md for more information.</dd> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Prints a short usage summary.</dd> 
<dt><code>-m</code> <code>--portmap</code></dt> 
<dd>Enable portmapping via NAT-PMP or UPnP</dd> 
<dt><code>-M</code> <code>--no-portmap</code></dt> 
<dd>Disable portmapping</dd> 
<dt><code>-p</code> <code>--port</code> <var>port</var></dt> 
<dd>Set the port to listen for incoming peers. (Default: 51413)</dd> 
<dt><code>--tos</code> <var>tos</var></dt> 
<dd> <pre>Use a ToS or DSCP name to set the peer socket service type for
local router-based traffic shaping. Valid values are a decimal
value 0-255, or any of these DSCP strings:</pre> <p>“af11”, “af12”, “af13”, “af21”, “af22”, “af23”, “af31”, “af32”, “af33”, “af41”, “af42”, “af43”, “cs0”, “cs1”, “cs2”, “cs3”, “cs4”, “cs5”, “cs6”, “cs7”, “ef”, “le” These ToS keys are deprecated and will be removed in the future: “default”, “lowcost”, “lowdelay,” “reliability”, “throughput”</p> </dd> 
<dt><code>-u</code> <code>--uplimit</code> <var>number</var></dt> 
<dd>Set the maximum upload speed in KB/s</dd> 
<dt><code>-U</code> <code>--no-uplimit</code></dt> 
<dd>Don't limit the upload speed</dd> 
<dt><code>-v</code> <code>--verify</code></dt> 
<dd>Verify the torrent's downloaded data.</dd> 
<dt><code>-w</code> <code>--download-dir</code> <var>directory</var></dt> 
<dd>Where to save downloaded data.</dd>
</dl> <h2>SIGNALS</h2>
<p>In addition to these options, sending <code>transmission-cli</code> a SIGHUP signal will contact the tracker for more peers.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>TRANSMISSION_HOME</code></dt> 
<dd>Sets the default config-dir.</dd> 
<dt><code>http_proxy</code></dt> 
<dd>libcurl uses this environment variable when performing tracker announces.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.config/transmission</dt> 
<dd>Directory where <code>transmission-cli</code> keeps torrent information for future seeding and resume operations.</dd>
</dl> <h2>AUTHORS</h2>
<p>The <code>transmission-cli</code> program was written by Eric Petit, Josh Elsasser, Charles Kerr, Mitchell Livingston, and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
