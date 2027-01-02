---
title: "waybar-temperature(5)"
name: "waybar-temperature"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-temperature/"
description: "waybar – temperature module"
---

<p>waybar – temperature module</p> <h2>DESCRIPTION</h2>
<p>The <b>temperature</b> module displays the current temperature from a thermal zone.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>temperature</b></p>
<p><b>thermal-zone</b>: <br/> typeof: integer <br/> The thermal zone, as in <b>/sys/class/thermal/</b>.</p>
<p><b>hwmon-path</b>: <br/> typeof: string <br/> The temperature path to use, e.g. <b>/sys/class/hwmon/hwmon2/temp1_input</b> instead of one in <b>/sys/class/thermal/</b>.</p>
<p>This can also be an array of strings. In this case, waybar will check each item in the array and use the first valid one. This is suitable if you want to share the same configuration file among different machines with different hardware configurations.</p>
<p><b>hwmon-path-abs</b>: <br/> typeof: string <br/> The path of the hwmon-directory of the device, e.g. <b>/sys/devices/pci0000:00/0000:00:18.3/hwmon</b>. (Note that the subdirectory <b>hwmon/hwmon#</b>, where <b>#</b> is a number is not part of the path!) Has to be used together with <b>input-filename</b>.</p>
<p>This can also be an array of strings, for which, it just works like <b>hwmon-path</b>.</p>
<p><b>input-filename</b>: <br/> typeof: string <br/> The temperature filename of your <b>hwmon-path-abs</b>, e.g. <b>temp1_input</b></p>
<p><b>warning-threshold</b>: <br/> typeof: integer <br/> The threshold before it is considered warning (Celsius).</p>
<p><b>critical-threshold</b>: <br/> typeof: integer <br/> The threshold before it is considered critical (Celsius).</p>
<p><b>interval</b>: <br/> typeof: integer or float <br/> default: 10 <br/> The interval in which the information gets polled.</p>
<p><b>format-warning</b>: <br/> typeof: string <br/> The format to use when temperature is considered warning</p>
<p><b>format-critical</b>: <br/> typeof: string <br/> The format to use when temperature is considered critical</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {temperatureC}°C <br/> The format (Celsius/Fahrenheit/Kelvin) in which the temperature should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the current temperature (Celsius) and <b>critical-threshold</b> if available, the corresponding icon gets selected. The order is <b>low</b> to <b>high</b>.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: {temperatureC}°C <br/> The format for the tooltip</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in characters the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when you click on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{temperatureC}</b>: Temperature in Celsius.</p>
<p><b>{temperatureF}</b>: Temperature in Fahrenheit.</p>
<p><b>{temperatureK}</b>: Temperature in Kelvin.</p> <h2>EXAMPLES</h2> <pre> &quot;temperature&quot;: {
	// &quot;thermal-zone&quot;: 2,
	// &quot;hwmon-path&quot;: [&quot;/sys/class/hwmon/hwmon2/temp1_input&quot;, &quot;/sys/class/thermal/thermal_zone0/temp&quot;],
	// &quot;critical-threshold&quot;: 80,
	// &quot;format-critical&quot;: &quot;{temperatureC}°C &quot;,
	&quot;format&quot;: &quot;{temperatureC}°C &quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#temperature</b></li> <li><b>#temperature.warning</b></li> <li><b>#temperature.critical</b></li>
</ul>
