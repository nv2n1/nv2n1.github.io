---

title: "transmission-gtk(1)"
name: "transmission-gtk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-gtk/"
description: "transmission-gtk – a bittorrent client"
---

<p><code>transmission-gtk</code> – a bittorrent client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-gtk</code></td> <td><code>-</code>?</td> </tr>
</table><table> <tr> <td><code>transmission-gtk</code></td> <td>[<code>-pqm</code>] [<var>torrent-file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>transmission-gtk</code> is a fast and easy BitTorrent client.</p>
<p>BitTorrent is a peer-to-peer file transfer protocol which uses a metainfo file (usually with the .torrent file extension) and a central tracker to distribute file data amongst a group of peers. For more information on the BitTorrent protocol see http://www.bittorrent.org/</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-</code>? <code>--help</code></dt> 
<dd>Show help options</dd> 
<dt><code>-p</code> <code>--paused</code></dt> 
<dd>Start with all torrents paused</dd> 
<dt><code>-m</code> <code>--minimized</code></dt> 
<dd>Start minimized in notification area</dd> 
<dt><code>-g</code> <code>--config-dir</code> <var>directory</var></dt> 
<dd>Where to look for configuration files. This can be used to swap between using the cli, daemon, gtk, and qt clients. See https://github.com/transmission/transmission/blob/main/docs/Configuration-Files.md for more information.</dd>
</dl>
<p>Multiple .torrent files may be added at startup by appending them on the command line. If <code>transmission-gtk</code> is already running, the torrents will be added to the running instance.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>TRANSMISSION_HOME</code></dt> 
<dd>Sets the default config-dir.</dd> 
<dt><code>http_proxy</code></dt> 
<dd>libcurl uses this environment variable when performing tracker announces. If set, this overrides the GNOME proxy preferences.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.config/transmission</dt> 
<dd>The config-dir used when neither [<code>TRANSMISSION_HOME</code>] nor [<code>-g</code>] is specified.</dd>
</dl> <h2>AUTHORS</h2>
<p><code>transmission-gtk</code> was written by Charles Kerr, Josh Elsasser, Eric Petit, Mitchell Livingston, and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
