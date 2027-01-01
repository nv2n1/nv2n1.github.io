---

title: "gnome-control-center(1)"
name: "gnome-control-center"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-control-center/"
description: "gnome-control-center – Configure GNOME settings"
---

<p>gnome-control-center – Configure GNOME settings</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-control-center [OPTION...] [PANEL] [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-control-center</b> is a graphical user interface to configure various aspects of GNOME.</p>
<p>When run without arguments, the shell displays the overview, which shows all available configuration panels. The overview allows to open individual panels by clicking on them. It also has a search entry to find panels by searching keywords.</p>
<p>It is also possible to specify a panel name as commandline argument to go directly to that panel. Individual panels may accept further arguments to specify which tab to open (for multi-tabbed panels) or which item to display (for panels with lists).</p>
<p>Note that <b>gnome-control-center</b> is not meant to expose each and every setting that is available. The settings that can be found here represent what is considered useful and commonly needed options. For more exotic or uncommon options, you can look at <b>gnome-tweak-tool</b> or the <b>gsettings</b> commandline utility.</p> <h2>PANELS</h2>
<p>The following panel names can be specified:</p>
<p><b>applications</b></p>
<p>The applications panel lets you configure application permissions and default applications.</p>
<p><b>background</b></p>
<p>The background panel lets you set your desktop background.</p>
<p><b>bluetooth</b></p>
<p>The bluetooth panel lets you configure your computer's Bluetooth adapter, and pair the computer with Bluetooth keyboards, phones, etc.</p>
<p><b>color</b></p>
<p>The color panel can calibrate monitors, web cams and printers for accurate color reproduction.</p>
<p><b>display</b></p>
<p>The display panel configures the resolution and arrangement of monitors and laptop panels. Note that monitors can be rearranged by drag-and-drop, and you can change which monitor is your main display by dragging the black bar.</p>
<p><b>keyboard</b></p>
<p>The keyboard panel can change how the keyboard reacts to key presses and lets you change keyboard shortcuts or create custom shortcuts.</p><p>You can open this panel on a specific tab by passing <b>typing</b> or <b>shortcuts</b> as extra argument.</p> <p><b>mouse</b></p>
<p>The mouse panel can change how mice and touchpads react to user input.</p>
<p><b>multitasking</b></p>
<p>The multitasking panel lets you configure desktop features such as hot corners and workspaces.</p>
<p><b>network</b></p>
<p>The network panel provides a view of available network devices (wired, wireless or mobile) and their current configuration. It also provides a way to create new VPN connections and configure proxy settings.</p><p>You can open this panel on a specific dialog by passing <b>create-wifi</b>, <b>connect-hidden-wifi</b>, <b>connect-3g</b>, <b>connect-8021x-wifi</b> or <b>show-device</b> as extra argument. The last three parameters require an additional extra argument for the network object in the form <i>/org/freedesktop/NetworkManager/Devices/0</i>.</p> <p><b>notifications</b></p>
<p>The notifications panel provides a way to control the display of notifications.</p>
<p><b>online-accounts</b></p>
<p>The online-accounts panel shows your configured online accounts and lets you add or remove accounts.</p>
<p><b>power</b></p>
<p>The power panel shows the fill level of batteries and can configure what happens when the computer is idle or runs out of battery.</p>
<p><b>printers</b></p>
<p>The printers panel shows all known printers and their status. It is possible to inspect queued print jobs and add new printers.</p><p>Some operations in this panel require privileges.</p> <p><b>privacy</b></p>
<p>The privacy panel allows to control visible file usage history, temporary files, and name.</p>
<p><b>search</b></p>
<p>The search panel controls the results visible in the overview, and the files and folders to be indexed.</p>
<p><b>sharing</b></p>
<p>The sharing panel contains settings that control what is shared over the network.</p>
<p><b>sound</b></p>
<p>The sound panel shows all known sound devices and their configuration, including volume and balance settings.</p>
<p><b>system</b></p>
<p>The system panel contains settings for the system, such as date and time, language and region, users, and about this computer.</p>
<p><b>universal-access</b></p>
<p>The universal-access panel contains settings for accessible technologies such as the screen reader, magnifier, screen keyboard and AccessX options.</p>
<p><b>wacom</b></p>
<p>the wacom panel shows connected Wacom graphics tablets and lets you calibrate and configure such devices.</p>
<p><b>wellbeing</b></p>
<p>The wellbeing panel allows you to configure usage limits and breaks.</p>
<p><b>wifi</b></p>
<p>The wifi panel lets you configure your Wi-Fi connections.</p>
<p><b>wwan</b></p>
<p>The wwan panel lets you configure your mobile broadband connections.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--version</b></p>
<p>Prints the program version and exits.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enables verbose mode.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>Lists the available panels and exits.</p>
<p><b>-s</b> <i>term</i>, <b>--search</b> <i>term</i></p>
<p>Sets the following search term.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1)</p>
