---
title: "unity-control-center(1)"
name: "unity-control-center"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unity-control-center/"
description: "unity-control-center – Configure Unity settings"
---

<p>unity-control-center – Configure Unity settings</p> <h2>SYNOPSIS</h2>
<pre><code>unity-control-center [OPTION...] [PANEL] [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p><b>unity-control-center</b> is a graphical user interface to configure various aspects of Unity.</p>
<p>When run without arguments, the shell displays the overview, which shows all available configuration panels. The overview allows to open individual panels by clicking on them. It also has a search entry to find panels by searching keywords.</p>
<p>It is also possible to specify a panel name as commandline argument to go directly to that panel. Individual panels may accept further arguments to specify which tab to open (for multi-tabbed panels) or which item to display (for panels with lists).</p>
<p>Note that <b>unity-control-center</b> is not meant to expose each and every setting that is available. The settings that can be found here represent what is considered useful and commonly needed options. For more exotic or uncommon options, you can look at <b>gnome-tweak-tool</b> or the <b>gsettings</b> commandline utility.</p> <h2>PANELS</h2>
<p>The following panel names can be specified:</p>
<p><b>background</b></p>
<p>The background panel lets you set your desktop background.</p>
<p><b>bluetooth</b></p>
<p>The bluetooth panel lets you configure your computer's Bluetooth adapter, and pair the computer with Bluetooth keyboards, phones, etc.</p>
<p><b>color</b></p>
<p>The color panel can calibrate monitors, web cams and printers for accurate color reproduction.</p>
<p><b>datetime</b></p>
<p>The datetime panel lets you set the timezone and time format.</p><p>Some operations in this panel affect all user accounts on the computer and require privieges.</p> <p><b>display</b></p>
<p>The display panel configures the resolution and arrangement of monitors and laptop panels. Note that monitors can be rearranged by drag-and-drop, and you can change which monitor is your main display by dragging the black bar.</p>
<p><b>info</b></p>
<p>The info panel shows a general overview of the system configuration. It also lets you change the default applications for various tasks and the handling of removable media.</p>
<p><b>keyboard</b></p>
<p>The keyboard panel can change how the keyboard reacts to key presses and lets you change keyboard shortcuts or create custom shortcuts.</p><p>You can open this panel on a specific tab by passing <b>typing</b> or <b>shortcuts</b> as extra argument.</p> <p><b>mouse</b></p>
<p>The mouse panel can change how mice and touchpads react to user input.</p>
<p><b>network</b></p>
<p>The network panel provides a view of available network devices (wired, wireless or mobile) and their current configuration. It also provides a way to create new VPN connections and configure proxy settings.</p>
<p><b>online-accounts</b></p>
<p>The online-accounts panel shows your configured online accounts and lets you add or remove accounts.</p>
<p><b>power</b></p>
<p>The power panel shows the fill level of batteries and can configure what happens when the computer is idle or runs out of battery.</p>
<p><b>printers</b></p>
<p>The printers panel shows all known printers and their status. It is possible to inspect queued print jobs and add new printers.</p><p>Some operations in this panel require privileges.</p> <p><b>region</b></p>
<p>The region panel contains regional settings such as the display language, formatting for times, dates, numbers, and input sources.</p><p>You can open this panel on a specific tab by passing <b>language</b>, <b>formats</b>, <b>layouts</b> or <b>system</b> as extra argument.</p> <p><b>screen</b></p>
<p>The screen panel contains settings that control the screen brightness and screen lock behavior.</p>
<p><b>sound</b></p>
<p>The sound panel shows all known sound devices and their configuration, including volume and balance settings.</p><p>You can open this panel on a specific tab by passing <b>output</b>, <b>input</b>, <b>hardware</b>, <b>effects</b> or <b>applications</b> as extra argument.</p> <p><b>universal-access</b></p>
<p>The universal-access panel contains settings for accessible technologies such as the screen reader, magnifier, screen keyboard and AccessX options.</p>
<p><b>user-accounts</b></p>
<p>The user-accounts panel shows all user accounts that exist on the computer and allows to change them in some ways, such as changing the user name, password or permissions. It also allows to create or remove accounts.</p><p>Some operations in this panel require privileges.</p> <p><b>wacom</b></p>
<p>the wacom panel shows connected Wacom graphics tablets and lets you calibrate and configure such devices.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--version</b></p>
<p>Prints the program version and exits.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enables verbose mode.</p>
<p><b>-o</b>, <b>--overview</b></p>
<p>Opens the overview.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1)</p>
