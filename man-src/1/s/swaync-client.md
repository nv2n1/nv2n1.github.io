---
title: "swaync-client(1)"
name: "swaync-client"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swaync-client/"
description: "swaync-client – Client executable"
---

<p>swaync-client – Client executable</p> <h2>USAGE</h2>
<p><b>swaync-client</b> [option]</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help options</p>
<p><b>-v, --version</b></p>
<p>Prints version</p>
<p><b>-R, --reload-config</b></p>
<p>Reload the config file</p>
<p><b>-rs, --reload-css</b></p>
<p>Reload the css file. Location change requires restart</p>
<p><b>-t, --toggle-panel</b></p>
<p>Toggle the notification panel</p>
<p><b>-op, --open-panel</b></p>
<p>Opens the notification panel</p>
<p><b>-cp, --close-panel</b></p>
<p>Closes the notification panel</p>
<p><b>-d, --toggle-dnd</b></p>
<p>Toggle and print the current dnd state</p>
<p><b>-D, --get-dnd</b></p>
<p>Print the current dnd state</p>
<p><b>-dn, --dnd-on</b></p>
<p>Turn dnd on and print the new dnd state</p>
<p><b>-df, --dnd-off</b></p>
<p>Turn dnd off and print the new dnd state</p>
<p><b>-I, --get-inhibited</b></p>
<p>Print if currently inhibited or not</p>
<p><b>-In, --get-num-inhibitors</b></p>
<p>Print number of inhibitors</p>
<p><b>-Ia, --inhibitor-add [APP_ID]</b></p>
<p>Add an inhibitor</p>
<p><b>-Ir, --inhibitor-remove [APP_ID]</b></p>
<p>Remove an inhibitor</p>
<p><b>-Ic, --inhibitors-clear</b></p>
<p>Clears all inhibitors</p>
<p><b>-c, --count</b></p>
<p>Print the current notification count</p>
<p><b>--hide-latest</b></p>
<p>Hides latest notification. Still shown in Control Center</p>
<p><b>--hide-all</b></p>
<p>Hides all notifications. Still shown in Control Center</p>
<p><b>--close-latest</b></p>
<p>Closes latest notification</p>
<p><b>-C, --close-all</b></p>
<p>Closes all notifications</p>
<p><b>-a, --action [ACTION_INDEX]</b></p>
<p>Invokes the action [ACTION_INDEX] (or 0) of the latest notification</p>
<p><b>-sw, --skip-wait</b></p>
<p>Doesn't wait when swaync hasn't been started</p>
<p><b>-s, --subscribe</b></p>
<p>Subscribe to notification add and close events</p>
<p><b>-swb, --subscribe-waybar</b></p>
<p>Subscribe to notification add and close events with waybar support. Read README for example</p>
<p><b>--change-cc-monitor</b></p>
<p>Changes the preferred control center monitor (resets on config reload)</p>
<p><b>--change-noti-monitor</b></p>
<p>Changes the preferred notification monitor (resets on config reload)</p>
