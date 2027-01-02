---
title: "xwfb-run(1)"
name: "xwfb-run"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwfb-run/"
description: "xwfb-run – Run X11 clients on a dedicated Xwayland server headless."
---

<p>xwfb-run – Run X11 clients on a dedicated <i>Xwayland</i> server headless.</p> <h2>SYNOPSIS</h2>
<pre><code>xwfb-run [option ...] -- COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><i>xwfb-run</i> is intended as a replacement utility for <i>xvfb-run</i>, using rootful <i>Xwayland</i> running fullscreen on a headless compositor instead of <i>Xvfb</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a AUTO_SERVERNUM, --auto-servernum AUTO_SERVERNUM</b></dt> 
<dd>Unused, kept for backward compatibility only.</dd> 
<dt><b>-c COMPOSITOR, --compositor COMPOSITOR</b></dt> 
<dd>Use the compositor class implementation.</dd> 
<dt><b>-d AUTO_DISPLAY, --auto-display AUTO_DISPLAY</b></dt> 
<dd>Unused, kept for backward compatibility only.</dd> 
<dt><b>-e ERROR_FILE, --error-file ERROR_FILE</b></dt> 
<dd>File used to store xauth and X server errors.</dd> 
<dt><b>-f AUTH_FILE, --auth-file AUTH_FILE</b></dt> 
<dd>File used to store auth cookie.</dd> 
<dt><b>-n SERVER_NUM, --server-num SERVER_NUM</b></dt> 
<dd>Xserver number to use.</dd> 
<dt><b>-l, --listen-tcp</b></dt> 
<dd>Enable TCP port listening in the X server.</dd> 
<dt><b>-p XAUTH_PROTO, --xauth-proto XAUTH_PROTO</b></dt> 
<dd>Xauthority protocol name to use.</dd> 
<dt><b>-s SERVER_ARGS, --server-args SERVER_ARGS</b></dt> 
<dd>Arguments to pass to the X server. Xserver arguments must be escaped with two backslash characters, e.g. <i>-s \\-ac</i>.</dd> 
<dt><b>-w WAIT, --wait WAIT</b></dt> 
<dd>Delay in seconds to wait for the X server to start before running COMMAND.</dd> 
<dt><b>-z COMPOSITOR_ARGS, --compositor-args COMPOSITOR_ARGS</b></dt> 
<dd>Arguments to pass to the Wayland compositor. Arguments intended to the Wayland compositor must be escaped with two backslash characters, e.g. <i>-z \\--renderer -z gl</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>wlheadless.conf</i></dt> 

</dl>
<p>Sets the default compositor to use.</p>
<p>The file is searched in <b>wlheadless</b> directory relative to the paths specified in the standard environment variables <b>XDG_DATA_HOME</b> and <b>XDG_DATA_DIRS</b>.</p>
<p>[DEFAULT] <br/> Compositor = weston</p> <h2>SEE ALSO</h2>
<p><i>wlheadless-run</i>(1), <i>xwayland-run</i>(1), <i><a href="/docs/linux/man/1-xwayland/">Xwayland</a></i>(1), <i><a href="/docs/linux/man/1-xvfb/">Xvfb</a></i>(1)</p>
