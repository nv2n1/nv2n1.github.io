---

title: "spice-vdagent(1)"
name: "spice-vdagent"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spice-vdagent/"
description: "spice-vdagent – Spice guest agent X11 session agent"
---

<p>spice-vdagent – Spice guest agent X11 session agent</p> <h2>SYNOPSIS</h2>
<pre><code>spice-vdagent [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The spice guest agent for Linux consists of 2 parts, a system wide daemon <b>spice-vdagentd</b> and a X11 session agent <b>spice-vdagent</b> of which there is one per X11 session. <br/> <b>spice-vdagent</b> gets automatically started in desktop environments which honor /etc/xdg/autostart, and under gdm.</p> <h2>FEATURES</h2>
<p>The spice guest agent adds the following features to spice Linux guests:</p>
<p>Client mouse mode (no need to grab mouse by client, no mouse lag)</p>
<p>Automatic adjustment of the X11 session's number of virtual monitors, and their resolution, to the number of client windows and their resolution</p>
<p>Support of copy and paste (text and images) between the active X11 session and the client, this supports both the primary selection and the clipboard</p>
<p>Support for transferring files from the client to the agent</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a short description of all command line options</dd> 
<dt><b>-d</b></dt> 
<dd>Log debug messages</dd> 
<dt><b>-s</b> <i>port</i></dt> 
<dd>Set virtio serial <i>port</i> (default: /dev/virtio-ports/com.redhat.spice.0)</dd> 
<dt><b>-x</b></dt> 
<dd>Don't daemonize</dd> 
<dt><b>-f</b> <i>dir|xdg-desktop|xdg-download</i></dt> 
<dd>Set directory where to save files send from the client, this can be either an arbitrary <i>dir</i> or one of the special values of <i>xdg-desktop</i> or <i>xdg-download</i> to select the default xdg Desktop resp. xdg Download directory. If no value is specified the default is <i>xdg-desktop</i> when running under a Desktop Environment which has icons on the desktop and <i>xdg-download</i> under other Desktop Environments</dd> 
<dt><b>-o</b> <i>0|1</i></dt> 
<dd>Disable/enable opening the file save directory with xdg-open (showing the directory in the file manager) when a file transfer from the client completes. If no value is specified the default is <i>0</i> when running under a Desktop Environment which has icons on the desktop and <i>1</i> under other Desktop Environments</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-spice-vdagentd/">spice-vdagentd</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2013 Red Hat, Inc. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
