---
title: "waybar-upower(5)"
name: "waybar-upower"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-upower/"
description: "waybar – upower module"
---

<p>waybar – upower module</p> <h2>DESCRIPTION</h2>
<p>The <b>upower</b> module displays the main battery capacity with all other upower compatible devices in the tooltip.</p> <h2>CONFIGURATION</h2>
<p><b>native-path</b>: <br/> typeof: string <br/> default: <br/> The battery to monitor. Refer to the https://upower.freedesktop.org/docs/UpDevice.html#UpDevice--native-path <br/> Can be obtained using `upower --dump`</p>
<p><b>model</b>: <br/> typeof: string <br/> default: <br/> The battery to monitor, based on the model. (this option is ignored if <b>native-path</b> is given). <br/> Can be obtained using `upower --dump`</p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> default: 20 <br/> Defines the size of the icons.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {percentage} <br/> The text format.</p>
<p><b>format-alt</b>: <br/> typeof: string <br/> default: {percentage} {time} <br/> The text format when toggled.</p>
<p><b>hide-if-empty</b>: <br/> typeof: bool <br/> default: true <br/> Defines visibility of the module if no devices can be found.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-spacing</b>: <br/> typeof: integer <br/> default: 4 <br/> Defines the spacing between the tooltip device name and device battery <br/> status.</p>
<p><b>tooltip-padding</b>: <br/> typeof: integer <br/> default: 4 <br/> Defines the spacing between the tooltip window edge and the tooltip content.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>show-icon</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable battery icon.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{percentage}</b>: The battery capacity in percentage</p>
<p><b>{time}</b>: An estimated time either until empty or until fully charged <br/> depending on the charging state.</p> <h2>EXAMPLES</h2> <pre>&quot;upower&quot;: {
	&quot;icon-size&quot;: 20,
	&quot;hide-if-empty&quot;: true,
	&quot;tooltip&quot;: true,
	&quot;tooltip-spacing&quot;: 20
}
</pre> <pre>&quot;upower&quot;: {
	&quot;native-path&quot;: &quot;/org/bluez/hci0/dev_D4_AE_41_38_D0_EF&quot;,
	&quot;icon-size&quot;: 20,
	&quot;hide-if-empty&quot;: true,
	&quot;tooltip&quot;: true,
	&quot;tooltip-spacing&quot;: 20
}
</pre> <pre>&quot;upower&quot;: {
	&quot;native-path&quot;: &quot;battery_sony_controller_battery_d0o27o88o32ofcoee&quot;,
	&quot;icon-size&quot;: 20,
	&quot;hide-if-empty&quot;: true,
	&quot;tooltip&quot;: true,
	&quot;tooltip-spacing&quot;: 20
}</pre> <pre>&quot;upower&quot;: {
	&quot;show-icon&quot;: false,
	&quot;hide-if-empty&quot;: true,
	&quot;tooltip&quot;: true,
	&quot;tooltip-spacing&quot;: 20
}
</pre> <h2>STYLE</h2>
<ul> <li><b>#upower</b></li> <li><b>#upower.charging</b></li> <li><b>#upower.discharging</b></li> <li><b>#upower.full</b></li> <li><b>#upower.empty</b></li> <li><b>#upower.unknown-status</b></li>
</ul>
