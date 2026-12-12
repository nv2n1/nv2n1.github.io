---

title: "deluge(1)"
name: "deluge"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deluge/"
description: "deluge – a bittorrent client"
---

<p> deluge &#8211; a bittorrent client</p>
<h2>SYNOPSIS</h2>
<p> <code>deluge [options]</code> [<i>torrent-file</i>] </p>
<h2>DESCRIPTION</h2>
<p> Deluge utilizes a client/server model, with &#8216;deluged&#8217; being the daemon process and &#8216;deluge&#8217; being used to launch a user-interface. </p>
<p> By default, Deluge will run in &#8216;Classic&#8217; mode where the daemon functionality will be hidden and the GtkUI will automatically launch a &#8216;deluged&#8217; process. You can turn this off in the Preferences dialog. </p>
<h2>OPTIONS</h2>
<h3>General Options</h3>
<dl>
<dt><code>-c&nbsp;</code><i>path</i>,&nbsp;<code>--config=</code><i>path</i></dt>
<dd> Set the config directory location. </dd>
</dl>
<h3>UI Options</h3>
<dl>
<dt><code>-u&nbsp;</code><i>ui</i>,&nbsp;<code>--ui=</code><i>ui</i></dt>
<dd> The UI that you wish to launch, current options include: gtk, web or console</dd>
<dt><code>-s&nbsp;</code><i>default_ui</i>,&nbsp;<code>--set-default-ui=</code><i>default_ui</i></dt>
<dd> Sets the default UI to be run when no UI is specified</dd>
<dt><code>-a&nbsp;</code><i>args</i>,&nbsp;<code>--args=</code><i>args</i></dt>
<dd> Arguments to pass to a UI, -a &#8216;&#8211;option args&#8217; </dd>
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
<p> <code><a href="/docs/linux/man/1-deluged/">deluged</a>(1),</code> <code><a href="/docs/linux/man/1-deluge-web/">deluge-web</a>(1),</code> <code><a href="/docs/linux/man/1-deluge-console/">deluge-console</a>(1)</code> </p>
<h2>AUTHORS</h2>
<p> <code>Deluge Team: <a rel="nofollow" href="http://www.deluge-torrent.org">http://www.deluge-torrent.org</a></code> </p>
