---

title: "mpdscribble(1)"
name: "mpdscribble"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpdscribble/"
description: "mpdscribble – A Music Player Daemon (MPD) client which submits information about tracks being played to a scrobbler (e.g. last.fm)."
---

<p>mpdscribble – A Music Player Daemon (MPD) client which submits information about tracks being played to a scrobbler (e.g. last.fm).</p> <h2>SYNOPSIS</h2>
<pre><code>mpdscribble [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mpdscribble</b> is a client for MPD, the Music Player Daemon. mpdscribble connects to an MPD running on the local network and works in parallel with other MPD clients on the network.</p>
<p>By default it will get the hostname and port for mpd from the MPD_HOST and MPD_PORT environment variables. mpdscribble will use localhost:6600 if those are not set. The hostname and port can also be specified in the configuration file or on the command line.</p>
<p>$ mpdscribble --host myhost --port=12345</p>
<p>Values specified on the command line override values from the configuration file or environment variables.</p>
<p>If you want to use mpdscribble with a password-protected MPD, set the environment variable MPD_HOST to password@host, or specify the host in the configuration file similarly.</p>
<p>On submission failure, mpdscribble waits for some time then retries. Sending a USR1 signal to a running mpdscribble process makes it submit immediately.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>--no-daemon</b></dt> 
<dd>Don't daemonize mpdscribble, run it in foreground.</dd> 
<dt><b>--pidfile FILE</b></dt> 
<dd>Write the process id to this file.</dd> 
<dt><b>--daemon-user USERNAME</b></dt> 
<dd>Change to this system user after daemonization.</dd> 
<dt><b>--log FILE</b></dt> 
<dd>Specify log file. The special value &quot;syslog&quot; makes mpdscribble use the local syslog daemon (which is the default). &quot;-&quot; means log to stderr.</dd> 
<dt><b>--conf FILE</b></dt> 
<dd>Read configuration options from file. /etc/mpdscribble.conf is used by default (if --sysconfdir=/etc).</dd> 
<dt><b>--host [PASSWORD@]HOSTNAME</b></dt> 
<dd>Specify host protected by password. To connect via Unix Domain Socket, specify an absolute path here.</dd> 
<dt><b>--port PORT</b></dt> 
<dd>Specify which port the MPD listens on.</dd> 
<dt><b>--proxy URL</b></dt> 
<dd>HTTP proxy URL.</dd> 
<dt><b>--verbose LEVEL</b></dt> 
<dd>Specify how verbosely mpdscribble should log. Possible values are 0 to 3, defaulting to 1.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>mpdscribble looks for its configuration file in the following order: $XDG_CONFIG_HOME/mpdscribble/mpdscribble.conf, ~/.config/mpdscribble/mpdscribble.conf, ~/.mpdscribble/mpdscribble.conf, /etc/mpdscribble.conf (if --sysconfdir=/etc) but this can be overridden by specifying an alternate configuration file using the command line option --conf.</p>
<p>Supported configuration options:</p>
<dl> 
<dt><b>pidfile = FILE</b></dt> 
<dd>Write the process id to this file.</dd> 
<dt><b>log = FILE</b></dt> 
<dd>The file to which mpdscribble should output debugging information. The special value &quot;syslog&quot; makes mpdscribble use the local syslog daemon (which is the default). &quot;-&quot; means log to stderr.</dd> 
<dt><b>host = [PASSWORD@]HOSTNAME</b></dt> 
<dd>The host running MPD, possibly protected by a password. To connect via Unix Domain Socket, specify an absolute path here.</dd> 
<dt><b>port = PORT</b></dt> 
<dd>The port that the MPD listens on and mpdscribble should try to connect to.</dd> 
<dt><b>proxy = URL</b></dt> 
<dd>HTTP proxy URL.</dd> 
<dt><b>verbose = 0, 1, 2, 3</b></dt> 
<dd>How verbose mpdscribble's logging should be. Default is 1. &quot;0&quot; means log only critical errors (e.g. &quot;out of memory&quot;); &quot;1&quot; also logs non-critical errors (e.g. &quot;server unreachable&quot;); &quot;2&quot; logs informational messages (e.g. &quot;new song&quot;); &quot;3&quot; prints a lot of debugging messages.</dd>
</dl> <h2>SCROBBLERS</h2>
<p>These options are followed by at least one scrobbler section (choose a unique section name like &quot;libre.fm&quot; which only appears in the log file; the name &quot;mpdscribble&quot; is reserved).</p>
<dl> 
<dt><b>file = PATH</b></dt> 
<dd>Log to a file instead of submitting the songs to an AudioScrobbler server.</dd> 
<dt><b>url = URL</b></dt> 
<dd>The handshake URL of the scrobbler. Example: &quot;https://post.audioscrobbler.com/&quot;, &quot;http://turtle.libre.fm/&quot;</dd> 
<dt><b>username = USERNAME</b></dt> 
<dd>Your audioscrobbler username.</dd> 
<dt><b>password = MD5SUM</b></dt> 
<dd>Your Last.fm password, either cleartext or its MD5 sum.</dd> 
<dt><b>journal = FILE</b></dt> 
<dd>The file where mpdscribble should store its journal in case you do not have a connection to the scrobbler. This option used to be called &quot;cache&quot;. It is optional.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/mpdscribble.conf</i></p>
<p>The system wide configuration file.</p>
<p><i>~/.config/mpdscribble/mpdscribble.conf</i></p>
<p>Per user configuration file.</p>
<p><i>/var/cache/mpdscribble/mpdscribble.cache</i></p>
<p>The system wide Last.fm cache file.</p>
<p><i>~/.cache/mpdscribble/mpdscribble.cache</i></p>
<p>Per user Last.fm cache file.</p>
<p><i>/var/log/mpdscribble/mpdscribble.log</i></p>
<p>The system wide log file.</p>
 <h2>BUGS</h2>
<p>File permissions on cache/log file may be insecure by default.</p>
<p>Please report new bugs to the MPD bug tracker: http://www.musicpd.org/mantis</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mpd/">mpd</a></b>(1), <b><a href="/docs/linux/man/1-mpc/">mpc</a></b>(1)</p>
