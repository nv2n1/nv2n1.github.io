---
title: "phoc.gsettings(5)"
name: "phoc-gsettings"
section: "5"
letter: "p"
url: "/docs/linux/man/5-phoc-gsettings/"
description: "phoc.gsettings – Gsettings used by phoc"
---

<p>phoc.gsettings - Gsettings used by phoc</p> <h2>DESCRIPTION</h2>
<p>Phoc uses gsettings for most of its configuration. You can use the <b><a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b> command to change them or to get details about the option. To get more details about an option use <i>gsettings describe</i>, e.g.:</p> 
<pre>gsettings describe sm.puri.phoc auto-maximize
</pre>
<p>These are the currently used gsettings schema and keys:</p> <h3>GSettings</h3>
<p>These gsettings are used by <b>phoc</b>:</p> <dl> 
<dt>•</dt> 
<dd><i>mobi.phosh.phoc</i>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>focus-frame</i>: Whether to show a focus frame around focused toplevels</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Input sources: <i>org.gnome.desktop.input-sources</i></dd>
</dl> <ul> <li><i>sources</i>: Current input sources</li> <li><i>xkb-options</i>: XKB Options</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Interface: <i>org.gnome.desktop.interface</i></dd>
</dl> <ul> <li><i>enable-animations</i></li> <li><i>cursor-size</i>: Cursor size</li> <li><i>cursor-theme</i> : Cursor theme</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Touchscreen: <i>org.gnome.desktop.peripherals.touchscreen</i></dd>
</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><i>output</i>: EDID information of the output the touchscreen is mapped to. This is a</b></dt> 
<dd>relocatable schema at <i>/org/gnome/desktop/peripherals/</i>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Pointer: <i>org.gnome.desktop.peripherals.mouse</i></dd>
</dl> <ul> <li><i>middle-click-emulation</i></li> <li><i>natural-scroll</i></li> <li><i>speed</i></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Tablet: <i>org.gnome.desktop.peripherals.tablet</i></dd>
</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><i>output</i>: EDID information of the output the tablet is mapped to. This is a</b></dt> 
<dd>relocatable schema at <i>/org/gnome/desktop/peripherals/</i>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Touchpad: <i>org.gnome.desktop.peripherals.touchpad</i></dd>
</dl> <ul> <li><i>disable-while-typing</i></li> <li><i>edge-scrolling-enabled</i></li> <li><i>left-handed</i></li> <li><i>middle-click-emulation</i></li> <li><i>speed</i></li> <li><i>tan-and-drag-lock</i></li> <li><i>tap-and-drag</i></li> <li><i>tap-to-click</i></li> <li><i>two-finger-scrolling-enabled</i></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Keyboard: <i>org.gnome.desktop.peripherals.keyboard</i></dd>
</dl> <ul> <li><i>repeat</i>: Enable key repeat</li> <li><i>repeat-interval</i>: Delay between repeats in milliseconds</li> <li><i>delay</i>: Initial key repeat delay in milliseconds</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Keybindings: <i>org.gnome.desktop.wm.keybindings</i></dd>
</dl> <ul> <li><i>always-on-top</i></li> <li><i>close</i></li> <li><i>cycle-windows-backward</i></li> <li><i>cycle-windows-backward</i></li> <li><i>cycle-windows</i></li> <li><i>maximize</i></li> <li><i>move-monitor-up</i>, <i>move-monitor-down</i>, <i>move-monitor-left</i>, <i>move-monitor-right</i>,</li> <li><i>move-to-corner-ne</i>, <i>move-to-corner-nw</i>, <i>move-to-corner-se</i>, <i>move-to-corner-sw</i></li> <li><i>switch-applications-backward</i></li> <li><i>switch-applications</i></li> <li><i>switch-input-source</i></li> <li><i>switch-to-workspace-left</i>, <i>switch-to-workspace-right</i></li> <li><i>switch-to-workspace-1</i>, <i>switch-to-workspace-2</i>, …, <i>switch-to-workspace-6</i></li> <li><i>toggle-fullscreen</i></li> <li><i>toggle-maximzed</i></li> <li><i>toggle-tiled-left</i></li> <li><i>toggle-tiled-right</i></li> <li><i>unmaximize</i></li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.wm.preferences</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>num-workspaces</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Legacy schema: <i>sm.puri.phoc</i></dd>
</dl> <ul> <li><i>automaximize</i></li> <li><i>scale-to-fit</i></li>
</ul>
<h2>See also</h2>
<p><b>phoc(1)</b> <b>phoc.ini(5)</b> <b><a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b></p>
