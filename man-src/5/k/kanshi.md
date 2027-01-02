---
title: "kanshi(5)"
name: "kanshi"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kanshi/"
description: "kanshi – configuration file"
---

<p>kanshi – configuration file</p> <h2>DESCRIPTION</h2>
<p>A kanshi configuration file is a list of profiles. Each profile has an optional name and contains profile directives delimited by brackets (<b>{</b> and <b>}</b>).</p>
<p>Example:</p>
 <pre>include /etc/kanshi/config.d/*
profile {
	output LVDS-1 disable
	output &quot;Some Company ASDF 4242&quot; {
		mode 1600x900
		position 0,0
	}
}
profile nomad {
	output LVDS-1 enable scale 2
}</pre> <h2>DIRECTIVES</h2>
<p><b>profile</b> [&lt;name&gt;] { &lt;profile directives...&gt; }</p>
<p>Defines a new profile using the specified bracket-delimited profile directives. A name can be specified but is optional.</p>
<p><b>output</b> &lt;criteria&gt; &lt;output-directive...&gt;</p>
<p>Defines defaults for output directives inside profile definitions.</p><p>These defaults only apply when the respective output is mentioned in a specific profile. For example, the following two profiles are equivalent:</p>
 <pre>output eDP-1 scale 2
profile manual {
	output eDP-1 scale 2
}
profile uses-defaults {
	output eDP-1
}</pre> <p>Output directives may be specified in a bracket-delimited block as well.</p> <p><b>include</b> &lt;path&gt;</p>
<p>Include as another file from <i>path</i>. Expands shell syntax (see <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3) for details).</p> <h2>PROFILE DIRECTIVES</h2>
<p>Profile directives are followed by space-separated arguments. Arguments can be quoted (with <b>&quot;</b>) if they contain spaces.</p>
<p><b>output</b> &lt;criteria&gt; &lt;output-directive...&gt;</p>
<p>An output directive adds an output to the profile.</p><p>The criteria can be one of:</p>

<ul> <li>An output name (e.g. &quot;DP-1&quot;). Note, output names may not be stable: they may change across reboots (depending on kernel driver probe order) or creation order (typically for USB-C docks).</li> <li>A space-separated string containing the output manufacturer, model and serial number (e.g. &quot;Foocorp ASDF 1234&quot;). A wildcard pattern can be used (e.g. &quot;Foocorp ASDF *&quot;), see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7). If one of these fields is missing, it needs to be populated with the string &quot;Unknown&quot; (e.g. &quot;Foocorp ASDF Unknown&quot;).</li> <li>An output alias (e.g. &quot;$work-desk3&quot;) defined by an output alias directive. Output aliases can only be used in profile scope.</li> <li>A wildcard &quot;*&quot;, to match any output. Wildcards can only be used in profile scope and will only match one output.</li>
</ul>
<p>Output directives may be specified in a bracket-delimited block as well.</p>
<p>On <b>sway</b>(1), output names and identifiers can be obtained via &quot;swaymsg -t get_outputs&quot;.</p> <p><b>...output</b> &lt;criteria&gt; &lt;output-directive...&gt;</p>
<p>Same as <i>output</i>, but adds any number of outputs to the profile. This is usually combined with a wildcard criteria.</p>
<p><b>exec</b> &lt;command&gt;</p>
<p>An exec directive executes a command when the profile was successfully applied. This can be used to update the compositor state to the profile when not done automatically.</p><p>Commands are executed asynchronously and their order may not be preserved. If you need to execute sequential commands, you should collect in one exec statement or in a separate script.</p>
<p>On <b>sway</b>(1) for example, <b>exec</b> can be used to move workspaces to the right output:</p>
 <pre>profile multihead {
	output eDP-1 enable
	output DP-1 enable transform 270
	exec swaymsg workspace 1, move workspace to eDP-1
}</pre> <p>Note that some extra care must be taken with outputs identified by an output description as the real name may change:</p>
 <pre>profile complex {
	output &quot;Some Other Company GTBZ 2525&quot; mode 1920x1200
	exec swaymsg workspace 1, move workspace to output '&quot;Some Other Company GTBZ 2525&quot;'
}</pre> <h2>OUTPUT DIRECTIVES</h2>
<p><b>enable</b>|<b>disable</b></p>
<p>Enables or disables the specified output.</p>
<p><b>mode</b> preferred</p>
<p>Configures the specified output to use its preferred mode.</p>
<p><b>mode</b> [--custom] &lt;width&gt;x&lt;height&gt;[@&lt;rate&gt;[Hz]]</p>
<p>Configures the specified output to use the specified mode. Modes are a combination of width and height (in pixels) and a refresh rate (in Hz) that your display can be configured to use.</p><p>Examples:</p>
 <pre>output HDMI-A-1 mode 1920x1080
output HDMI-A-1 mode 1920x1080@60Hz
output HDMI-A-1 mode --custom 1280x720@60Hz</pre> <p><b>position</b> &lt;x&gt;,&lt;y&gt;</p>
<p>Places the output at the specified position in the global coordinates space.</p><p>Example:</p>
 <pre>output HDMI-A-1 position 1600,0</pre> <p><b>scale</b> &lt;factor&gt;</p>
<p>Scales the output by the specified scale factor.</p>
<p><b>transform</b> &lt;transform&gt;</p>
<p>Sets the output transform. Can be one of &quot;90&quot;, &quot;180&quot;, &quot;270&quot; for a rotation; or &quot;flipped&quot;, &quot;flipped-90&quot;, &quot;flipped-180&quot;, &quot;flipped-270&quot; for a rotation and a flip; or &quot;normal&quot; for no transform.</p>
<p><b>adaptive_sync</b> on|off</p>
<p>Enables or disables adaptive synchronization (aka. Variable Refresh Rate).</p>
<p><b>alias</b> $&lt;name&gt;</p>
<p>Defines an alias for this output. Output aliases can only be defined in global scope.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about kanshi development, see &lt;https://gitlab.freedesktop.org/emersion/kanshi&gt;.</p> <h2>SEE ALSO</h2>
<p><b>kanshi</b>(1)</p>
