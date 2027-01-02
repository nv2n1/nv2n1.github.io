---
title: "waybar-systemd-failed-units(5)"
name: "waybar-systemd-failed-units"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-systemd-failed-units/"
description: "waybar – systemd failed units monitor module"
---

<p>waybar – systemd failed units monitor module</p> <h2>DESCRIPTION</h2>
<p>The <b>systemd-failed-units</b> module displays the number of failed systemd units.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>systemd-failed-units</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: <b>{nr_failed} failed</b> <br/> The format, how information should be displayed. This format is used when other formats aren't specified.</p>
<p><b>format-ok</b>: <br/> typeof: string <br/> This format is used when there is no failing units.</p>
<p><b>user</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to count user systemd units.</p>
<p><b>system</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to count systemwide (PID=1) systemd units.</p>
<p><b>hide-on-ok</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to hide this module when there is no failing units.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{nr_failed_system}</b>: Number of failed units from systemwide (PID=1) systemd.</p>
<p><b>{nr_failed_user}</b>: Number of failed units from user systemd.</p>
<p><b>{nr_failed}</b>: Number of total failed units.</p>
<p><b>{systemd_state}:</b> State of the systemd system session</p>
<p><b>{user_state}:</b> State of the systemd user session</p>
<p><b>{overall_state}:</b> Overall state of the systemd and user session. (&quot;Ok&quot; or &quot;Degraded&quot;)</p> <h2>EXAMPLES</h2> <pre>&quot;systemd-failed-units&quot;: {
	&quot;hide-on-ok&quot;: false,
	&quot;format&quot;: &quot;✗ {nr_failed}&quot;,
	&quot;format-ok&quot;: &quot;✓&quot;,
	&quot;system&quot;: true,
	&quot;user&quot;: false,
}</pre> <h2>STYLE</h2>
<ul> <li><b>#systemd-failed-units</b></li> <li><b>#systemd-failed-units.ok</b></li> <li><b>#systemd-failed-units.degraded</b></li>
</ul>
