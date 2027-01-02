---
title: "yambar(1)"
name: "yambar"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yambar/"
description: "yambar – modular status panel for X11 and Wayland"
---

<p>yambar – modular status panel for X11 and Wayland</p> <h2>SYNOPSIS</h2>
<pre><code>yambar [OPTIONS]...</code></pre><h2>OPTIONS</h2>
<p><b>-b</b>,<b>--backend</b>={<b>xcb</b>,<b>wayland</b>,<b>auto</b>}</p>
<p>Backend to use. The default is <b>auto</b>. In this mode, yambar will look for the environment variable <i>WAYLAND_DISPLAY</i>, and if available, use the <b>Wayland</b> backend. If not, the <b>XCB</b> backend is used.</p>
<p><b>-c</b>,<b>--config</b>=<i>FILE</i></p>
<p>Use an alternative configuration file instead of the default one.</p>
<p><b>-C</b>,<b>--validate</b></p>
<p>Verify the configuration and then quit. If no errors are detected, nothing is printed and the exit code is 0. If there are errors, these are printed on stdout and the exit code is non-zero.</p>
<p><b>-p</b>,<b>--print-pid</b>=<i>FILE</i>|<i>FD</i></p>
<p>Print PID to this file, or FD, when successfully started. The file (or FD) is closed immediately after writing the PID. When a <i>FILE</i> as been specified, the file is unlinked exit.</p>
<p><b>-d</b>,<b>--log-level</b>={<b>info</b>,<b>warning</b>,<b>error</b>,<b>none</b>}</p>
<p>Log level, used both for log output on stderr as well as syslog. Default: <i>warning</i>.</p>
<p><b>-l</b>,<b>--log-colorize</b>=[{<b>never</b>,<b>always</b>,<b>auto</b>}]</p>
<p>Enables or disables colorization of log output on stderr.</p>
<p><b>-s</b>,<b>--log-no-syslog</b></p>
<p>Disables syslog logging. Logging is only done on stderr.</p>
<p><b>-v</b>,<b>--version</b></p>
<p>Show the version number and quit</p> <h2>DESCRIPTION</h2>
<p><b>yambar</b> is a lightweight and configurable status panel (<i>bar</i>, for short) for <b>X11</b> and <b>Wayland</b>.</p>
<p>It has a number of <i>modules</i> that provide information in the form of <i>tags</i>. For example, the <i>clock</i> module has a <i>date</i> tag that contains the current date.</p>
<p>The modules do not know how to present the information though. This is instead done by <i>particles</i>. And the user, you, decides which particles (and thus how to present the data) to use.</p>
<p>Furthermore, each particle can have a <i>decoration</i>. These are things like a different background, or an graphical underline.</p>
<p>There is <b>no</b> support for images or icons. use an icon font (e.g. <b>Font Awesome</b>, or <b>Material Icons</b>) if you want a graphical representation.</p>
<p>There are a number of modules and particles builtin. More can be added as plugins. You can even write your own!</p> <h2>CONFIGURATION</h2>
<p>See <b>yambar</b>(5)</p>
