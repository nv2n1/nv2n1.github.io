---

title: "mate-display-properties-install-systemwide(1)"
name: "mate-display-properties-install-systemwide"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-display-properties-install-systemwide/"
description: "mate-display-properties-install-systemwide – customize MATE display behavor"
---

<p>mate-display-properties-install-systemwide – customize MATE display behavor</p> <h2>SYNOPSIS</h2>
<pre><code>mate-display-properties-install-systemwide &lt;SOURCE_FILE&gt; &lt;DEST_NAME&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This executable is part of the package 'mate-control-center': The MATE Control Center.</p>
<p>This command line tool installs a RANDR profile for multi-monitor setups into a systemwide location. The resulting profile will get used when the RANDR plug-in gets run in <b>mate-settings-daemon</b>.</p>
<dl> 
<dt><i>&lt;SOURCE_FILE&gt;</i></dt> 
<dd>a full pathname, typically /home/username/.config/monitors.xml</dd> 
<dt><i>&lt;DEST_NAME&gt;</i></dt> 
<dd>relative name for the installed file. This will get put in the systemwide directory for RANDR configurations, so the result will typically be /etc/mate-settings-daemon/xrandr/DEST_NAME</dd>
</dl> <h2>AUTHORS</h2>
<p>This manual page was writtenby Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the Debian project (but may be used by others).</p> <h2>SEE ALSO</h2>
<p>Latest version of the MATE Desktop User Guide for your platform.</p>
<p><b><a href="/docs/linux/man/1-mate-control-center/">mate-control-center</a></b>(1), <b><a href="/docs/linux/man/1-mate-display-properties/">mate-display-properties</a></b>(1), <b><a href="/docs/linux/man/1-mate-settings-daemon/">mate-settings-daemon</a></b>(1),</p>
