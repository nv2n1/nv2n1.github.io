---
title: "i3-with-shmlog(1)"
name: "i3-with-shmlog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-with-shmlog/"
description: "i3 – an improved tiling window manager"
---

<p>i3 – an improved tiling window manager</p> <h2>SYNOPSIS</h2>
<pre><code>i3 [-a] [-c configfile] [-C] [-d all] [-v] [-V]</code></pre><h2>OPTIONS</h2>
<p>-a</p>
<p>Disables autostart.</p>
<p>-c</p>
<p>Specifies an alternate configuration file path.</p>
<p>-C</p>
<p>Check the configuration file for validity and exit.</p>
<p>-d all</p>
<p>Enables debug logging. The <i>all</i> parameter is present for historical reasons.</p>
<p>-v</p>
<p>Display version number (and date of the last commit).</p>
<p>-V</p>
<p>Be verbose.</p>
<p>--force-xinerama</p>
<p>Use Xinerama instead of RandR. This option should only be used if you are stuck with the old nVidia closed source driver (older than 302.17) which does not support RandR.</p>
<p>--get-socketpath</p>
<p>Retrieve the i3 IPC socket path from X11, print it, then exit.</p>
<p>--shmlog-size &lt;limit&gt;</p>
<p>Limits the size of the i3 SHM log to &lt;limit&gt; bytes. Setting this to 0 disables SHM logging entirely. The default is 0 bytes.</p>
<p>--replace</p>
<p>Replace an existing window manager.</p> <h2>DESCRIPTION</h2> <h3>INTRODUCTION</h3>
<p>i3 was created because wmii, our favorite window manager at the time, didn’t provide some features we wanted (multi-monitor done right, for example), had some bugs, didn’t progress since quite some time and wasn’t easy to hack at all (source code comments/documentation completely lacking). Still, we think the wmii developers and contributors did a great job. Thank you for inspiring us to create i3.</p>
<p>Please be aware that i3 is primarily targeted at advanced users and developers.</p> <h3>IMPORTANT NOTE TO nVidia BINARY DRIVER USERS</h3>
<p>If you are using the nVidia binary graphics driver (also known as <i>blob</i>) before version 302.17, you need to use the --force-xinerama flag (in your ~/.xsession) when starting i3, like so:</p>
 <pre>exec i3 --force-xinerama -V &gt;&gt;~/.i3/i3log 2&gt;&amp;1</pre> <p>See also docs/multi-monitor for the full explanation.</p> <h3>TERMINOLOGY</h3>
