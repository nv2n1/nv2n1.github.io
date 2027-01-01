---
title: "xscreensaver-settings(1)"
name: "xscreensaver-settings"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-settings/"
description: "xscreensaver-settings – configure and control the xscreensaver daemon"
---

<p>xscreensaver-settings – configure and control the xscreensaver daemon</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-settings [--display host:display.screen] [--debug]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xscreensaver-settings</i> program is a graphical front-end for setting the parameters used by the <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) daemon. It is a tool for editing the <i>~/.xscreensaver</i> file, and for demoing the various display modes.</p>
<p>The main window consists of a menu bar and two tabbed pages. The first page is for editing the list of demos, and the second is for editing various other parameters of the screensaver.</p> <h2>MENU COMMANDS</h2>
<p>All of these commands are on either the <b>File</b> or <b>Help</b> menus:</p>
<dl> 
<dt><b>Blank Screen Now</b></dt> 
<dd>Activates the background <i>xscreensaver</i> daemon, which will then run a demo at random. This is the same as running <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1) with the <i>--activate</i> option.</dd> 
<dt><b>Lock Screen Now</b></dt> 
<dd>Just like <b>Blank Screen Now</b>, except the screen will be locked as well (even if it is not configured to lock all the time.) This is the same as running <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1) with the <i>--lock</i> option.</dd> 
<dt><b>Kill Daemon</b></dt> 
<dd>If the xscreensaver daemon is running on this screen, kill it. This is the same as running <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1) with the <i>--exit</i> option.</dd> 
<dt><b>Restart Daemon</b></dt> 
<dd>If the xscreensaver daemon is running on this screen, kill it. Then launch it again. This is the same as doing &quot;<i>xscreensaver-command --exit</i>&quot; followed by &quot;<i>xscreensaver</i>&quot;. <p>Note that it is <i>not</i> the same as doing &quot;<i>xscreensaver-command --restart</i>&quot;.</p> </dd> 
<dt><b>Exit</b></dt> 
<dd>Exits the <i>xscreensaver-settings</i> program (this program) without affecting the background <i>xscreensaver</i> daemon, if any.</dd> 
<dt><b>About...</b></dt> 
<dd>Displays the version number of this program, <i>xscreensaver-settings</i>.</dd> 
<dt><b>Documentation...</b></dt> 
<dd>Opens up a web browser looking at the XScreenSaver web page, where you can find online copies of the <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-settings</b>(1), and <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1) manuals.</dd>
</dl> <h2>DISPLAY MODES TAB</h2>
<p>This page contains a list of the names of the various display modes, a preview area, and some fields that let you configure screen saver behavior.</p> <h3>Mode</h3>
<p>This option menu controls the activation behavior of the screen saver. The options are:</p> <dl> 
<dt><b>Disable Screen Saver</b></dt> 
<dd>Don't ever blank the screen, and don't ever allow the monitor to power down.</dd> 
<dt><b>Blank Screen Only</b></dt> 
<dd>When blanking the screen, just go black: don't run any graphics.</dd> 
<dt><b>Only One Screen Saver</b></dt> 
<dd>When blanking the screen, only ever use one particular display mode (the one selected in the list.)</dd> 
<dt><b>Random Screen Saver</b></dt> 
<dd>When blanking the screen, select a random display mode from among those that are enabled and applicable. If there are multiple monitors connected, run a different display mode on each one. This is the default.</dd> 
<dt><b>Random Same Saver</b></dt> 
<dd>This is just like <b>Random Screen Saver</b>, except that the <i>same</i> randomly-chosen display mode will be run on all monitors, instead of different ones on each.</dd>
</dl> <h3>Demo List</h3>
<p>Double-clicking in the list on the left will let you try out the indicated demo. The screen will go black, and the program will run in full-screen mode, just as it would if the <i>xscreensaver</i> daemon had launched it. Clicking the mouse again will stop the demo and un-blank the screen.</p>
<p>Single-clicking in the list will run it in the small preview pane on the right. (But beware: many of the display modes behave somewhat differently when running in full-screen mode, so the scaled-down view might not give an accurate impression.)</p>
<p>When <b>Mode</b> is set to <b>Random Screen Saver</b>, each name in the list has a checkbox next to it: this controls whether this display mode is enabled. If it is unchecked, then that mode will not be chosen. (Though you can still run it explicitly by double-clicking on its name.)</p>
<p>If the list has focus, you can type any character to search within it.</p> <h3>Arrow Buttons</h3>
<p>Beneath the list are a pair of up and down arrows. Clicking on the down arrow will select the next item in the list, and then run it in full-screen mode, just as if you had double-clicked on it. The up arrow goes the other way. This is just a shortcut for trying out all of the display modes in turn.</p> <h3>Blank After</h3>
<p>After the user has been idle this long, the <i>xscreensaver</i> daemon will blank the screen.</p> <h3>Cycle After</h3>
<p>After the screensaver has been running for this long, the currently running graphics demo will be killed, and a new one started. If this is 0, then the graphics demo will never be changed: only one demo will run until the screensaver is deactivated by user activity.</p>
<p>If there are multiple screens, the savers are staggered slightly so that while they all change every <i>cycle</i> minutes, they don't all change at the same time.</p> <h3>Lock Screen</h3>
<p>When this is checked, the screen will be locked when it activates.</p> <h3>Lock Screen After</h3>
<p>This controls the length of the &quot;grace period&quot; between when the screensaver activates, and when the screen becomes locked. For example, if this is 5 minutes, and <i>Blank After</i> is 10 minutes, then after 10 minutes, the screen would blank. If there was user activity at 12 minutes, no password would be required to un-blank the screen. But, if there was user activity at 15 minutes or later (that is, <i>Lock Screen After</i> minutes after activation) then a password would be required. The default is 0, meaning that if locking is enabled, then a password will be required as soon as the screen blanks.</p> <h3>Preview</h3>
<p>This button, below the small preview window, runs the demo in full-screen mode so that you can try it out. This is the same thing that happens when you double-click an element in the list. Click the mouse to dismiss the full-screen preview.</p> <h3>Settings</h3>
<p>This button will pop up a dialog where you can configure settings specific to the display mode selected in the list.</p> <h2>SETTINGS DIALOG</h2>
<p>When you click on the <i>Settings</i> button on the <i>Display Modes</i> tab, a configuration dialog will pop up that lets you customize settings of the selected display mode. Each display mode has its own custom set of configuration controls.</p> <h2>ADVANCED TAB</h2>
<p>This tab lets you change various settings used by the xscreensaver daemon itself, as well as some global options shared by all of the display modes.</p> <h3>Image Manipulation</h3>
<p>Some of the graphics hacks manipulate images. These settings control where those source images come from. The savers load images by running the <b>xscreensaver-getimage</b>(6) and <b>xscreensaver-getimage-file</b>(6) programs.</p> <dl> 
<dt><b>Grab Desktop Images</b></dt> 
<dd>If this option is selected, then savers are allowed to manipulate the desktop image, that is, a display mode might draw a picture of your desktop melting, or being distorted in some way. The security-paranoid might want to disable this option, because if it is set, it means that the windows on your desktop will occasionally be visible while your screen is locked. Others will not be able to <i>do</i> anything, but they may be able to <i>see</i> whatever you left on your screen.</dd> 
<dt><b>Grab Video Frames</b></dt> 
<dd>If your system has a camera or other video input, selecting this option may allow the image-manipulating modes to grab a still-frame of video to operate on.</dd> 
<dt><b>Choose Random Image</b></dt> 
<dd>If this option is set, then the image-manipulating modes will select a random image file to operate on, from the specified source. That source may be a local directory, which will be recursively searched for images. Or, it may be the URL of an RSS or Atom feed (e.g., a Flickr gallery), in which case a random image from that feed will be selected instead. The contents of the feed will be cached locally and refreshed periodically as needed.</dd>
</dl>
<p>If more than one of the above image-related options are selected, then one will be chosen at random. If none of them are selected, then an image of video colorbars will be used instead.</p> <h3>Text Manipulation</h3>
<p>Some of the display modes display and manipulate text. The following options control how that text is generated. The savers load text by running the <b>xscreensaver-text</b>(6) program.</p> <dl> 
<dt><b>Host Name and Time</b></dt> 
<dd>If this checkbox is selected, then the text used by the screen savers will be the local host name, OS version, date, time, and system load.</dd> 
<dt><b>Text</b></dt> 
<dd>If this checkbox is selected, then the literal text typed in the field to its right will be used. If it contains % escape sequences, they will be expanded as per <b>strftime</b>(2).</dd> 
<dt><b>Text File</b></dt> 
<dd>If this checkbox is selected, then the contents of the corresponding file will be displayed.</dd> 
<dt><b>Program</b></dt> 
<dd>If this checkbox is selected, then the given program will be run, repeatedly, and its output will be displayed.</dd> 
<dt><b>URL</b></dt> 
<dd>If this checkbox is selected, then the given web page will be downloaded and displayed repeatedly. If the document contains HTML, RSS, or Atom, it will be converted to plain-text first. <p>Note: this re-downloads the document every time the screen saver runs out of text, so it will probably be hitting that web server multiple times a minute.</p> </dd>
</dl> <h3>Power Management Settings</h3>
<p>These settings control whether, and when, your monitor powers down.</p> <dl> 
<dt><b>Power Management Enabled</b></dt> 
<dd>Whether the monitor should be powered down after a period of inactivity. <p>If this option is grayed out, it means your X server does not support the XDPMS extension, and so control over the monitor's power state is not available.</p> </dd> 
<dt><b>Standby After</b></dt> 
<dd>If <i>Power Management Enabled</i> is selected, the monitor will go black after this much idle time. (Graphics demos will stop running, also.)</dd> 
<dt><b>Suspend After</b></dt> 
<dd>If <i>Power Management Enabled</i> is selected, the monitor will go into power-saving mode after this much idle time. This duration should be greater than or equal to <i>Standby</i>.</dd> 
<dt><b>Off After</b></dt> 
<dd>If <i>Power Management Enabled</i> is selected, the monitor will fully power down after this much idle time. This duration should be greater than or equal to <i>Suspend</i>.</dd> 
<dt><b>Quick Power-off in Blank Only Mode</b></dt> 
<dd>If the display mode is set to <i>Blank Screen Only</i> and this is checked, then the monitor will be powered off immediately upon blanking, regardless of the other power-management settings. In this way, the power management idle-timers can be completely disabled, but the screen will be powered off when black.</dd>
</dl> <h3>Blanking</h3>
<p>These options control how the screen fades to or from black when a screen saver begins or ends.</p> <dl> 
<dt><b>Fade To Black When Blanking</b></dt> 
<dd>If selected, then when the screensaver activates, the current contents of the screen will fade to black instead of simply winking out.</dd> 
<dt><b>Unfade From Black When Unblanking</b></dt> 
<dd>The opposite: if selected, then when the screensaver deactivates, the original contents of the screen will fade in from black instead of appearing immediately. This is only done if <i>Fade To Black</i> is also selected.</dd> 
<dt><b>Fade Duration</b></dt> 
<dd>When fading or unfading are selected, this controls how long the fade will take.</dd>
</dl> <h3>Theme</h3>
<p>This option menu lists the color schemes available for use on the unlock dialog.</p>
<p>There are more settings than these available, but these are the most commonly used ones; see the manual for <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) for other parameters that can be set by editing the <i>~/.xscreensaver</i> file, or the X resource database.</p> <h2>COMMAND-LINE OPTIONS</h2>
<p><i>xscreensaver-settings</i> accepts the following command line options.</p>
<dl> 
<dt><b>--display <i>host:display.screen</i></b></dt> 
<dd>The X display to use. The <i>xscreensaver-settings</i> program will open its window on that display, and also control the <i>xscreensaver</i> daemon that is managing that same display.</dd> 
<dt><b>--debug</b></dt> 
<dd>Causes lots of diagnostics to be printed on stderr.</dd>
</dl>
<p>The <i>xscreensaver</i> and <i>xscreensaver-settings</i> processes must run on the same machine, or at least, on two machines that share a file system. When <i>xscreensaver-settings</i> writes a new version of the <i>~/.xscreensaver</i> file, <i>xscreensaver</i> needs to see that same file, or it won't work.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>PATH</b></dt> 
<dd>to find the sub-programs to run. However, note that the sub-programs actually launched by <i>xscreensaver-settings</i> for display in the inline preview pane, but are launched by the <i>xscreensaver</i> daemon when run full screen, so the <b>$PATH</b> setting in both processes matters.</dd> 
<dt><b>HOME</b></dt> 
<dd>for the directory in which to read and write the <i>.xscreensaver</i> file.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>HTTP_PROXY, HTTPS_PROXY, http_proxy, or https_proxy</b></dt> 
<dd>to get the default proxy host and port.</dd>
</dl> <h2>UPGRADES</h2>
<p>The latest version of xscreensaver, an online version of this manual, and a FAQ can always be found at https://www.jwz.org/xscreensaver/</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1), <b>xscreensaver-getimage</b>(6), <b>xscreensaver-getimage-file</b>(6), <b>xscreensaver-getimage-video</b>(6), <b>xscreensaver-text</b>(6)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992-2022 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;.</p>
<p>Please let me know if you find any bugs or make any improvements.</p>
