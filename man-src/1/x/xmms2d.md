---

title: "xmms2d(1)"
name: "xmms2d"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmms2d/"
description: "xmms2d – XMMS2 daemon which handles the playback of music and storage of music metadata"
---

<p>xmms2d – XMMS2 daemon which handles the playback of music and storage of music metadata</p> <h2>SYNOPSIS</h2>
<pre><code>xmms2d [-v|-q] [-p dir] [-o plugin] [-i url] [-c file] [-s fd] [--yes-run-as-root]
xmms2d -?
xmms2d -V</code></pre><h2>DESCRIPTION</h2>
<p>XMMS2 is a redesign of the XMMS (http://legacy.xmms2.org) music player. It features a client-server model, allowing multiple (even simultaneous!) user interfaces, both textual and graphical. All common audio formats are supported using plugins. On top of this, there is a flexible media library to organise your music.</p>
<p><b>xmms2d</b> is the daemon through which XMMS2 clients playback and manage music. A client library provided allows third parties to easily write XMMS2 clients, especially using the Python and Ruby bindings.</p>
<p><b>xmms2d</b> uses a three part method to playback music. Music is accessed from disk or network using a transport plugin, the data is then passed on to a decoder plugin which decodes the audio into a form that can be played back by an output plugin.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Decrease verbosity.</dd> 
<dt><b>-p </b><i>dir</i><b>, --plugindir=</b><i>dir</i></dt> 
<dd>Use plugin directory <i>dir</i>.</dd> 
<dt><b>-o </b><i>plugin</i><b>, --output=</b><i>plugin</i></dt> 
<dd>Use output plugin <i>plugin</i>.</dd> 
<dt><b>-i </b><i>url</i><b>, --ipc-socket=</b><i>url</i></dt> 
<dd>Listen to socket at <i>url</i>. Multiple sockets can be specified separated by <b>;</b>-characters. See section <b>IPC SOCKET</b>.</dd> 
<dt><b>-c </b><i>file</i><b>, --conf=</b><i>file</i></dt> 
<dd>Use configuration file <i>file</i>.</dd> 
<dt><b>-s </b><i>fd</i><b>, --status-fd=</b><i>fd</i></dt> 
<dd>Write to filedescriptor <i>fd</i> when started. This can be used to wait until inter-process communication (IPC) is up, as for instance <b><a href="/docs/linux/man/1-xmms2-launcher/">xmms2-launcher</a></b>(1) does.</dd> 
<dt><b>--yes-run-as-root</b></dt> 
<dd>Allow <b>xmms2d</b> to be run as root.</dd>
</dl> <h3>Getting help</h3>
<dl> 
<dt><b>-h, -?, --help</b></dt> 
<dd>Display basic help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>IPC SOCKET</h2>
<p>XMMS2 clients use IPC sockets to communicate with <b>xmms2d</b>. These IPC sockets are specified in an URL based format with three possible transport methods: unix, tcp, and tcp6.</p>
<p>The TCP methods allow clients to connect over IPv4 and IPv6 to <b>xmms2d</b> and therefore allow remote control of XMMS2. A typical IPC socket url using TCP is <i>tcp://127.0.0.1:9667</i>.</p>
<p>The UNIX transport method is for local clients only and creates a file through which XMMS2 clients can access <b>xmms2d</b>. A typical IPC socket path using the UNIX transport is <i>unix:///tmp/xmms-ipc-foobar</i>.</p> <h2>FILES</h2>
<p>Below <i>CONFDIR</i> is <i>$XDG_CONFIG_HOME/xmms2</i> on UNIX if the <b>XDG_CONFIG_HOME</b>-environment variable is set. Otherwise it is <i>$HOME/.config/xmms2</i> (UNIX except Darwin), or <i>$HOME/Library/xmms2</i> (Darwin). On Win32 it is <i>%APPDATA%/xmms2</i>.</p>
<dl> 
<dt><i>CONFDIR/xmms2.conf</i></dt> 
<dd>An XML formatted configuration file that allows changing the settings of <b>xmms2d</b>.</dd> 
<dt><i>CONFDIR/startup.d/</i></dt> 
<dd>A directory populated with programs that are run when <b>xmms2d</b> is executed. An alternative location can be specified in the configuration file.</dd> 
<dt><i>CONFDIR/shutdown.d/</i></dt> 
<dd>A directory populated with programs that are run when <b>xmms2d</b> is shutdown correctly. An alternative location can be specified in the configuration file.</dd> 
<dt><i>CONFDIR/medialib.db</i></dt> 
<dd>An <b><a href="/docs/linux/man/1-sqlite3/">sqlite3</a></b>(1) database that includes information about each song that has been added the the XMMS2 media library. An alternative location can be specified in the configuration file.</dd> 
<dt><i>CONFDIR/bindata/</i></dt> 
<dd>A directory that contains files with binary data entrusted to the XMMS2 media library, such as cover art. An alternative location can be specified in the configuration file.</dd> 
<dt><i>/tmp/xmms-ipc-USER</i></dt> 
<dd>The typical location for the UNIX IPC Socket. Here <i>USER</i> is the name of the user that executed <b>xmms2d</b>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>The path where the XMMS2 configuration files and resources are located.</dd> 
<dt><b>XMMS_PATH</b></dt> 
<dd>The url of the first socket that <b>xmms2d</b> listens to. This environment variable is set for programs in the startup and shutdown directories.</dd> 
<dt><b>XMMS_PATH_FULL</b></dt> 
<dd>A <b>;</b>-seperated list of paths to which <b>xmms2d</b> listens. This environment variable is set for programs in the startup and shutdown directories.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xmms2/">xmms2</a></b>(1), <b><a href="/docs/linux/man/1-xmms2-launcher/">xmms2-launcher</a></b>(1), <b>http://xmms2.org/</b>.</p> <h2>HISTORY</h2>
<p>The XMMS2 Project was started by Tobias Rundström and Anders Waldenborg. It is developed by a small group of contributers from all over the world.</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Alexander Botero-Lowry &lt;alex@foxybanana.com&gt;. It was reformatted and slightly extended by Erik Massop &lt;e.massop@hccnet.nl&gt;.</p>