<p>Tree</p>
<p>i3 keeps your layout in a tree data structure.</p>
<p>Window</p>
<p>An X11 window, like the Firefox browser window or a terminal emulator.</p>
<p>Floating Window</p>
<p>A window which &quot;floats&quot; on top of other windows. This style is used by i3 to display X11 windows with type &quot;dialog&quot;, such as the &quot;Print&quot; or &quot;Open File&quot; dialog boxes in many GUI applications. Use of floating windows can be fine-tuned with the for_window command (see HTML userguide).</p>
<p>Split container</p>
<p>A split container contains multiple other split containers or windows.</p><p>Containers can be used in various layouts. The default mode is called &quot;default&quot; and just resizes each client equally so that it fits.</p> <p>Workspace</p>
<p>A workspace is a set of containers. Other window managers call this &quot;Virtual Desktops&quot;.</p><p>In i3, each workspace is assigned to a specific virtual screen. By default, screen 1 has workspace 1, screen 2 has workspace 2 and so on... However, when you create a new workspace (by simply switching to it), it’ll be assigned the screen you are currently on.</p> <p>Output</p>
<p>Using XRandR, you can have an X11 screen spanning multiple real monitors. Furthermore, you can set them up in cloning mode or with positions (monitor 1 is left of monitor 2).</p><p>i3 uses the RandR API to query which outputs are available and which screens are connected to these outputs.</p> <h2>KEYBINDINGS</h2>
<p>Here is a short overview of the default keybindings:</p>
<p>Mod1+Enter</p>
<p>Open a new terminal emulator window.</p>
<p>Mod1+d</p>
<p>Open dmenu for starting any application by typing (part of) its name.</p>
<p>j/k/l/;</p>
<p>Direction keys (left, down, up, right). They are on your homerow (see the mark on your &quot;j&quot; key). Alternatively, you can use the cursor keys.</p>
<p>Mod1+&lt;direction&gt;</p>
<p>Focus window in &lt;direction&gt;.</p>
<p>Mod1+Shift+&lt;direction&gt;</p>
<p>Move window to &lt;direction&gt;.</p>
<p>Mod1+&lt;number&gt;</p>
<p>Switch to workspace &lt;number&gt;.</p>
<p>Mod1+Shift+&lt;number&gt;</p>
<p>Move window to workspace &lt;number&gt;.</p>
<p>Mod1+f</p>
<p>Toggle fullscreen mode.</p>
<p>Mod1+s</p>
<p>Enable stacking layout for the current container.</p>
<p>Mod1+e</p>
<p>Enable default layout for the current container.</p>
<p>Mod1+w</p>
<p>Enable tabbed layout for the current container.</p>
<p>Mod1+Shift+Space</p>
<p>Toggle tiling/floating for the current container.</p>
<p>Mod1+Space</p>
<p>Select the first tiling container if the current container is floating and vice-versa.</p>
<p>Mod1+Shift+q</p>
<p>Kills the current window. This is equivalent to &quot;clicking on the close button&quot;, meaning a polite request to the application to close this window. For example, Firefox will save its session upon such a request. If the application does not support that, the window will be killed and it depends on the application what happens.</p>
<p>Mod1+Shift+r</p>
<p>Restarts i3 in place. Your layout will be preserved.</p>
<p>Mod1+Shift+e</p>
<p>Exits i3.</p> <h2>FILES</h2> <h3>~/.config/i3/config (or ~/.i3/config)</h3>
<p>When starting, i3 looks for configuration files in the following order:</p>

<p>1.~/.config/i3/config (or $XDG_CONFIG_HOME/i3/config if set)</p>

<p>2.~/.i3/config</p>

<p>3./etc/xdg/i3/config (or $XDG_CONFIG_DIRS/i3/config if set)</p>

<p>4./etc/i3/config</p>
<p>You can specify a custom path using the -c option.</p>
<p><b>Sample configuration</b>.</p>
 <pre># i3 config file (v4)
