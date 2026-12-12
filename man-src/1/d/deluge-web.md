---

title: "deluge-web(1)"
name: "deluge-web"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deluge-web/"
description: "deluge-web – a bittorrent client ajax web interface"
---

<p> deluge-web &#8211; a bittorrent client ajax web interface</p>
<h2>SYNOPSIS</h2>
<p> <code>deluge-web [options]</code> </p>
<h2>DESCRIPTION</h2>
<p> Deluge utilizes a client/server model, with &#8216;deluged&#8217; being the daemon process and &#8216;deluge-web&#8217; being used to launch an ajax web based user-interface. </p>
<p> The default password is &#8216;deluge&#8217;. </p>
<h2>OPTIONS</h2>
<h3>General Options</h3>
<dl>
<dt><code>-c&nbsp;</code><i>path</i>,&nbsp;<code>--config=</code><i>path</i></dt>
<dd> Set the config directory location. </dd>
</dl>
<h3>Web Options</h3>
<dl>
<dt><code>-b&nbsp;</code><i>path</i>,&nbsp;<code>--base=</code><i>path</i></dt>
<dd> Set the base path that the web ui is running on (proxying)</dd>
<dt><code>-f, --fork</code></dt>
<dd> Fork the web interface process into the background</dd>
<dt><code>-p&nbsp;</code><i>port</i>,&nbsp;<code>--port=</code><i>port</i></dt>
<dd> Sets the port to be used for the webserver</dd>
<dt><code>--profile</code></dt>
<dd> Profile the webserver code</dd>
<dt><code>--no-ssl</code></dt>
<dd> Forces the webserver to disable ssl</dd>
<dt><code>--ssl</code></dt>
<dd> Forces the webserver to use ssl </dd>
</dl>
<h3>Logging Options</h3>
<dl>
<dt><code>-l&nbsp;</code><i>file</i>,&nbsp;<code>--logfile=</code><i>file</i></dt>
<dd> Output to designated logfile instead of stdout</dd>
<dt><code>-L&nbsp;</code><i>loglevel</i>,&nbsp;<code>--loglevel=</code><i>loglevel</i></dt>
<dd> Set the log level (default is error): <code>none, info, warning, error, critical, debug</code></dd>
<dt><code>-q, --quiet</code></dt>
<dd> Sets the log level to &#8216;none&#8217;, same as `-L none` </dd>
</dl>
<h3>Help Options</h3>
<dl>
<dt><code>-v, --version</code></dt>
<dd> Show program&#8217;s version number and exit.</dd>
<dt><code>-h, --help</code></dt>
<dd> Show help message and exit. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-deluge/">deluge</a>(1),</code> <code><a href="/docs/linux/man/1-deluged/">deluged</a>(1),</code> <code><a href="/docs/linux/man/1-deluge-console/">deluge-console</a>(1)</code> </p>
<h2>AUTHORS</h2>
<p> <code>Deluge Team: <a rel="nofollow" href="http://www.deluge-torrent.org">http://www.deluge-torrent.org</a></code> </p>
