---
title: "tuned(8)"
name: "tuned"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tuned/"
description: "TuneD – dynamic adaptive system tuning daemon"
---

<p>TuneD – dynamic adaptive system tuning daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tuned [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>tuned</b> is a dynamic adaptive system tuning daemon that tunes system settings dynamically depending on usage.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i>, </i><b>--daemon</b></dt> 
<dd>This options starts <b>tuned</b> as a daemon as opposed to in the foreground without forking at startup.</dd> 
<dt><b>-D</b><i>, </i><b>--debug</b></dt> 
<dd>Sets the highest logging level. This could be very useful when having trouble with <b>tuned</b>.</dd> 
<dt><b>-h</b><i>, </i><b>--help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-l</b><i> [</i><b><i>LOG</i></b><i><i></i>], </i><b><b>--log</b></b><i><b></b>[</i><b><b>=</b><i>LOG</i>]<i></i></b></dt> 
<dd>Log to the file <i>LOG</i>. If no <i>LOG</i> file is specified <b>/var/log/tuned/tuned.log</b> is used.</dd> 
<dt><b>--no-dbus</b></dt> 
<dd>Do not attach to DBus.</dd> 
<dt><b>-P</b><i> [</i><b><i>PID</i></b><i><i></i>], </i><b><b>--pid</b></b><i><b></b>[</i><b><b>=</b><i>PID</i>]<i></i></b></dt> 
<dd>Write process ID to the <b>PID</b> file. If no <i>PID</i> file is specified <b>/run/tuned/tuned.pid</b> is used.</dd> 
<dt><b>-p</b><i> </i><b><i>PROFILE</i></b><i>, </i><b>--profile</b><i> </i><b><i>PROFILE</i></b></dt> 
<dd>Tuning profile to be activated. It will override other settings (e.g. from <b>tuned-adm</b>). This is intended for debugging purposes.</dd> 
<dt><b>-v</b><i>, </i><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>FILES</h2>
<pre>/etc/tuned</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-tuned-conf/">tuned.conf</a>(5) <a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a>(8)</p> <h2>AUTHOR</h2>
<pre>Jan Kaluža &lt;jkaluza@redhat.com&gt;
Jan Včelák &lt;jvcelak@redhat.com&gt;
Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;
Phil Knirsch &lt;pknirsch@redhat.com&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugzilla.redhat.com/.</p>