# Font for window titles. Will also be used by the bar unless a different font
# is used in the bar {} block below.
# This font is widely installed, provides lots of unicode glyphs, right-to-left
# text rendering and scalability on retina/hidpi displays (thanks to pango).
font pango:DejaVu Sans Mono 8
# Before i3 v4.8, we used to recommend this one as the default:
# font -misc-fixed-medium-r-normal--13-120-75-75-C-70-iso10646-1
# The font above is very space-efficient, that is, it looks good, sharp and
# clear in small sizes. However, its unicode glyph coverage is limited, the old
# X core fonts rendering does not support right-to-left and this being a bitmap
# font, it doesn’t scale on retina/hidpi displays.
# use Mouse+Mod1 to drag floating windows to their wanted position
floating_modifier Mod1
# start a terminal
bindsym Mod1+Return exec /usr/bin/urxvt
# kill focused window
bindsym Mod1+Shift+q kill
# start dmenu (a program launcher)
bindsym Mod1+d exec /usr/bin/dmenu_run
# change focus
bindsym Mod1+j focus left
bindsym Mod1+k focus down
bindsym Mod1+l focus up
bindsym Mod1+semicolon focus right
# alternatively, you can use the cursor keys:
bindsym Mod1+Left focus left
bindsym Mod1+Down focus down
bindsym Mod1+Up focus up
bindsym Mod1+Right focus right
# move focused window
bindsym Mod1+Shift+j move left
bindsym Mod1+Shift+k move down
bindsym Mod1+Shift+l move up
bindsym Mod1+Shift+semicolon move right
# alternatively, you can use the cursor keys:
bindsym Mod1+Shift+Left move left
bindsym Mod1+Shift+Down move down
bindsym Mod1+Shift+Up move up
bindsym Mod1+Shift+Right move right
# split in horizontal orientation
bindsym Mod1+h split h
# split in vertical orientation
bindsym Mod1+v split v
# enter fullscreen mode for the focused container
bindsym Mod1+f fullscreen toggle
# change container layout (stacked, tabbed, default)
bindsym Mod1+s layout stacking
bindsym Mod1+w layout tabbed
bindsym Mod1+e layout default
# toggle tiling / floating
bindsym Mod1+Shift+space floating toggle
# change focus between tiling / floating windows
bindsym Mod1+space focus mode_toggle
# focus the parent container
bindsym Mod1+a focus parent
# focus the child container
#bindsym Mod1+d focus child
# switch to workspace
bindsym Mod1+1 workspace 1
bindsym Mod1+2 workspace 2
# ..
# move focused container to workspace
bindsym Mod1+Shift+1 move workspace 1
bindsym Mod1+Shift+2 move workspace 2
# ...
# reload the configuration file
bindsym Mod1+Shift+c reload
# restart i3 inplace (preserves your layout/session, can be used to upgrade i3)
bindsym Mod1+Shift+r restart
# exit i3 (logs you out of your X session)
bindsym Mod1+Shift+e exit
# display workspace buttons plus a statusline generated by i3status
bar {
    status_command i3status
}</pre>  <h3>~/.xsession</h3>
<p>This file is where you should configure your locales and start i3. It is run by your login manager (xdm, slim, gdm, ...) as soon as you login.</p>
<p><b>Sample xsession</b>.</p>
 <pre># Disable DPMS turning off the screen
xset -dpms
xset s off
# Disable bell
xset -b
# Enable zapping (C-A-&lt;Bksp&gt; kills X)
setxkbmap -option terminate:ctrl_alt_bksp
# Enforce correct locales from the beginning:
# LC_ALL is unset since it overwrites everything
# LANG=de_DE.UTF-8 is used, except for:
# LC_MESSAGES=C never translates program output
# LC_TIME=en_DK leads to yyyy-mm-dd hh:mm date/time output
unset LC_ALL
export LANG=de_DE.UTF-8
export LC_MESSAGES=C
export LC_TIME=en_DK.UTF-8
# Use XToolkit in java applications
export AWT_TOOLKIT=XToolkit
# Set background color
xsetroot -solid &quot;#333333&quot;
# Enable core dumps in case something goes wrong
ulimit -c unlimited
# Start i3 and log to ~/.local/share/i3/log
mkdir -p ~/.local/share/i3
echo &quot;Starting at $(date)&quot; &gt;&gt; ~/.local/share/i3/log
exec /usr/bin/i3 -V -d all &gt;&gt; ~/.local/share/i3/log</pre>  <h2>ENVIRONMENT</h2> <h3>I3SOCK</h3>
<p>This variable overwrites the IPC socket path (see userguide for default location). The IPC socket is used by external programs like <a href="/docs/linux/man/1-i3-msg/">i3-msg</a>(1), i3bar(1) or user-made scripts.</p> <h2>SEE ALSO</h2>
<p>You should have a copy of the userguide (featuring nice screenshots/graphics which is why this is not integrated into this manpage), the debugging guide, and the &quot;how to hack&quot; guide.</p>
<p>You can also access these documents online at <b>https://i3wm.org/</b></p>
<p><a href="/docs/linux/man/1-i3-input/">i3-input</a>(1), <a href="/docs/linux/man/1-i3-msg/">i3-msg</a>(1), i3bar(1), i3-nagbar(1), i3-config-wizard(1), i3-migrate-config-to-v4(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
