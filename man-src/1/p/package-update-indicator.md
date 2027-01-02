---
title: "package-update-indicator(1)"
name: "package-update-indicator"
section: "1"
letter: "p"
url: "/docs/linux/man/1-package-update-indicator/"
description: "package-update-indicator – notify about available software updates"
---

<p>package-update-indicator – notify about available software updates</p> <h2>SYNOPSIS</h2>
<pre><code>package-update-indicator [-q | --quit] [-V | --version]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>package-update-indicator</b> utility regularly checks for software updates and notifies the user about available updates using desktop notifications and either a status notifier icon or a system tray icon.</p>
<p>Protocol-specific proxies specified through the corresponding environment variables will be used by PackagKit when refreshing metadata if the user is allowed to use the polkit action org.freedesktop.packagekit.system-network-proxy-configure without authentication.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-q</b>, <b>--quit</b></p>
<p>Quit the running instance of <b>package-update-indicator</b>.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the version number and exit.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>http_proxy</p>
<p>Network proxy using the HTTP protcol.</p>
<p>https_proxy</p>
<p>Network proxy using the HTTPS protcol.</p>
<p>ftp_proxy</p>
<p>Network proxy using the FTP protcol.</p>
<p>socks_proxy</p>
<p>Network proxy using the SOCKS protcol.</p>
<p>no_proxy</p>
<p>Comma-separated list of host for which no proxy should be used.</p> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<p>0</p>
<p>Command successfully executed.</p>
<p>1</p>
<p>An unspecified error has occured.</p>
<p>2</p>
<p>Invalid command line options were specified.</p> <h2>SEE ALSO</h2>
<p><b>package-update-indicator-prefs</b>(1), <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8)</p>
