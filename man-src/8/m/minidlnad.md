---
title: "minidlnad(8)"
name: "minidlnad"
section: "8"
letter: "m"
url: "/docs/linux/man/8-minidlnad/"
description: "minidlnad – lightweight DLNA/UPnP-AV server"
---

<p><code>minidlnad</code> – lightweight DLNA/UPnP-AV server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>minidlnad</code></td> <td>[<code>-f</code> <var>config_file</var>] [<code>-d</code>] [<code>-v</code>] [<code>-u</code> <var>user</var>] [<code>-i</code> <var>interface</var>] [<code>-p</code> <var>port</var>] [<code>-s</code> <var>serial</var>] [<code>-m</code> <var>model_number</var>] [<code>-t</code> <var>notify_interval</var>] [<code>-P</code> <var>pid_filename</var>] [<code>-w</code> <var>url</var>] [<code>-S</code>] [<code>-L</code>] [<code>-R</code>]</td> </tr>
</table><table> <tr> <td><code>minidlnad</code></td> <td>[<code>-h</code> | <code>-V</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>minidlnad</code> daemon is a DLNA/UPnP-AV server sharing media files (video, music and pictures) to clients on your network. Clients are typically multimedia players such as vlc, totem and xbmc, and devices such as portable media players, smartphones, televisions, video game entertainment systems and blu-ray players.</p>
<p>By default, <code>minidlnad</code> listens on all the network interfaces (except loopback) for clients. This behavior can be changed on the command-line using the <code>-i</code> option, or in the configuration file through the <code>network_interface</code> option (see <a href="/docs/linux/man/5-minidlna-conf/">minidlna.conf</a>(5) for details).</p> <h2>OPTIONS</h2>
<p>Most of the options below can also be set in a configuration file, as described in <a href="/docs/linux/man/5-minidlna-conf/">minidlna.conf</a>(5).</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Activate debug mode (do not daemonize).</dd> 
<dt><code>-f</code> <var>config_file</var></dt> 
<dd>Specify the location of the configuration file. Uses /etc/minidlna.conf by default.</dd> 
<dt><code>-h</code></dt> 
<dd>Show help and exit.</dd> 
<dt><code>-i</code> <var>interface</var></dt> 
<dd>Network interface to listen on. Can be specified more than once.</dd> 
<dt><code>-L</code></dt> 
<dd>Do not create playlists.</dd> 
<dt><code>-m</code> <var>model_number</var></dt> 
<dd>Model number the daemon will report to clients in its XML description.</dd> 
<dt><code>-P</code> <var>pid_filename</var></dt> 
<dd>PID file to use; the default is /run/minidlna/minidlna.pid.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Port number to listen on.</dd> 
<dt><code>-R</code></dt> 
<dd>Forces a full rescan of the media files. First it will remove all cached data and database. Any bookmarks will be lost.</dd> 
<dt><code>-r</code></dt> 
<dd>Do a non-destructive rescan of the media files on start-up.</dd> 
<dt><code>-S</code></dt> 
<dd>Stay foreground. Can be used when <code>minidlnad</code> is being managed by <code>systemd</code></dd> 
<dt><code>-s</code> <var>serial</var></dt> 
<dd>Serial number the daemon will report to clients in its XML description.</dd> 
<dt><code>-t</code> <var>notify_interval</var></dt> 
<dd>Notify interval, in seconds; defaults to 895 seconds.</dd> 
<dt><code>-u</code> <var>user</var></dt> 
<dd>Specify which user <code>minidlnad</code> should run as, instead of <code>root</code>; <var>user</var> can either be a numerical UID or a user name.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the program version and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose output.</dd> 
<dt><code>-w</code> <var>url</var></dt> 
<dd>Sets the presentation url; the default is http address.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/minidlna.conf</dt> 
<dd>Default system-wide configuration file. See <a href="/docs/linux/man/5-minidlna-conf/">minidlna.conf</a>(5) for details on the syntax.</dd>
</dl> <h2>BUGS</h2>
<p>Sometimes automatic transcoding fails. When this happens, a workaround is to manually add a new track which the player can handle. Here is a working example for an MKV file whose audio track an LG TV could not play.</p>
<p>$ ffmpeg.exe -i input.mkv -map 0:v -map 0:a:0 -map 0:a -map 0:s? -c:v copy -c:s copy -c:a copy -c:a:0 eac3 -ab 1536k -disposition:a:0 default -disposition:a:1 0 output.mkv</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-minidlna-conf/">minidlna.conf</a>(5)</p>
