---
title: "waybar-states(5)"
name: "waybar-states"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-states/"
description: "waybar – states property"
---

<p>waybar – states property</p> <h2>OVERVIEW</h2>
<p>Some modules support 'states' which allows percentage values to be used as styling triggers to apply a class when the value matches the declared state value.</p> <h2>STATES</h2>
<p>Every entry (<b>state</b>) consists of a <b>&lt;name&gt;</b> (typeof: <b>string</b>) and a <b>&lt;value&gt;</b> (typeof: <b>integer</b>).</p>

<dl> 
<dt>•</dt> 
<dd>The state can be addressed as a CSS class in the <b>style.css</b>. The name of the CSS class is the <b>&lt;name&gt;</b> of the state. Each class gets activated when the current value is equal to or less than the configured <b>&lt;value&gt;</b> for the <b>battery</b> module, or equal to or greater than the configured <b>&lt;value&gt;</b> for all other modules.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Also, each state can have its own <b>format</b>. Those can be configured via <b>format-&lt;name&gt;</b>, or if you want to differentiate a bit more, as <b>format-&lt;status&gt;-&lt;state&gt;</b>.</dd>
</dl> <h2>EXAMPLE</h2> <pre>&quot;battery&quot;: {
	&quot;bat&quot;: &quot;BAT2&quot;,
	&quot;interval&quot;: 60,
	&quot;states&quot;: {
		&quot;warning&quot;: 30,
		&quot;critical&quot;: 15
	},
	&quot;format&quot;: &quot;{capacity}% {icon}&quot;,
	&quot;format-icons&quot;: [&quot;&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;],
	&quot;max-length&quot;: 25
}</pre> <h2>STYLING STATES</h2>
<dl> 
<dt>•</dt> 
<dd><b>#battery.&lt;state&gt;</b> - <b>&lt;state&gt;</b> can be defined in the <b>config</b>.</dd>
</dl> <h2>EXAMPLE:</h2>
<ul> <li><b>#battery.warning: { background: orange; }</b></li> <li><b>#battery.critical: { background: red; }</b></li>
</ul>
