---

title: "mpd(1)"
name: "mpd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpd/"
description: "MPD – A daemon for playing music"
---

<p>mpd – MPD documentation</p> <h2>SYNOPSIS</h2>
<pre><code>mpd [options] [CONF_FILE]</code></pre><h2>DESCRIPTION</h2>
<p>MPD is a daemon for playing music. Music is played through the configured audio output(s) (which are generally local, but can be remote). The daemon stores info about all available music, and this info can be easily searched and retrieved. Player control, info retrieval, and playlist management can all be managed remotely.</p>
<p>MPD searches for a config file in <b>$XDG_CONFIG_HOME/mpd/mpd.conf</b> then <b>~/.mpdconf</b> then <b>~/.mpd/mpd.conf</b> then <b>/etc/mpd.conf</b> or uses <b>CONF_FILE</b>.</p>
<p>Read more about MPD at &lt;http://www.musicpd.org/&gt;</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Output a brief help message.</dd>
</dl><dl> 
<dt><b>--kill</b></dt> 
<dd>Kill the currently running mpd session. The pid_file parameter must be specified in the config file for this to work.</dd>
</dl><dl> 
<dt><b>--no-config</b></dt> 
<dd>Don't read from the configuration file.</dd>
</dl><dl> 
<dt><b>--no-daemon</b></dt> 
<dd>Don't detach from console.</dd>
</dl><dl> 
<dt><b>--stderr</b></dt> 
<dd>Print messages to stderr.</dd>
</dl><dl> 
<dt><b>--systemd</b></dt> 
<dd>Used on Linux only so MPD can reliably detect whether it was started as a systemd service. Users shouldn't use this switch on the command line.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Verbose logging.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print version information.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><b>$XDG_CONFIG_HOME/mpd/mpd.conf</b></b></dt> 
<dd>User configuration file (usually <b>~/.config/mpd/mpd.conf</b>).</dd> 
<dt><b><b>/etc/mpd.conf</b></b></dt> 
<dd>Global configuration file.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-mpd-conf/">mpd.conf</a>(5)</b>, <b><a href="/docs/linux/man/1-mpc/">mpc</a>(1)</b></p> <h2>BUGS</h2>
<p>If you find a bug, please report it at &lt;https://github.com/MusicPlayerDaemon/MPD/issues/&gt;</p> <h2>Author</h2>
<p>Max Kellermann</p> <h2>Copyright</h2>
<p>2003-2025 The Music Player Daemon Project</p>
