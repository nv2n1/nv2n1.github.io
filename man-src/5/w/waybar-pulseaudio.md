---
title: "waybar-pulseaudio(5)"
name: "waybar-pulseaudio"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-pulseaudio/"
description: "waybar – pulseaudio module"
---

<p>waybar – pulseaudio module</p> <h2>DESCRIPTION</h2>
<p>The <b>pulseaudio</b> module displays the current volume reported by PulseAudio.</p>
<p>Additionally, you can control the volume by scrolling <b>up</b> or <b>down</b> while the cursor is over the module.</p> <h2>CONFIGURATION</h2>
<p><b>format</b>: <br/> typeof: string <br/> default: {volume}% <br/> The format, how information should be displayed. This format is used when other formats aren't specified.</p>
<p><b>format-bluetooth</b>: <br/> typeof: string <br/> This format is used when using bluetooth speakers.</p>
<p><b>format-muted</b>: <br/> typeof: string <br/> This format is used when the sound is muted.</p>
<p><b>format-source</b>: <br/> typeof: string <br/> default: {volume}% <br/> This format used for the source.</p>
<p><b>format-source-muted</b>: <br/> typeof: string <br/> This format is used when the source is muted.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the current port name and volume, the corresponding icon gets selected. The order is <b>low</b> to <b>high</b>. See <b>Icons</b>.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of volume states which get activated on certain volume levels. See <b>waybar-states(5)</b>.</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>scroll-step</b>: <br/> typeof: float <br/> default: 1.0 <br/> The speed at which to change the volume when scrolling.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module. This replaces the default behaviour of volume control.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module. This replaces the default behaviour of volume control.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>reverse-scrolling</b>: <br/> typeof: bool <br/> Option to reverse the scroll direction for touchpads.</p>
<p><b>reverse-mouse-scrolling</b>: <br/> typeof: bool <br/> Option to reverse the scroll direction for mice.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>max-volume</b>: <br/> typeof: integer <br/> default: 100 <br/> The maximum volume that can be set, in percentage.</p>
<p><b>ignored-sinks</b>: <br/> typeof: array <br/> Sinks in this list will not be shown as active sink by Waybar. Entries should be the sink's description field.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{desc}</b>: Pulseaudio port's description, for bluetooth it'll be the device name.</p>
<p><b>{volume}</b>: Volume in percentage.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p>
<p><b>{format_source}</b>: Source format, <b>format-source</b>, <b>format-source-muted</b>.</p> <h2>ICONS:</h2>
<p>The following strings for <b>format-icons</b> are supported.</p>

<dl> 
<dt>•</dt> 
<dd>the device name</dd>
</dl>
<p>If they are found in the current PulseAudio port name, the corresponding icons will be selected.</p>

<ul> <li><b>default</b> (Shown, when no other port is found)</li> <li><b>headphone</b></li> <li><b>speaker</b></li> <li><b>hdmi</b></li> <li><b>headset</b></li> <li><b>hands-free</b></li> <li><b>portable</b></li> <li><b>car</b></li> <li><b>hifi</b></li> <li><b>phone</b></li>
</ul>
<p>Additionally, suffixing a device name or port with <b>-muted</b> will cause the icon to be selected when the corresponding audio device is muted. This applies to <b>default</b> as well.</p> <h2>EXAMPLES</h2> <pre>&quot;pulseaudio&quot;: {
	&quot;format&quot;: &quot;{volume}% {icon}&quot;,
	&quot;format-bluetooth&quot;: &quot;{volume}% {icon}&quot;,
	&quot;format-muted&quot;: &quot;&quot;,
	&quot;format-icons&quot;: {
		&quot;alsa_output.pci-0000_00_1f.3.analog-stereo&quot;: &quot;&quot;,
		&quot;alsa_output.pci-0000_00_1f.3.analog-stereo-muted&quot;: &quot;&quot;,
		&quot;headphone&quot;: &quot;&quot;,
		&quot;hands-free&quot;: &quot;&quot;,
		&quot;headset&quot;: &quot;&quot;,
		&quot;phone&quot;: &quot;&quot;,
		&quot;phone-muted&quot;: &quot;&quot;,
		&quot;portable&quot;: &quot;&quot;,
		&quot;car&quot;: &quot;&quot;,
		&quot;default&quot;: [&quot;&quot;, &quot;&quot;]
	},
	&quot;scroll-step&quot;: 1,
	&quot;on-click&quot;: &quot;pavucontrol&quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#pulseaudio</b></li> <li><b>#pulseaudio.bluetooth</b></li> <li><b>#pulseaudio.muted</b></li>
</ul>
