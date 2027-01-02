---
title: "iox-roudi(1)"
name: "iox-roudi"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iox-roudi/"
description: "iox-roudi – Iceoryx shared memory management daemon"
---

<p>iox-roudi – Iceoryx shared memory management daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>iox-roudi</code></td> <td>[<b>-u</b> <i>ID</i>] [<b>-m</b> <i>MODE</i>] [<b>-l</b> <i>LEVEL</i>] [<b>-x</b> <i>COMPAT</i>] [<b>-k</b> <i>DELAY</i>] [<b>-c</b> <i>FILE</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>iox-roudi</b> is the shared memory management daemon that enables processes to participate in the local Iceoryx data exchange.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b> <b><i>ID</i></b>, <b>--unique-roudi-id</b> <b><i>ID</i></b></dt> 
<dd>set the unique RouDi id.</dd> 
<dt><b>-m</b> <b><i>MODE</i></b>, <b>--monitoring-mode</b> <b><i>MODE</i></b></dt> 
<dd>set process alive monitoring mode to <b>on</b> (default) or <b>off</b>.</dd> 
<dt><b>-l</b> <b><i>LEVEL</i></b>, <b>--log-level</b> <b><i>LEVEL</i></b></dt> 
<dd>set the log level to one of <b>off</b>, <b>fatal</b>, <b>error</b>, <b>warning</b>, <b>info</b>, <b>debug</b>, or <b>verbose</b>.</dd> 
<dt><b>-x</b> <b><i>COMPAT</i></b>, <b>--compatibility</b> <b><i>COMPAT</i></b></dt> 
<dd>check the compatibility between runtime libraries and RouDi. Valid values are <b>off</b>, <b>major</b>, <b>minor</b>, <b>patch</b>, <b>commitId</b>, or <b>buildDate</b>.</dd> 
<dt><b>-k</b> <b><i>DELAY</i></b>, <b>--kill-delay</b> <b><i>DELAY</i></b></dt> 
<dd>set the delay in seconds until RouDi sends <b>SIGKILL</b> if a process did not respond to <b>SIGTERM</b>.</dd> 
<dt><b>-c</b> <b><i>FILE</i></b>, <b>--config-file</b> <b><i>FILE</i></b></dt> 
<dd>Load the configuration file <i>FILE</i>. By default, RouDi will look for a valid configuration in <i>/etc/iceoryx/roudi_config.toml</i> and fall back to hard-coded settings otherwise.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>iox-introspection-client</b>(1)</p> <h2>NOTE</h2>
<p>This manual page was written for Debian by Timo Röhling and may be used without restriction.</p>
