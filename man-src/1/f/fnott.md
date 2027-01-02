---
title: "fnott(1)"
name: "fnott"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fnott/"
description: "fnott – keyboard driven notification daemon for Wayland"
---

<p>fnott – keyboard driven notification daemon for Wayland</p> <h2>SYNOPSIS</h2>
<pre><code>fnott
fnott --version</code></pre><h2>OPTIONS</h2>
<p><b>-c</b>,<b>--config</b>=<i>PATH</i></p>
<p>Path to configuration file. Default: <b>$XDG_CONFIG_HOME/fnott/fnott.ini</b>.</p>
<p><b>-p</b>,<b>--print-pid</b>=<i>FILE</i>|<i>FD</i></p>
<p>Print PID to this file, or FD, when successfully started. The file (or FD) is closed immediately after writing the PID. When a <i>FILE</i> has been specified, the file is unlinked on exit.</p>
<p><b>-l</b>,<b>--log-colorize</b>=[{<b>never</b>,<b>always</b>,<b>auto</b>}]</p>
<p>Enables or disables colorization of log output on stderr.</p>
<p><b>-s</b>,<b>--log-no-syslog</b></p>
<p>Disables syslog logging. Logging is only done on stderr.</p>
<p><b>-v</b>,<b>--version</b></p>
<p>Show the version number and quit</p> <h2>DESCRIPTION</h2>
<p><b>fnott</b> is a keyboard driven and lightweight notification daemon for wlroots-based Wayland compositors, implementing (parts of) the Desktop Notification Specification.</p>
<p><b>fnott</b> is the daemon part and should be launched when you log in to your desktop. You should be able to configure your Wayland compositor to autolaunch it for you.</p>
<p>With the daemon running, you will be able to receive and display notifications:</p>

<p>notify-send &quot;this is the summary&quot; &quot;this is the body&quot;</p>
<p>Use <b>fnottctl</b>(1) to interact with it:</p>

<p>fnottctl dismiss</p>
<p>Or simply click on a notification to dismiss it.</p>
<p>Notifications are prioritized in the following way:</p>

<ul> <li>urgency - normal notifications always have higher priority than low-urgency notifications, and critical notifications always have higher priority than normal notifications.</li> <li>time - older notifications have higher priority than newer notifications.</li>
</ul>
<p>Notifications are displayed with the lowest priority ones at the top, and the highest priority ones at the bottom (this is subject to change).</p> <h2>CONFIGURATION</h2>
<p>See <b>fnott.ini</b>(5)</p> <h2>SEE ALSO</h2>
<p><b>fnott.ini</b>(5), <b>fnottctl</b>(1)</p>
