---
title: "phoc(1)"
name: "phoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phoc/"
description: "phoc – A Wayland compositor for mobile devices"
---

<p>phoc - A Wayland compositor for mobile devices</p> <h2>SYNOPSIS</h2>
<pre><code>phoc [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>phoc</b> is a Wayland compositor for mobile devices using the <b>wlroots</b> library. It's often used with the <b>phosh</b> mobile shell but works perfectly fine on its own.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b><b>-C</b>, <b>--config FILE</b></b></dt> 
<dd>Path to the configuration file. (default: phoc.ini).</dd> 
<dt><b><b>-E</b>, <b>--exec EXECUTABLE</b></b></dt> 
<dd>Executable (session) that will be run at startup</dd> 
<dt><b><b>--socket</b></b></dt> 
<dd>Wayland socket to listen on for client connections</dd> 
<dt><b><b>-S</b>, <b>--shell</b></b></dt> 
<dd>Whether to expect a shell to attach</dd> 
<dt><b><b>-X</b>, <b>--xwayland</b></b></dt> 
<dd>Whether to start XWayland</dd> 
<dt><b><b>--no-xwayland</b></b></dt> 
<dd>Whether to disable XWayland</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show version information</dd>
</dl><h2>CONFIGURATION</h2>
<p>Configuration is read from <b>phoc.ini</b>, <b>hwdb</b>, <b>gsettings</b> and <b>$XDG_STATE_HOME/outputs.gvdb</b>. For details on output configuration see <b>phoc.ini(5)</b>, for details on wakeup key configuration via <b>hwdb</b> see <b>gmobile.udev(5)</b>, for details on the gsettings handled by phoc see <b>phoc.gsettings(5)</b>. For details on output states see <b>phoc-outputs-states</b>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>phoc</b> honors the following environment variables:</p> <ul> <li><b>WLR_BACKENDS</b>: The backends the wlroots library should use when phoc launches. See &lt;https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/docs/env_vars.md&gt;</li> <li><b>WLR_RENDERER</b>: The renderer the wlroots library should use when phoc launches. See &lt;https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/docs/env_vars.md&gt;</li> <li><b>G_MESSAGES_DEBUG</b>, <b>G_DEBUG</b> and other environment variables supported by glib. &lt;https://docs.gtk.org/glib/running.html&gt;</li> <li><b>PHOC_DEBUG</b>: Comma separated list of debugging flags. Some of them can also be toggled at runtime, see <b>DBUS INTERFACE</b> below.</li>
</ul> <ul> <li><b>help</b>: Show a list of available debug flags</li> <li><b>auto-maximize</b>: Maximize toplevels</li> <li><b>damage-tracking</b>: Debug damage tracking (can be toggled at runtime)</li> <li><b>damage-whole</b>: Damage whole output on each frame (can be toggled at runtime)</li> <li><b>fake-builtin</b>: Handle virtual outputs like builtin displays</li> <li><b>no-quit</b>: Don't quit when session ends</li> <li><b>touch-points</b>: Debug touch points (can be toggled at runtime)</li> <li><b>layer-shell</b>: Debug layer shell</li> <li><b>cutouts</b>: Debug display cutouts and notches (can be toggled at runtime)</li> <li><b>disable-animations</b>: Disable animations</li> <li><b>force-shell-reveal</b>: Always reveal shell over fullscreen apps</li> <li><b>ignore-state</b>: Ignore any saved output state</li>
</ul>
<h2>UDEV PROPERTIES</h2>
<p>Apart from the udev properties for wakeup keys documented in <b>gmobile.udev(5)</b> phoc uses <b>ID_INPUT_KEYBOARD</b> to identify hardware keyboards. You can use <b>hwdb</b> to override these.</p> <h2>DBUS INTERFACE</h2>
<p><b>phoc</b> allows to enable and disable certain debug flags at runtime via DBus. To see a list of available flags use:</p> 
<pre>busctl --user introspect mobi.phosh.Phoc.DebugControl /mobi/phosh/Phoc/DebugControl mobi.phosh.Phoc.DebugControl
</pre>
<p>To toggle individual values:</p> 
<pre>busctl --user set-property mobi.phosh.Phoc.DebugControl /mobi/phosh/Phoc/DebugControl mobi.phosh.Phoc.DebugControl TouchPoints b true
busctl --user set-property mobi.phosh.Phoc.DebugControl /mobi/phosh/Phoc/DebugControl mobi.phosh.Phoc.DebugControl DamageTracking b true
busctl --user set-property mobi.phosh.Phoc.DebugControl /mobi/phosh/Phoc/DebugControl mobi.phosh.Phoc.DebugControl LogDomains as 1 all
busctl --user set-property mobi.phosh.Phoc.DebugControl /mobi/phosh/Phoc/DebugControl mobi.phosh.Phoc.DebugControl LogDomains as 2 phoc-seat phoc-layer-surface
</pre>
<p>Note that the flags are not considered stable API so can change between releases.</p> <h2>See also</h2>
<p><b>phoc.ini(5)</b> <b>phoc.gsettings(5)</b> <b>phoc-outputs-states(1)</b> <b>gmobile.udev(5)</b> <b>phosh(1)</b> <b>busctl</b></p>
