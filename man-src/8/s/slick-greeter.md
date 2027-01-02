---
title: "slick-greeter(8)"
name: "slick-greeter"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slick-greeter/"
description: "slick-greeter – distro agnostic LightDM greeter"
---

<p>slick-greeter – distro agnostic LightDM greeter</p> <h2>SYNOPSIS</h2>
<pre><code>slick-greeter [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Slick Greeter</b> is a LightDM greeter for all desktops. It is run by the LightDM daemon if configured in lightdm.conf. It is not normally run by a user, but can run in a test mode with the --test-mode option. This allows the interface to be tested without installing an updated version.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Show release version.</dd> 
<dt><b>--test-mode</b></dt> 
<dd>Run the greeter in a test mode inside the current X session.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show help options.</dd>
</dl> <h2>Configuration File-Format</h2>
<dl> 
<dt><b>/etc/lightdm/slick-greeter.conf</b></dt> 
 
<dt>Available configuration options are listed below.</dt> 
 
<dt><b>background=</b></dt> 
<dd>Background file to use, either an image path or a color (e.g. #772953)</dd> 
<dt><b>background-color=</b></dt> 
<dd>Background color (e.g. #772953), set before wallpaper is seen</dd> 
<dt><b>draw-user-backgrounds=</b></dt> 
<dd>Whether to draw user backgrounds (true or false)</dd> 
<dt><b>draw-grid=</b></dt> 
<dd>Whether to draw an overlay grid (true or false)</dd> 
<dt><b>show-hostname=</b></dt> 
<dd>Whether to show the hostname in the menubar (true or false)</dd> 
<dt><b>show-keyboard=</b></dt> 
<dd>Whether to show the keyboard indicator in the menubar (true or false)</dd> 
<dt><b>show-a11y=</b></dt> 
<dd>Whether to show the accessibility options in the menubar (true or false)</dd> 
<dt><b>show-power=</b></dt> 
<dd>Whether to show the power indicator in the menubar (true or false)</dd> 
<dt><b>show-clock=</b></dt> 
<dd>Whether to show the clock in the menubar (true or false)</dd> 
<dt><b>show-quit=</b></dt> 
<dd>Whether to show the quit menu in the menubar (true or false)</dd> 
<dt><b>logo=</b></dt> 
<dd>Logo file to use</dd> 
<dt><b>other-monitors-logo=</b></dt> 
<dd>Logo file to use for other monitors</dd> 
<dt><b>theme-name=</b></dt> 
<dd>GTK+ theme to use</dd> 
<dt><b>icon-theme-name=</b></dt> 
<dd>Icon theme to use</dd> 
<dt><b>font-name=</b></dt> 
<dd>Font to use</dd> 
<dt><b>xft-antialias=</b></dt> 
<dd>Whether to antialias Xft fonts (true or false)</dd> 
<dt><b>xft-dpi=</b></dt> 
<dd>Resolution for Xft in dots per inch</dd> 
<dt><b>xft-hintstyle=</b></dt> 
<dd>What degree of hinting to use (hintnone/hintslight/hintmedium/hintfull)</dd> 
<dt><b>xft-rgba=</b></dt> 
<dd>Type of subpixel antialiasing (none/rgb/bgr/vrgb/vbgr)</dd> 
<dt><b>onscreen-keyboard=</b></dt> 
<dd>Whether to enable the onscreen keyboard (true or false)</dd> 
<dt><b>high-contrast=</b></dt> 
<dd>Whether to use a high contrast theme (true or false)</dd> 
<dt><b>screen-reader=</b></dt> 
<dd>Whether to enable the screen reader (true or false)</dd> 
<dt><b>play-ready-sound=</b></dt> 
<dd>A sound file to play when the greeter is ready</dd> 
<dt><b>hidden-users=</b></dt> 
<dd>List of usernames that are hidden until a special key combination is hit</dd> 
<dt><b>group-filter=</b></dt> 
<dd>List of groups that users must be part of to be shown (empty list shows all users)</dd> 
<dt><b>enable-hidpi=</b></dt> 
<dd>Whether to enable HiDPI support (on/off/auto)</dd> 
<dt><b>only_on_monitor=</b></dt> 
<dd>Sets the monitor on which to show the login window, -1 means &quot;follow the mouse&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lightdm</b></p>
