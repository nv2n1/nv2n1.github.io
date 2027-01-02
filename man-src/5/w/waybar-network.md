---
title: "waybar-network(5)"
name: "waybar-network"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-network/"
description: "waybar – network module"
---

<p>waybar – network module</p> <h2>DESCRIPTION</h2>
<p>The <b>network</b> module displays information about the current network connections.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>network</b></p>
<p><b>interface</b>: <br/> typeof: string <br/> Use the defined interface instead of auto-detection. Accepts wildcard.</p>
<p><b>rfkill</b>: <br/> typeof: bool <br/> default: true <br/> If enabled, the <b>disabled</b> format will be used when rfkill is blocking wlan interfaces.</p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 60 <br/> The interval in which the network information gets polled (e.g. signal strength).</p>
<p><b>family</b>: <br/> typeof: string <br/> default: <b>ipv4</b> <br/> The address family that is used for the format replacement {ipaddr} and to determine if a network connection is present. Set it to ipv4_6 to display both.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: <b>{ifname}</b> <br/> The format, how information should be displayed. This format is used when other formats aren't specified.</p>
<p><b>format-ethernet</b>: <br/> typeof: string <br/> This format is used when an ethernet interface is displayed.</p>
<p><b>format-wifi</b>: <br/> typeof: string <br/> This format is used when a wireless interface is displayed.</p>
<p><b>format-linked</b>: <br/> typeof: string <br/> This format is used when a linked interface with no IP address is displayed.</p>
<p><b>format-disconnected</b>: <br/> typeof: string <br/> This format is used when the displayed interface is disconnected.</p>
<p><b>format-disabled</b>: <br/> typeof: string <br/> This format is used when rfkill is blocking wlan interfaces.</p>
<p><b>format-icons</b>: <br/> typeof: array/object <br/> Based on the current signal strength, the corresponding icon gets selected. <br/> The order is <b>low</b> to <b>high</b>. Or by the state if it is an object.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> The format, how information should be displayed in the tooltip. This format is used when other formats aren't specified.</p>
<p><b>tooltip-format-ethernet</b>: <br/> typeof: string <br/> This format is used when an ethernet interface is displayed.</p>
<p><b>tooltip-format-wifi</b>: <br/> typeof: string <br/> This format is used when a wireless interface is displayed.</p>
<p><b>tooltip-format-disconnected</b>: <br/> typeof: string <br/> This format is used when the displayed interface is disconnected.</p>
<p><b>tooltip-format-disabled</b>: <br/> typeof: string <br/> This format is used when rfkill is blocking wlan interfaces.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{ifname}</b>: Name of the network interface.</p>
<p><b>{ipaddr}</b>: The first IP of the interface.</p>
<p><b>{gwaddr}</b>: The default gateway for the interface</p>
<p><b>{netmask}</b>: The subnetmask corresponding to the IP(V4).</p>
<p><b>{netmask6}</b>: The subnetmask corresponding to the IP(V6).</p>
<p><b>{cidr}</b>: The subnetmask corresponding to the IP(V4) in CIDR notation.</p>
<p><b>{cidr6}</b>: The subnetmask corresponding to the IP(V6) in CIDR notation.</p>
<p><b>{essid}</b>: Name (SSID) of the wireless network.</p>
<p><b>{bssid}</b>: MAC address (BSSID) of the wireless access point.</p>
<p><b>{signalStrength}</b>: Signal strength of the wireless network.</p>
<p><b>{signaldBm}</b>: Signal strength of the wireless network in dBm.</p>
<p><b>{frequency}</b>: Frequency of the wireless network in GHz.</p>
<p><b>{bandwidthUpBits}</b>: Instant up speed in bits/seconds.</p>
<p><b>{bandwidthDownBits}</b>: Instant down speed in bits/seconds.</p>
<p><b>{bandwidthTotalBits}</b>: Instant total speed in bits/seconds.</p>
<p><b>{bandwidthUpOctets}</b>: Instant up speed in octets/seconds.</p>
<p><b>{bandwidthDownOctets}</b>: Instant down speed in octets/seconds.</p>
<p><b>{bandwidthTotalOctets}</b>: Instant total speed in octets/seconds.</p>
<p><b>{bandwidthUpBytes}</b>: Instant up speed in bytes/seconds.</p>
<p><b>{bandwidthDownBytes}</b>: Instant down speed in bytes/seconds.</p>
<p><b>{bandwidthTotalBytes}</b>: Instant total speed in bytes/seconds.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p> <h2>EXAMPLES</h2> <pre>&quot;network&quot;: {
	&quot;interface&quot;: &quot;wlp2s0&quot;,
	&quot;format&quot;: &quot;{ifname}&quot;,
	&quot;format-wifi&quot;: &quot;{essid} ({signalStrength}%) &quot;,
	&quot;format-ethernet&quot;: &quot;{ifname} &quot;,
	&quot;format-disconnected&quot;: &quot;&quot;, //An empty format will hide the module.
	&quot;format-disconnected&quot;: &quot;&quot;,
	&quot;tooltip-format&quot;: &quot;{ifname}&quot;,
	&quot;tooltip-format-wifi&quot;: &quot;{essid} ({signalStrength}%) &quot;,
	&quot;tooltip-format-ethernet&quot;: &quot;{ifname} &quot;,
	&quot;tooltip-format-disconnected&quot;: &quot;Disconnected&quot;,
	&quot;max-length&quot;: 50
}</pre> <h2>STYLE</h2>
<ul> <li><b>#network</b></li> <li><b>#network.disconnected</b></li> <li><b>#network.disabled</b></li> <li><b>#network.linked</b></li> <li><b>#network.ethernet</b></li> <li><b>#network.wifi</b></li>
</ul>
