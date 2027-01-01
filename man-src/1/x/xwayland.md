---
title: "xwayland(1)"
name: "xwayland"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwayland/"
description: "Xwayland – an X server for running X clients under Wayland."
---

<p>Xwayland – an X server for running X clients under Wayland.</p> <h2>SYNOPSIS</h2>
<pre><code>Xwayland [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xwayland</i> is an X server and a Wayland client. It plays the role of a proxy between legacy X clients which do not support the Wayland protocols and the Wayland server.</p>
<p>Usually, <i>Xwayland</i> is spawned automatically by the Wayland server and runs rootless so that X clients integrate seamlessly with the rest of the Wayland desktop. It is however possible for a user to launch Xwayland non-rootless, mainly for testing purposes.</p>
<p>Like all of the X servers, <i>Xwayland</i> accepts the command line options described in the <i>Xserver</i>(7) manual page. The following additional arguments are supported as well.</p>
<dl> 
<dt><b>-decorate</b></dt> 
<dd>Add decorations to the Xwayland root window when running rootful. <p>This option has no effect when <i>Xwayland</i> is built without libdecor support (optional).</p> <p>This option is not compatible with rootless mode (<i>-rootless</i>).</p> </dd> 
<dt><b>-enable-ei-portal</b></dt> 
<dd>Enable support for the XDG portal for input emulation. <p>A Wayland compositor running nested should not use that command line option with Xwayland.</p> <p>This option has no effect if the compositor doesn't support the relevant XDG portal or if Xwayland was not compiled with EI and OEFFIS support.</p> </dd> 
<dt><b>-fullscreen</b></dt> 
<dd>Set the Xwayland window fullscreen when running rootful. <p>This option is not compatible with rootless mode (<i>-rootless</i>).</p> </dd> 
<dt><b>-geometry <i>WxH</i></b></dt> 
<dd>Sets the geometry of the <i>Xwayland</i> window to <i>WxH</i> when running rootful. <p>This option is not compatible with rootless mode (<i>-rootless</i>).</p> </dd> 
<dt><b>-glamor [<i>gl|es|off</i>]</b></dt> 
<dd>Use given rendering API for Glamor acceleration. Possible options are <i>gl</i> and <i>es</i>. If <i>Xwayland</i> was compiled with Glamor support, this option will instruct <i>Xwayland</i> to use only requested API for Glamor. If this set to <i>off</i>, effect is equal to <i>-shm</i> option. Without this option and without <i>-shm</i> option, <i>Xwayland</i> tries the OpenGL rendering API first, and fallback to GL ES if GL version is less than 2.1. <p>This option is not compatible with <i>-shm</i> option.</p> </dd> 
<dt><b>-hidpi</b></dt> 
<dd>Adjust to the scale of the outputs when running rootful in windowing mode. <p>This option is not compatible with rootless mode (<i>-rootless</i>).</p> </dd> 
<dt><b>-host-grab</b></dt> 
<dd>Disable host keyboard shorcuts and confine the pointer when running rootful. <p>This feature relies on the protocol for inhibiting the compositor keyboard shortcuts and on the protocol for pointer locking and confinement and may have no effect if the Wayland compositor in use does not support these protocols.</p> <p>Use the keys [CTRL]+[SHIFT] simultaneously to release the keyboard and pointer devices.</p> <p>This option is not compatible with rootless mode (<i>-rootless</i>).</p> </dd> 
<dt><b>-initfd <i>fd</i></b></dt> 
<dd>Add the given <i>fd</i> as a listen socket for initialization of X clients. This options is aimed at <i>Wayland</i> servers which run <i>Xwayland</i> on-demand, to be able to spawn specific X clients which need to complete before other regular X clients can connect to <i>Xwayland</i>, like <i>xrdb</i>.</dd> 
<dt><b>-listen <i>fd</i></b></dt> 
<dd>deprecated, use <i>-listenfd</i> instead.</dd> 
<dt><b>-listenfd <i>fd</i></b></dt> 
<dd>Add given fd as a listen socket. This option is used by the <i>Wayland</i> server to pass <i>Xwayland</i> the socket where X clients connect.</dd> 
<dt><b>-noTouchPointerEmulation</b></dt> 
<dd>Disable touch pointer emulation. This allows the Wayland compositor to implement its own pointer emulation mechanism for X11 clients that don't support touch input.</dd> 
<dt><b>-force-xrandr-emulation</b></dt> 
<dd>Force additional non-native modes to be exposed when viewporter is not supported by the Wayland compositor.</dd> 
<dt><b>-nokeymap</b></dt> 
<dd>Instructs <i>Xwayland</i> to ignore the keymap set by the Wayland compositor. <p>By default, <i>Xwayland</i> (as any Wayland client) uses the keymap set by the Wayland compositor using the standard Wayland protocol.</p> <p>This option is meant for some specific use cases where it may be desirable to let the X11 clients control the keymap used in Xwayland, ignoring the keymap specified by the Wayland compositor. <b>-output <i>name</i></b> Specifies on which output <i>Xwayland</i> fullscreen rootful should be placed. The name must match the name of an existing Wayland output (output names can be found using wayland-info).</p> <p>If no matching output can be found, the Wayland compositor will decide on which output the fullscreen rootful <i>Xwayland</i> window will be placed.</p> <p>This option has no effect if <i>Xwayland</i> is not running fullscreen rootful.</p> </dd> 
<dt><b>-rootless</b></dt> 
<dd>Run <i>Xwayland</i> rootless, so that X clients integrate seamlessly with Wayland clients in a Wayland desktop. That requires the Wayland server to be an X window manager as well.</dd> 
<dt><b>-shm</b></dt> 
<dd>Force the shared memory backend instead of glamor (if available) for passing buffers to the Wayland server. <p>This option is not compatible with <i>-glamor</i> option.</p> </dd> 
<dt><b>-verbose</b> [<i>n</i>]</dt> 
<dd>Sets the verbosity level for information printed on stderr. If the <i>n</i> value isn't supplied, each occurrence of this option increments the verbosity level. When the <i>n</i> value is supplied, the verbosity level is set to that value. The default verbosity level is 0.</dd> 
<dt><b>-version</b></dt> 
<dd>Show the server version and exit.</dd> 
<dt><b>-wm <i>fd</i></b></dt> 
<dd>This option is used by the <i>Wayland</i> server to pass <i>Xwayland</i> the socket where the X window manager client connects, when <i>Xwayland</i> is running with <i>-rootless</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>WAYLAND_DISPLAY</b></dt> 
<dd>the name of the display of the Wayland server.</dd> 
<dt><b>XWAYLAND_NO_GLAMOR</b></dt> 
<dd>disable glamor and DRI3 support in <i>Xwayland</i>, for testing purposes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>General information: <i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i>wayland-info</i>(7)</p>
