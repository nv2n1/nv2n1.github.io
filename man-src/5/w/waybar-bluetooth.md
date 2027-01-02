---
title: "waybar-bluetooth(5)"
name: "waybar-bluetooth"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-bluetooth/"
description: "waybar – bluetooth module"
---

<p>waybar – bluetooth module</p> <h2>DESCRIPTION</h2>
<p>The <b>bluetooth</b> module displays information about a bluetooth controller and its connections.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>bluetooth</b></p>
<p><b>controller</b>: <br/> typeof: string <br/> Use the controller with the defined alias. Otherwise, a random controller is used. Recommended to define when there is more than 1 controller available to the system.</p>
<p><b>format-device-preference</b>: <br/> typeof: array <br/> A ranking of bluetooth devices, addressed by their alias. The order is from <b>first displayed</b> to <b>last displayed</b>. <br/> If this config option is not defined or none of the devices in the list are connected, it will fall back to showing the last connected device.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: <b> {status}</b> <br/> The format, how information should be displayed. This format is used when other formats aren't specified.</p>
<p><b>format-disabled</b>: <br/> typeof: string <br/> This format is used when the displayed controller is disabled.</p>
<p><b>format-off</b>: <br/> typeof: string <br/> This format is used when the displayed controller is turned off.</p>
<p><b>format-on</b>: <br/> typeof: string <br/> This format is used when the displayed controller is turned on with no devices connected.</p>
<p><b>format-connected</b>: <br/> typeof: string <br/> This format is used when the displayed controller is connected to at least 1 device.</p>
<p><b>format-no-controller</b>: <br/> typeof: string <br/> This format is used when no bluetooth controller can be found</p>
<p><b>format-icons</b>: <br/> typeof: array/object <br/> Based on the current battery percentage (see section <b>EXPERIMENTAL BATTERY PERCENTAGE FEATURE</b>), the corresponding icon gets selected. <br/> The order is <b>low</b> to <b>high</b>. Will only show the current battery percentage icon in the <b>*-connected-battery</b> config options. <br/> Or by the state if it is an object. It will fall back to the enabled state if its derivatives are not defined (on, off, connected).</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> The format, how information should be displayed in the tooltip. This format is used when other formats aren't specified.</p>
<p><b>tooltip-format-disabled</b>: <br/> typeof: string <br/> This format is used when the displayed controller is disabled.</p>
<p><b>tooltip-format-off</b>: <br/> typeof: string <br/> This format is used when the displayed controller is turned off.</p>
<p><b>tooltip-format-on</b>: <br/> typeof: string <br/> This format is used when the displayed controller is turned on with no devices connected.</p>
<p><b>tooltip-format-connected</b>: <br/> typeof: string <br/> This format is used when the displayed controller is connected to at least 1 device.</p>
<p><b>tooltip-format-no-controller</b>: <br/> typeof: string <br/> This format is used when no bluetooth controller can be found</p>
<p><b>tooltip-format-enumerate-connected</b>: <br/> typeof: string <br/> This format is used to define how each connected device should be displayed within the <b>device_enumerate</b> format replacement in the tooltip menu.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{status}</b>: Status of the bluetooth device.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p>
<p><b>{num_connections}</b>: Number of connections the displayed controller has.</p>
<p><b>{controller_address}</b>: Address of the displayed controller.</p>
<p><b>{controller_address_type}</b>: Address type of the displayed controller.</p>
<p><b>{controller_alias}</b>: Alias of the displayed controller.</p>
<p><b>{device_address}</b>: Address of the displayed device.</p>
<p><b>{device_address_type}</b>: Address type of the displayed device.</p>
<p><b>{device_alias}</b>: Alias of the displayed device.</p>
<p><b>{device_enumerate}</b>: Show a list of all connected devices, each on a separate line. Define the format of each device with the <b>tooltip-format-enumerate-connected</b> <br/> and/or <b>tooltip-format-enumerate-connected-battery</b> config options. Can only be used in the tooltip-related format options.</p> <h2>EXPERIMENTAL BATTERY PERCENTAGE FEATURE</h2>
<p>At the time of writing, the experimental features of BlueZ need to be turned on, for the battery percentage options listed below to work.</p> <h3>FORMAT REPLACEMENT</h3>
<p><b>{device_battery_percentage}</b>: Battery percentage of the displayed device if available. Use only in the config options defined below.</p> <h3>CONFIGURATION</h3>
<p><b>format-connected-battery</b>: <br/> typeof: string <br/> This format is used when the displayed device provides its battery percentage.</p>
<p><b>tooltip-format-connected-battery</b>: <br/> typeof: string <br/> This format is used when the displayed device provides its battery percentage.</p>
<p><b>tooltip-format-enumerate-connected-battery</b>: <br/> typeof: string <br/> This format is used to define how each connected device with a battery should be displayed within the <b>device_enumerate</b> format replacement option. <br/> When this config option is not defined, it will fall back on the <b>tooltip-format-enumerate-connected</b> config option.</p> <h2>EXAMPLES</h2> <pre>&quot;bluetooth&quot;: {
	// &quot;controller&quot;: &quot;controller1&quot;, // specify the alias of the controller if there are more than 1 on the system
	&quot;format&quot;: &quot; {status}&quot;,
	&quot;format-disabled&quot;: &quot;&quot;, // an empty format will hide the module
	&quot;format-connected&quot;: &quot; {num_connections} connected&quot;,
	&quot;tooltip-format&quot;: &quot;{controller_alias}\t{controller_address}&quot;,
	&quot;tooltip-format-connected&quot;: &quot;{controller_alias}\t{controller_address}\n\n{device_enumerate}&quot;,
	&quot;tooltip-format-enumerate-connected&quot;: &quot;{device_alias}\t{device_address}&quot;
}</pre>  <pre>&quot;bluetooth&quot;: {
	&quot;format&quot;: &quot; {status}&quot;,
	&quot;format-connected&quot;: &quot; {device_alias}&quot;,
	&quot;format-connected-battery&quot;: &quot; {device_alias} {device_battery_percentage}%&quot;,
	// &quot;format-device-preference&quot;: [ &quot;device1&quot;, &quot;device2&quot; ], // preference list deciding the displayed device
	&quot;tooltip-format&quot;: &quot;{controller_alias}\t{controller_address}\n\n{num_connections} connected&quot;,
	&quot;tooltip-format-connected&quot;: &quot;{controller_alias}\t{controller_address}\n\n{num_connections} connected\n\n{device_enumerate}&quot;,
	&quot;tooltip-format-enumerate-connected&quot;: &quot;{device_alias}\t{device_address}&quot;,
	&quot;tooltip-format-enumerate-connected-battery&quot;: &quot;{device_alias}\t{device_address}\t{device_battery_percentage}%&quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#bluetooth</b></li> <li><b>#bluetooth.disabled</b></li> <li><b>#bluetooth.off</b></li> <li><b>#bluetooth.on</b></li> <li><b>#bluetooth.connected</b></li> <li><b>#bluetooth.discoverable</b></li> <li><b>#bluetooth.discovering</b></li> <li><b>#bluetooth.pairable</b></li>
</ul>
