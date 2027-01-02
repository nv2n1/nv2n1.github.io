---
title: "waybar-gps(5)"
name: "waybar-gps"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-gps/"
description: "waybar – gps module"
---

<p>waybar – gps module</p> <h2>DESCRIPTION</h2>
<p><b>gps</b> module for gpsd.</p> <h2>FILES</h2>
<p>$XDG_CONFIG_HOME/waybar/config <br/> Per user configuration file</p> <h2>ADDITIONAL FILES</h2>
<p>libgps lives in:</p>

<dl> 
<dt>1.</dt> 
<dd>/usr/lib/libgps.so or /usr/lib64/libgps.so</dd> 
<dt>2.</dt> 
<dd>/usr/lib/pkgconfig/libgps.pc or /usr/lib64/pkgconfig/libgps.pc</dd> 
<dt>3.</dt> 
<dd>/usr/include/gps</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>format</b>: <br/> typeof: string <br/> default: {glyph} <br/> The text format.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: Games running: {glyph} <br/> The text format of the tooltip.</p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 5 <br/> The interval in which the GPS information gets polled (e.g. current speed).</p>
<p>Significant updates (e.g. the current fix mode) are updated immediately.</p>
<p><b>hide-disconnected</b>: <br/> typeof: bool <br/> default: true <br/> Defines if the module should be hidden if there is no GPS receiver.</p>
<p><b>hide-no-fix</b>: <br/> typeof: bool <br/> default: false <br/> Defines if the module should be hidden if there is no GPS fix.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{mode}</b>: Fix mode</p>
<p><b>{status}</b>: Technology used for GPS fix. Not all GPS receivers report this.</p>
<p><b>{latitude}</b>: Latitude, decimal degrees. Can be NaN.</p>
<p><b>{latitude_error}</b>: Latitude uncertainty, meters. Can be NaN.</p>
<p><b>{longitude}</b>: Longitude, decimal degrees. Can be NaN.</p>
<p><b>{longitude_error}</b>: Longitude uncertainty, meters. Can be NaN.</p>
<p><b>{altitude_hae}</b>: Altitude, height above ellipsoid, meters. Can be NaN.</p>
<p><b>{altitude_msl}</b>: Longitude, MSL, meters. Can be NaN.</p>
<p><b>{altitude_error}</b>: Altitude uncertainty, meters. Can be NaN.</p>
<p><b>{speed}</b>: Speed over ground, meters/sec. Can be NaN.</p>
<p><b>{speed_error}</b>: Speed uncertainty, meters/sec. Can be NaN.</p>
<p><b>{climb}</b>: Vertical speed, meters/sec. Can be NaN.</p>
<p><b>{climb_error}</b>: Vertical speed uncertainty, meters/sec. Can be NaN.</p>
<p><b>{satellites_visible}</b>: Number of satellites visible from the GPS receiver.</p>
<p><b>{satellites_used}</b>: Number of satellites used for the GPS fix.</p> <h2>EXAMPLES</h2> <pre>&quot;gps&quot;: {
	&quot;format&quot;: &quot;{mode}&quot;,
	&quot;format-disabled&quot;: &quot;&quot;, // an empty format will hide the module
	&quot;format-no-fix&quot;: &quot;No fix&quot;,
	&quot;format-fix-3d&quot;: &quot;{status}&quot;,
	&quot;tooltip-format&quot;: &quot;{mode}&quot;,
	&quot;tooltip-format-no-fix&quot;: &quot;{satellites_visible} satellites visible&quot;,
	&quot;tooltip-format-fix-2d&quot;: &quot;{satellites_used}/{satellites_visible} satellites used&quot;,
	&quot;tooltip-format-fix-3d&quot;: &quot;Altitude: {altitude_hae}m&quot;,
	&quot;hide-disconnected&quot;: false
}</pre> <h2>STYLE</h2>
<ul> <li><b>#gps</b></li> <li><b>#gps.disabled</b> Applied when GPS is disabled.</li> <li><b>#gps.fix-none</b> Applied when GPS is present, but there is no fix.</li> <li><b>#gps.fix-2d</b> Applied when there is a 2D fix.</li> <li><b>#gps.fix-3d</b> Applied when there is a 3D fix.</li>
</ul>
