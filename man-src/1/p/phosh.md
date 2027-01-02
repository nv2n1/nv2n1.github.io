---
title: "phosh(1)"
name: "phosh"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phosh/"
description: "phosh – Phosh - A phone shell"
---

<p>phosh - Phosh - A phone shell</p> <h2>SYNOPSIS</h2>
<pre><code>phosh [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>phosh</b> is a Wayland shell for mobile devices using GNOME technologies.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b><b>-U</b>, <b>--unlocked</b></b></dt> 
<dd>Don't start with screen locked</dd> 
<dt><b><b>-L</b>, <b>--locked</b></b></dt> 
<dd>Start with screen locked, no matter what</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show version information</dd>
</dl><h2>CONFIGURATION</h2>
<p><b>phosh</b> is configured via <b>GSettings</b>, see <b>phosh-config(5)</b>.</p> <h3>Plugins</h3>
<p>Plugins are configured via the <b>mobi.phosh.plugins</b> and <b>sm.puri.phosh.plugins</b> gsettings schema. The <b>lock-screen</b> key enables the plugins on the lock screen e.g.</p> 
<pre>gsettings set  sm.puri.phosh.plugins lock-screen &quot;['ticket-box', 'upcoming-events']&quot;
</pre>
<h2>DBUS INTERFACE</h2>
<p><b>phosh</b> allows to enable and disable certain debug flags at runtime via DBus. To see a list of available flags use:</p> 
<pre>busctl --user introspect mobi.phosh.Shell.DebugControl /mobi/phosh/Shell/DebugControl mobi.phosh.Shell.DebugControl
</pre>
<p>To toggle individual values:</p> 
<pre>busctl --user set-property mobi.phosh.Shell.DebugControl /mobi/phosh/Shell/DebugControl mobi.phosh.Shell.DebugControl LogDomains as 2 phosh-shell phosh-brightness-manager
</pre>
<p>Note that the flags are not considered stable API so can change between releases.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>phosh</b> honors the following environment variables for debugging purposes:</p> <dl> 
<dt>•</dt> 
<dd><b>PHOSH_DEBUG</b>: A comma separated list of flags:</dd>
</dl> <ul> <li><b>always-splash</b>: Always use splash screen when starting apps (even when in docked mode)</li> <li><b>app-activation</b>: Use longer timeout before force-closing the app splash. Enable this flag to help debug activation issues.</li> <li><b>backlight-non-linear</b>: Assume backlight brightness changes <i>non-linear</i>. Set if kernel should report the backlight as <i>non-linear</i> but doesn't.</li> <li><b>fake-builtin</b>: Fake a builtin screen when using a virtual output like in a nested Wayland session.</li> <li><b>thumbnail-overlay</b>: Use animated transition between overlay and running app. This will default to on in future releases.</li>
</ul>
<ul> <li><b>PHOSH_FAKE_CLOCK</b>: Allowed values are ISO8601 formatted strings or <b>now</b>. Setting this variable sets the shell's clocs to the given fixed value. For the clock format see <b>g_date_time_new_from_iso8601()</b>.</li> <li><b>G_MESSAGES_DEBUG</b>, <b>G_DEBUG</b> and other environment variables supported by glib. &lt;https://docs.gtk.org/glib/running.html&gt;</li> <li><b>GTK_DEBUG</b> and other environment variables supported by GTK, see &lt;https://docs.gtk.org/gtk3/running.html&gt;</li>
</ul><h2>See also</h2>
<p><b><a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b> <b>phosh-session(1)</b> <b>phosh.gsettings(5)</b></p>
