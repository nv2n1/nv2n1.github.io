---
title: "btrfs-assistant-launcher(8)"
name: "btrfs-assistant-launcher"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-assistant-launcher/"
description: "btrfs-assistant – manual page for Btrfs Assistant 2.1 btfrs-assistant-bin btrfs-assistant-launcher"
---

<p>btrfs-assistant – manual page for Btrfs Assistant 2.1 <br/> btfrs-assistant-bin <br/> btrfs-assistant-launcher</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs-assistant [options]</code></pre><h2>DESCRIPTION</h2>
<p>An application for managing Btrfs and Snapper</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help including Qt specific options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List snapshots</dd> 
<dt><b>-r</b>, <b>--restore</b> &lt;index of snapshot&gt;</dt> 
<dd>Restore the given snapshot</dd> 
<dt><b>--qmljsdebugger</b> &lt;value&gt;</dt> 
<dd>Activates the QML/JS debugger with a specified port. The value must be of format port:1234[,block]. &quot;block&quot; makes the application wait for a connection.</dd> 
<dt><b>--platform</b> &lt;platformName[:options]&gt;</dt> 
<dd>QPA plugin. See QGuiApplication documentation for available options for each plugin.</dd> 
<dt><b>--platformpluginpath</b> &lt;path&gt;</dt> 
<dd>Path to the platform plugins.</dd> 
<dt><b>--platformtheme</b> &lt;theme&gt;</dt> 
<dd>Platform theme.</dd> 
<dt><b>--plugin</b> &lt;plugin&gt;</dt> 
<dd>Additional plugins to load, can be specified multiple times.</dd> 
<dt><b>--qwindowgeometry</b> &lt;geometry&gt;</dt> 
<dd>Window geometry for the main window, using the X11-syntax, like 100x100+50+50.</dd> 
<dt><b>--qwindowicon</b> &lt;icon&gt;</dt> 
<dd>Default window icon.</dd> 
<dt><b>--qwindowtitle</b> &lt;title&gt;</dt> 
<dd>Title of the first window.</dd> 
<dt><b>--reverse</b></dt> 
<dd>Sets the application's layout direction to Qt::RightToLeft (debugging helper).</dd> 
<dt><b>--session</b> &lt;session&gt;</dt> 
<dd>Restores the application from an earlier session.</dd> 
<dt><b>--display</b> &lt;display&gt;</dt> 
<dd>Display name, overrides $DISPLAY.</dd> 
<dt><b>--name</b> &lt;name&gt;</dt> 
<dd>Instance name according to ICCCM 4.1.2.5.</dd> 
<dt><b>--nograb</b></dt> 
<dd>Disable mouse grabbing (useful in debuggers).</dd> 
<dt><b>--dograb</b></dt> 
<dd>Force mouse grabbing (even when running in a debugger).</dd> 
<dt><b>--visual</b> &lt;id&gt;</dt> 
<dd>ID of the X11 Visual to use.</dd> 
<dt><b>--geometry</b> &lt;geometry&gt;</dt> 
<dd>Alias for <b>--qwindowgeometry</b>.</dd> 
<dt><b>--icon</b> &lt;icon&gt;</dt> 
<dd>Alias for <b>--qwindowicon</b>.</dd> 
<dt><b>--title</b> &lt;title&gt;</dt> 
<dd>Alias for <b>--qwindowtitle</b>.</dd>
</dl>
