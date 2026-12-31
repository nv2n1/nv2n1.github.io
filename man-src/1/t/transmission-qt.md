---

title: "transmission-qt(1)"
name: "transmission-qt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-qt/"
description: "transmission-qt – a bittorrent client"
---

<p><code>transmission-qt</code> – a bittorrent client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-qt</code></td> <td><code>-h</code></td> </tr>
</table><table> <tr> <td><code>transmission-qt</code></td> <td>[<code>options</code>] [<var>torrent-file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>transmission-qt</code> is a fast and easy BitTorrent client.</p>
<p>BitTorrent is a peer-to-peer file transfer protocol which uses a metainfo file (usually with the .torrent file extension) and a central tracker to distribute file data amongst a group of peers. For more information on the BitTorrent protocol see http://www.bittorrent.org/</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Show help options</dd> 
<dt><code>-g</code> <code>--config-dir</code> <var>directory</var></dt> 
<dd>Where to look for configuration files. This can be used to swap between using the cli, daemon, gtk, and qt clients. See https://github.com/transmission/transmission/blob/main/docs/Configuration-Files.md for more information.</dd> 
<dt><code>-m</code> <code>--minimized</code></dt> 
<dd>Start minimized in notification area</dd> 
<dt><code>-p</code> <code>--port</code> <var>port</var></dt> 
<dd>Port to use when connecting to an existing session</dd> 
<dt><code>-r</code> <code>--remote</code> <var>host</var></dt> 
<dd>Connect to an existing session at the specified hostname</dd> 
<dt><code>-u</code> <code>--username</code> <var>username</var></dt> 
<dd>Username to use when connecting to an existing session</dd> 
<dt><code>-v</code> <code>--version</code></dt> 
<dd>Show version number and exit</dd> 
<dt><code>-w</code> <code>--password</code> <var>password</var></dt> 
<dd>Password to use when connecting to an existing session</dd>
</dl>
<p>Multiple .torrent files may be added at startup by appending them on the command line. If <code>transmission-qt</code> is already running, the torrents will be added to the running instance.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>TRANSMISSION_HOME</code></dt> 
<dd>Sets the default config-dir.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.config/transmission</dt> 
<dd>The config-dir used when neither [<code>TRANSMISSION_HOME</code>] nor [<code>-g</code>] is specified.</dd>
</dl> <h2>AUTHORS</h2>
<p><code>transmission-qt</code> was written by Charles Kerr, Josh Elsasser, Eric Petit, Mitchell Livingston, and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
