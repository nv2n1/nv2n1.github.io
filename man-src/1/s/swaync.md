---
title: "swaync(1)"
name: "swaync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swaync/"
description: "swaync – A simple notification daemon with a GTK gui for notifications and the control center"
---

<p>swaync – A simple notification daemon with a GTK gui for notifications and the control center</p> <h2>USAGE</h2>
<p><b>swaync</b> [option]</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help options</p>
<p><b>-v, --version</b></p>
<p>Prints version</p>
<p><b>-s, --style</b> &lt;CSS file&gt;</p>
<p>Use a custom Stylesheet file</p>
<p><b>--replace</b></p>
<p>Replace the currently running instance of SwayNotificationCenter</p>
<p><b>--skip-system-css</b></p>
<p>Skip trying to parse the packaged Stylesheet file. Useful for CSS debugging</p>
<p><b>--custom-system-css</b></p>
<p>Pick a custom CSS file to use as the &quot;system&quot; CSS. Useful for CSS debugging</p>
<p><b>-c, --config</b> &lt;Config file&gt;</p>
<p>Use a custom config file</p> <h2>Control Center Keyboard Shortcuts</h2>
<p><b>Up/Down</b>: Navigate notifications</p>
<p><b>Home</b>: Navigate to the latest notification</p>
<p><b>End</b>: Navigate to the oldest notification</p>
<p><b>Escape/Caps_Lock</b>: Close notification panel</p>
<p><b>Return</b>: Execute default action or close notification if none</p>
<p><b>Delete/BackSpace</b>: Close notification</p>
<p><b>Shift+C</b>: Close all notifications</p>
<p><b>Shift+D</b>: Toggle Do Not Disturb</p>
<p><b>Buttons 1-9</b>: Execute alternative actions</p>
<p><b>Left click button / actions</b>: Activate notification action</p>
<p><b>Middle/Right click notification</b>: Close notification</p> <h2>CONFIGURATION</h2>
<p>The main config file is located in <b>/etc/xdg/swaync/config.json</b>. Copy it over to your <b>~/.config/swaync/</b> folder to customize without needing root access.</p>
<p>To reload the config, you'll need to run <b>swaync-client --reload-config</b></p>
<p>For information on the config file format, see <b>swaync</b>(5)</p> <h2>Scripting</h2>
<p>Scripting rules and logic:</p>

<dl> 
<dt>1.</dt> 
<dd><b>Only one</b> script can be fired per notification</dd> 
<dt>2.</dt> 
<dd>Each script requires `exec` and at least one of the other properties</dd> 
<dt>3.</dt> 
<dd>All listed properties must match the notification for the script to be ran</dd> 
<dt>4.</dt> 
<dd>If any of the properties doesn't match, the script will be skipped</dd> 
<dt>5.</dt> 
<dd>If a notification doesn't include one of the properties, that property will be skipped</dd>
</dl>
<p>Notification information can be printed into a terminal by running <b>G_MESSAGES_DEBUG=all swaync</b> (when a notification appears).</p>
<p>Config properties:</p>
 <pre>{
	&quot;scripts&quot;: {
		&quot;example-script&quot;: {
			&quot;exec&quot;: &quot;Your shell command or script here...&quot;,
			&quot;app-name&quot;: &quot;Notification app-name Regex&quot;,
			&quot;summary&quot;: &quot;Notification summary Regex&quot;,
			&quot;body&quot;: &quot;Notification body Regex&quot;,
			&quot;urgency&quot;: &quot;Low or Normal or Critical&quot;,
			&quot;category&quot;: &quot;Notification category Regex&quot;
		}
	}
	other non scripting properties...
}</pre> <p><b>config.json</b> example:</p>
 <pre>{
	&quot;scripts&quot;: {
		// This script will only run when Spotify sends a notification containing
		// that exact summary and body
		&quot;example-script&quot;: {
			&quot;exec&quot;: &quot;~/.config/swaync/myRickRollScript.sh&quot;,
			&quot;app-name&quot;: &quot;Spotify&quot;
			&quot;summary&quot;: &quot;Never Gonna Give You Up&quot;,
			&quot;body&quot;: &quot;Rick Astley - Whenever You Need Somebody&quot;
		}
	}
	other non scripting properties...
}</pre> <h3>Disable scripting</h3>
<p>To completely disable scripting, the project needs to be built like so:</p>
 <pre>meson build -Dscripting=false
ninja -C build
meson install -C build</pre> <h2>Waybar Example</h2>
<p>This example requires <b>NotoSansMono Nerd Font</b> to get the icons looking right</p>
<p>Waybar config</p>
 <pre>&quot;custom/notification&quot;: {
	&quot;tooltip&quot;: false,
	&quot;format&quot;: &quot;{icon}&quot;,
	&quot;format-icons&quot;: {
		&quot;notification&quot;: &quot;&lt;span foreground='red'&gt;&lt;sup&gt;&lt;/sup&gt;&lt;/span&gt;&quot;,
		&quot;none&quot;: &quot;&quot;,
		&quot;dnd-notification&quot;: &quot;&lt;span foreground='red'&gt;&lt;sup&gt;&lt;/sup&gt;&lt;/span&gt;&quot;,
		&quot;dnd-none&quot;: &quot;&quot;,
		&quot;inhibited-notification&quot;: &quot;&lt;span foreground='red'&gt;&lt;sup&gt;&lt;/sup&gt;&lt;/span&gt;&quot;,
		&quot;inhibited-none&quot;: &quot;&quot;,
		&quot;dnd-inhibited-notification&quot;: &quot;&lt;span foreground='red'&gt;&lt;sup&gt;&lt;/sup&gt;&lt;/span&gt;&quot;,
		&quot;dnd-inhibited-none&quot;: &quot;&quot;
	},
	&quot;return-type&quot;: &quot;json&quot;,
	&quot;exec-if&quot;: &quot;which swaync-client&quot;,
	&quot;exec&quot;: &quot;swaync-client -swb&quot;,
	&quot;on-click&quot;: &quot;swaync-client -t -sw&quot;,
	&quot;on-click-right&quot;: &quot;swaync-client -d -sw&quot;,
	&quot;escape&quot;: true
},</pre> <p>Waybar css file</p>
 <pre>#custom-notification {
	font-family: &quot;NotoSansMono Nerd Font&quot;;
}</pre>
