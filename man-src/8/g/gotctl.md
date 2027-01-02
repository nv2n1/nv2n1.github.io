---
title: "gotctl(8)"
name: "gotctl"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gotctl/"
description: "gotctl – control the Game of Trees Daemon"
---

<p><code>gotctl</code> – control the Game of Trees Daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gotctl</code></td> <td>[<code>-hV</code>] [<code>-f</code> <var>path</var>] <var>command</var> [<var>arg ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gotctl</code> controls the gotd(8) daemon.</p>
<p>The options for <code>gotctl</code> are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display usage information and exit immediately.</dd> 
<dt><code>-f</code> <var>path</var></dt> 
<dd>Set the <var>path</var> to the unix socket which gotd(8) is listening on. If not specified, the default path /var/run/gotd.sock will be used.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Display program version and exit immediately.</dd>
</dl>
<p>The commands for <code>gotctl</code> are as follows:</p>
<dl> 
<dt><code>info</code></dt> 
<dd>Display information about a running gotd(8) instance. This operation requires root privileges.</dd> 
<dt><code>stop</code></dt> 
<dd>Stop a running gotd(8) instance. This operation requires root privileges.</dd> 
<dt><code>reload</code> [<code>-c</code> <var>config-file</var>] [<code>-n</code>] [<code>-s</code> <var>secrets</var>]</dt> 
<dd>Reload a running gotd(8) instance. gotd(8) will relaunch with an updated configuration read from the provided configuration files. The previous instance of gotd(8) will continue to serve existing client connections and then exit. <p>This operation requires root privileges.</p> <p>The options for <code>gotctl reload</code> are as follows:</p> <dl> 
<dt><code>-f</code> <var>config-file</var></dt> 
<dd>Set the path to the configuration file. If not specified, the file /etc/gotd.conf will be used.</dd> 
<dt><code>-n</code></dt> 
<dd>Only check the configuration files for validity.</dd> 
<dt><code>-s</code> <var>secrets</var></dt> 
<dd>Set the path to the secrets file. If not specified, the file /etc/gotd-secrets.conf will be used if it exists.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>got(1), gotd(8)</p> <h2>AUTHORS</h2>
<p>Stefan Sperling &lt;<a href="mailto:stsp@openbsd.org">stsp@openbsd.org</a>&gt;</p>
