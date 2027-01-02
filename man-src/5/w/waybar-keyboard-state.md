---
title: "waybar-keyboard-state(5)"
name: "waybar-keyboard-state"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-keyboard-state/"
description: "waybar – keyboard-state module"
---

<p>waybar – keyboard-state module</p> <h2>DESCRIPTION</h2>
<p>The <b>keyboard-state</b> module displays the state of number lock, caps lock, and scroll lock.</p>
<p>You must be a member of the input group to use this module.</p> <h2>CONFIGURATION</h2>
<p><b>interval</b>: <br/> Deprecated, this module uses event loop now, the interval has no effect.</p>
<p>typeof: integer
<br/>
default: 1
<br/>
The interval, in seconds, to poll the keyboard state.</p>
<p><b>format</b>: <br/> typeof: string|object <br/> default: {name} {icon} <br/> The format, how information should be displayed. If a string, the same format is used for all keyboard states. If an object, the fields &quot;numlock&quot;, &quot;capslock&quot;, and &quot;scrolllock&quot; each specify the format for the corresponding state. Any unspecified states use the default format.</p>
<p><b>format-icons</b>: <br/> typeof: object <br/> default: {&quot;locked&quot;: &quot;locked&quot;, &quot;unlocked&quot;: &quot;unlocked&quot;} <br/> Based on the keyboard state, the corresponding icon gets selected. The same set of icons is used for number, caps, and scroll lock, but the icon is selected from the set independently for each. See <b>icons</b>.</p>
<p><b>numlock</b>: <br/> typeof: bool <br/> default: false <br/> Display the number lock state.</p>
<p><b>capslock</b>: <br/> typeof: bool <br/> default: false <br/> Display the caps lock state.</p>
<p><b>scrolllock</b>: <br/> typeof: bool <br/> default: false <br/> Display the scroll lock state.</p>
<p><b>device-path</b>: <br/> typeof: string <br/> default: chooses first valid input device <br/> Which libevdev input device to show the state of. Libevdev devices can be found in /dev/input. The device should support number lock, caps lock, and scroll lock events.</p>
<p><b>binding-keys</b>: <br/> typeof: array <br/> default: [58, 69, 70] <br/> Customize the key to trigger this module, the key number can be found in /usr/include/linux/input-event-codes.h or running sudo libinput debug-events --show-keycodes.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{name}</b>: Caps, Num, or Scroll.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p> <h2>ICONS</h2>
<p>The following <b>format-icons</b> can be set.</p>

<ul> <li><b>locked</b>: Will be shown when the keyboard state is locked. Default &quot;locked&quot;.</li> <li><b>unlocked</b>: Will be shown when the keyboard state is not locked. Default &quot;unlocked&quot;</li>
</ul> <h2>EXAMPLE:</h2> <pre>&quot;keyboard-state&quot;: {
	&quot;numlock&quot;: true,
	&quot;capslock&quot;: true,
	&quot;format&quot;: &quot;{name} {icon}&quot;,
	&quot;format-icons&quot;: {
		&quot;locked&quot;: &quot;&quot;,
		&quot;unlocked&quot;: &quot;&quot;
	}
}</pre> <h2>STYLE</h2>
<ul> <li><b>#keyboard-state</b></li> <li><b>#keyboard-state label</b></li> <li><b>#keyboard-state label.locked</b></li> <li><b>#keyboard-state label.numlock</b></li> <li><b>#keyboard-state label.numlock.locked</b></li> <li><b>#keyboard-state label.capslock</b></li> <li><b>#keyboard-state label.capslock.locked</b></li> <li><b>#keyboard-state label.scrolllock</b></li> <li><b>#keyboard-state label.scrolllock.locked</b></li>
</ul>
