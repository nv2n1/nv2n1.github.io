---
title: "phosh.gsettings(5)"
name: "phosh-gsettings"
section: "5"
letter: "p"
url: "/docs/linux/man/5-phosh-gsettings/"
description: "phosh.gsettings – GSettings used by phosh"
---

<p>phosh.gsettings - GSettings used by phosh</p> <h2>DESCRIPTION</h2>
<p>Phosh uses gsettings for most of its configuration. You can use the <b><a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b> command to change them or to get details about the option. To get more details about an option use <i>gsettings describe</i>, e.g.:</p> 
<pre>gsettings describe mobi.phosh.shell.cell-broadcast enabled
</pre>
<p>These are the currently used gsettings schema and keys:</p> <h3>GSettings</h3>
<p>These gsettings are used by <b>phosh</b>:</p> <dl> 
<dt>•</dt> 
<dd><i>mobi.phosh.shell.brightness</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>auto-brightness-offset</i>: Offset added to the calculated auto brightness value</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>mobi.phosh.shell.cell-broadcast</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>enabled</i>: Whether receiving cell broadcasts is enabled</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>app-filter-mode</i>: Application filtering in overview. This shows all applications:</dd>
</dl> 
<pre>gsettings set sm.puri.phosh app-filter-mode '[]'
</pre>
<ul> <li><i>automatic-high-contrast-threshold</i>: The brightness threshold to trigger automatic high contrast</li> <li><i>automatic-high-contrast</i>: Whether automatic high contrast is enabled</li> <li><i>enable-suspend</i>: Whether suspend is enabled in the system menu:</li> <li><i>favorites</i>: List of favorite applications</li> <li><i>force-adaptive</i>: List of app-id's phosh considers adaptive (so they are always shown):</li>
</ul> 
<pre>gsettings set sm.puri.phosh force-adaptive &quot;['chromium.desktop', 'firefox-esr.desktop']&quot;
</pre>
<ul> <li><i>osk-unfold-delay</i>: How long to press bottom bar pill for OSK to unfold</li> <li><i>quick-silent</i>: Silence device by pression Vol- on incoming calls</li> <li><i>shell-layout</i>: How to layout shell UI elements around cutouts and notches. <i>device</i>: Automatic based on device settings, <i>none</i>: No automatic layout.</li> <li><i>wwan-backend</i>: WWan backend to use</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.emergency-calls</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>enabled</i>: Whether emergency calls are enabled. This is experimental, please check if it works for your povider / in your country / for your sim card before relying on it.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.lockscreen</i></dd>
</dl> <ul> <li><i>require-unlock</i>: Whether unlock via password/pin is required</li> <li><i>shuffle-keypad</i>: Shuffle keys on keypad</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.plugins</i></dd>
</dl> <ul> <li><i>lockscreen</i>: The enabled lock screen plugins</li> <li><i>quick-settings</i>: The enabled custom quick settings</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.notifications</i></dd>
</dl> <ul> <li><i>wakeup-screen-categories</i>: Notification categories that trigger screen wakeup</li> <li><i>wakeup-screen-triggers</i>: What properties of a notification trigger screen wake-up</li> <li><i>wakeup-screen-urgency</i>: The lowest urgency that triggers screen wake-up (if via <i>wakeup-screen-triggers</i>)</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.plugins.launcher-box</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>folder</i>: The folder containing the desktop files to show in the launcher box</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.plugins.ticket-box</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>folder</i>: The folder containing the tickets to be presented on the lock screen.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>sm.puri.phosh.plugins.upcoming-events</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>days</i>: Number of days to show in the upcoming events list</dd>
</dl>
<ul> <li><i>org.gnome.desktop.app-folders.folder</i>: Folder support</li> <li><i>org.gnome.desktop.background</i>: Background wallpaper</li>
</ul> <ul> <li><i>picture-uri</i></li> <li><i>picture-uri-dark</i></li> <li><i>primary-color</i></li>
</ul> <p>E.g. to get the &quot;classic&quot; black overview back use:</p> 
<pre>gsettings set org.gnome.desktop.background picture-options none
gsettings set org.gnome.desktop.background primary-color '#000000'
</pre>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.interface1</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>show-battery-percentage</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.media-handling</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>automount</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.notifications</i></dd>
</dl> <ul> <li><i>show-banners</i> : Whether to show notification banners</li> <li><i>show-in-lockscreen</i> : Whether notifications should be shown on the lock screen</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.peripherals.touchscreen</i>: Touch screen to output mappings. Example for NexDock 360:</dd>
</dl> 
<pre>gsettings set org.gnome.desktop.peripherals.touchscreen:/org/gnome/desktop/peripherals/touchscreens/27c0:0819/ output &quot;\['Unknown', 'NexDock', '8R33926O00Q'\]&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.screensaver</i>:</dd>
</dl> <ul> <li><i>lock-delay</i></li> <li><i>lock-enabled</i></li> <li><i>picture-uri</i>: Lockscreen background image / wallpaper</li> <li><i>picture-options</i>: <i>none</i> disable lockscreen image</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>org.gnome.shell.keybindings</i></dd>
</dl> <ul> <li><i>toggle-message-tray</i></li> <li><i>toggle-overview</i></li>
</ul>
<h2>See also</h2>
<p><b>phosh(1)</b> <b>phoc.gsettings(5)</b> <b><a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b></p>
