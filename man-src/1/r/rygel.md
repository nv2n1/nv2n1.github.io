---

title: "rygel(1)"
name: "rygel"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rygel/"
description: "rygel – a collection of DLNA/UPnP AV services"
---

<p>rygel – a collection of DLNA/UPnP AV services</p> <h2>SYNOPSIS</h2>
<pre><code>rygel [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>rygel</b> is a home media solution that allows you to easily share audio, video and pictures, and control of media player on your home network. In technical terms it is both a UPnP AV MediaServer and MediaRenderer implemented through a plug-in mechanism. Interoperability with other devices in the market is achieved by conformance to very strict requirements of DLNA and on the fly conversion of media to format that client devices are capable of handling.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--version</b></p>
<p>Show version of program.</p>
<p><b>-n</b>, <b>--network-interface=</b><b></b><i>INTERFACE</i></p>
<p>Set the network interfaces rygel listens on. Can be used multiple times for to configure multiple interfaces. <b>INTERFACE</b> can be an IP, a device name or an ESSID (Linux only).</p>
<p><b>-p</b>, <b>--port=</b><b></b><i>PORT</i></p>
<p>Set the listen-port.</p>
<p><b>-t</b>, <b>--disable-transcoding</b></p>
<p>Disable any transcoding.</p>
<p><b>-U</b>, <b>--disallow-upload</b></p>
<p>Disable uploading of media files via UPnP.</p>
<p><b>-D</b>, <b>--disallow-deletion</b></p>
<p>UPnP clients are not allowed to delete media files on the server.</p>
<p><b>-g</b>, <b>--log-level=</b><b></b><i>LEVEL</i></p>
<p>Comma-separated list of <i>DOMAIN</i>:<i>LEVEL</i> pairs, allowing to set the log level individually for each domain, where <i>DOMAIN</i> is eiher <b>&quot;*&quot;</b>, &quot;<b>rygel</b>&quot; or the name of a plugin. Allowed log levels are 1=critical, 2=error, 3=warning, 4=message/info, 5=debug.</p>
<p><b>-u</b>, <b>--plugin-path=</b><b></b><i>PATH</i></p>
<p>Set the plugin search path.</p>
<p><b>-e</b>, <b>--engine-path=</b><b></b><i>ENGINE_PATH</i></p>
<p>Set the media streaming and transcoding engine search path.</p>
<p><b>-d</b>, <b>--disable-plugin=</b><b></b><i>PLUGIN_NAME</i></p>
<p>Disable the plugin <i>PLUGIN_NAME</i>.</p>
<p><b>-i</b>, <b>--title=</b><b></b><i>PLUGIN_NAME</i><b>:</b><b></b><i>TITLE</i></p>
<p>Set the title of plugin <i>PLUGIN_NAME</i> to <i>TITLE</i> You can use this option more than once for every plugin you want to set the name of.</p>
<p><b>-o</b>, <b>--plugin-option=</b><b></b><i>PLUGIN_NAME</i><b>:</b> <b></b><i>OPTION</i><b>:</b><b></b><i>VALUE1[,VALUE2,...]</i></p>
<p>Set options for a plugin.</p>
<p><b>-P</b>, <b>--disable-upnp</b></p>
<p>Disable advertisement via UPnP and set rygel into streaming-only mode.</p>
<p><b>-c</b>, <b>--config=</b><b></b><i>CONFIG_FILE</i></p>
<p>Use <i>CONFIG_FILE</i> instead of ${XDG_CONFIG_DIR}/rygel.conf.</p>
<p><b>-s</b>, <b>--shutdown</b></p>
<p>Shutdown a currently running instance of rygel</p>
<p><b>-r</b>, <b>--replace</b></p>
<p>Replace the currently running instance of rygel with this instance. Short for <b>rygel -s &amp;&amp; rygel</b></p> <h2>FILES</h2>
<p>/etc/rygel.conf</p>
<p>The system-wide configuration file to control the behaviour of rygel. See <b><a href="/docs/linux/man/5-rygel-conf/">rygel.conf</a></b>(5) for further details.</p>
<p>${XDG_CONFIG_DIR}/rygel.conf</p>
<p>The per-user configuration file to control the behaviour of rygel. See <b><a href="/docs/linux/man/5-rygel-conf/">rygel.conf</a></b>(5) for further details.</p>
<p>${XDG_CONFIG_DIR}/Rygel/*.xml</p>
<p>Cached UPnP device description files.</p> <h2>ENVIRONMENT</h2>
<p><b>RYGEL_DISABLE_UPNP</b></p>
<p>Disable advertisement via UPnP and set rygel into streaming-only mode.</p>
<p><b>RYGEL_IFACE</b></p>
<p>Set the network interfaces to bind to.</p>
<p><b>RYGEL_PORT</b></p>
<p>Define the network port to bind to.</p>
<p><b>RYGEL_DISABLE_TRANSCODING</b></p>
<p>Disable transcoding globally.</p>
<p><b>RYGEL_LOG</b></p>
<p>Set the log level of rygel.</p>
<p><b>RYGEL_PLUGIN_PATH</b></p>
<p>Set the plugin search path of rygel.</p>
<p><b>RYGEL_ENGINE_PATH</b></p>
<p>Set the media streaming and transcoding engine search path for rygel.</p>
<p><b>RYGEL_MEDIA_ENGINE</b></p>
<p>Set a specific media streaming engine to pick up from the media engine search path.</p>
<p><b>RYGEL_DISABLE_UPLOAD</b></p>
<p>Disable media file upload via UPnP.</p>
<p><b>RYGEL_DISABLE_DELETION</b></p>
<p>Disable remote file deletion via UPnP.</p>
<p><b>RYGEL_PLUGIN_TIMEOUT</b></p>
<p>Set the time-out for finding the plugins. Useful to increase when running inside valgrind.</p>
<p><b>RYGEL_DATABASE_DEBUG</b></p>
<p>If set to 1, the database library will print the used SQL statements.</p>
<p>Also for every plugin you can set the following environment variables:</p>
<p><b>RYGEL_PLUGIN_NAME_TITLE</b></p>
<p>Set the title of the plugin.</p>
<p><b>RYGEL_PLUGIN_NAME_ENABLED</b></p>
<p>Enable or disable the plugin.</p> <h2>BUGS</h2>
<p>The BTS can be found at <b>https://gitlab.gnome.org/GNOME/rygel/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-rygel-conf/">rygel.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p><b>Jens Georg</b> &lt;mail@jensge.org&gt;</p>
<p>Wrote this manpage.</p>
