---
title: "waybar-battery(5)"
name: "waybar-battery"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-battery/"
description: "waybar – battery module"
---

<p>waybar – battery module</p> <h2>DESCRIPTION</h2>
<p>The <b>battery</b> module displays the current capacity and state (eg. charging) of your battery.</p> <h2>CONFIGURATION</h2>
<p><b>bat</b>: <br/> typeof: string <br/> The battery to monitor, as in /sys/class/power_supply/ instead of auto detect.</p>
<p><b>adapter</b>: <br/> typeof: string <br/> The adapter to monitor, as in /sys/class/power_supply/ instead of auto detect.</p>
<p><b>full-at</b>: <br/> typeof: integer <br/> Define the max percentage of the battery, for when you've set the battery to stop charging at a lower level to save it. For example, if you've set the battery to stop at 80% that will become the new 100%.</p>
<p><b>design-capacity</b>: <br/> typeof: bool <br/> default: false <br/> Option to use the battery design capacity instead of its current maximal capacity.</p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 60 <br/> The interval in which the information gets polled.</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of battery states which get activated on certain capacity levels. See <b>waybar-states(5)</b>.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {capacity}% <br/> The format, how information should be displayed.</p>
<p><b>format-time</b>: <br/> typeof: string <br/> default: {H} h {M} min <br/> The format, how the time should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array/object <br/> Based on the current capacity, the corresponding icon gets selected. <br/> The order is <b>low</b> to <b>high</b>. Or by the state if it is an object.</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>weighted-average</b>: <br/> typeof: bool <br/> default: true <br/> Option to combine multiple batteries with different capacities.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>bat-compatibility</b>: <br/> typeof: bool <br/> default: false <br/> Option to enable battery compatibility if not detected.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b>.</p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p>
<p><b>events</b>: <br/> typeof: object <br/> Specifies commands to be executed on specific battery states. See <b>EVENTS</b> section below.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{capacity}</b>: Capacity in percentage</p>
<p><b>{power}</b>: Power in watts</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p>
<p><b>{time}</b>: Estimate of time until full or empty. Note that this is based on the power draw at the last refresh time, not an average.</p>
<p><b>{cycles}</b>: Amount of charge cycles the highest-capacity battery has seen. <b>(Linux only)</b></p>
<p><b>{health}</b>: The percentage of the highest-capacity battery's original maximum charge it can still hold.</p> <h2>TIME FORMAT</h2>
<p>The <b>battery</b> module allows you to define how time should be formatted via <b>format-time</b>.</p>
<p>The three arguments are: <b>{H}</b>: Hours <b>{M}</b>: Minutes <b>{m}</b>: Zero-padded minutes</p> <h2>CUSTOM FORMATS</h2>
<p>The <b>battery</b> module allows one to define custom formats based on up to two factors. The best-fitting format will be selected.</p>
<p><b>format-&lt;state&gt;</b>: With <b>states</b>, a custom format can be set depending on the capacity of your battery.</p>
<p><b>format-&lt;status&gt;</b>: With the status, a custom format can be set depending on the status in /sys/class/power_supply/&lt;bat&gt;/status (in lowercase).</p>
<p><b>format-&lt;status&gt;-&lt;state&gt;</b>: You can also set a custom format depending on both values.</p> <h2>STATES</h2>
<ul> <li>Every entry (<b>state</b>) consists of a <b>&lt;name&gt;</b> (typeof: <b>string</b>) and a <b>&lt;value&gt;</b> (typeof: <b>integer</b>).</li> <li>The state can be addressed as a CSS class in the <b>style.css</b>. The name of the CSS class is the <b>&lt;name&gt;</b> of the state.	Each class gets activated when the current capacity is equal to or below the configured <b>&lt;value&gt;</b>.</li> <li>Also each state can have its own <b>format</b>. Those can be configured via <b>format-&lt;name&gt;</b>. Or if you want to differentiate a bit more even as <b>format-&lt;status&gt;-&lt;state&gt;</b>. For more information see <b>custom-formats</b>.</li>
</ul> <h2>EVENTS</h2>
<p>Every entry in the <b>events</b> object consists of a <b>&lt;event-name&gt;</b> (typeof: <b>string</b>) and a <b>&lt;command&gt;</b> (typeof: <b>string</b>). <br/> <b>&lt;event-name&gt;</b> can be in one of the following formats:</p>

<ul> <li><b>on-&lt;status&gt;-&lt;state&gt;</b></li> <li><b>on-&lt;status&gt;-&lt;capacity&gt;</b></li>
</ul>
<p>Where:</p>

<ul> <li><b>&lt;status&gt;</b> is either <b>charging</b> or <b>discharging</b>,</li> <li><b>&lt;state&gt;</b> is the name of one of the states specified in the <b>states</b> object,</li> <li><b>&lt;capacity&gt;</b> is a battery level value (between <b>0-100</b>).</li>
</ul> <h2>EXAMPLES</h2> <pre>&quot;battery&quot;: {
	&quot;bat&quot;: &quot;BAT2&quot;,
	&quot;interval&quot;: 60,
	&quot;states&quot;: {
		&quot;warning&quot;: 30,
		&quot;critical&quot;: 15
	},
	&quot;events&quot;: {
		&quot;on-discharging-warning&quot;: &quot;notify-send -u normal 'Low Battery'&quot;,
		&quot;on-discharging-critical&quot;: &quot;notify-send -u critical 'Very Low Battery'&quot;,
		&quot;on-charging-100&quot;: &quot;notify-send -u normal 'Battery Full!'&quot;
	},
	&quot;format&quot;: &quot;{capacity}% {icon}&quot;,
	&quot;format-icons&quot;: [&quot;&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;],
	&quot;max-length&quot;: 25
}</pre> <h2>STYLE</h2>
<ul> <li><b>#battery</b></li> <li><b>#battery.&lt;status&gt;</b></li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>&lt;status&gt;</b> is the value of /sys/class/power_supply/&lt;bat&gt;/status in lowercase.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>#battery.&lt;state&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;state&gt;</b> can be defined in the <b>config</b>. For more information see <b>states</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>#battery.&lt;status&gt;.&lt;state&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Combination of both <b>&lt;status&gt;</b> and <b>&lt;state&gt;</b>.</dd>
</dl> <p>The following classes are applied to the entire Waybar rather than just the battery widget:</p>

<dl> 
<dt>•</dt> 
<dd><b>window#waybar.battery-&lt;state&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;state&gt;</b> can be defined in the <b>config</b>, as previously mentioned.</dd>
</dl>
