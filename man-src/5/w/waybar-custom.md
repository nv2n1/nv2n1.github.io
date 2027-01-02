---
title: "waybar-custom(5)"
name: "waybar-custom"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-custom/"
description: "waybar – custom module"
---

<p>waybar – custom module</p> <h2>DESCRIPTION</h2>
<p>The <b>custom</b> module displays either the output of a script or static text. To display static text, specify only the <b>format</b> field.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>custom/&lt;name&gt;</b></p>
<p><b>exec</b>: <br/> typeof: string <br/> The path to the script, which should be executed.</p>
<p><b>exec-if</b>: <br/> typeof: string <br/> The path to a script, which determines if the script in <b>exec</b> should be executed. <br/> <b>exec</b> will be executed if the exit code of <b>exec-if</b> equals 0.</p>
<p><b>hide-empty-text</b>: <br/> typeof: bool <br/> Disables the module when output is empty, but format might contain additional static content.</p>
<p><b>exec-on-event</b>: <br/> typeof: bool <br/> default: true <br/> If an event command is set (e.g. <b>on-click</b> or <b>on-scroll-up</b>) then re-execute the script after executing the event command.</p>
<p><b>return-type</b>: <br/> typeof: string <br/> See <b>return-type</b></p>
<p><b>interval</b>: <br/> typeof: integer or float <br/> The interval (in seconds) in which the information gets polled. <br/> Minimum value is 0.001 (1ms). Values smaller than 1ms will be set to 1ms. <br/> Use <b>once</b> if you want to execute the module only on startup. <br/> You can update it manually with a signal. If no <b>interval</b> or <b>signal</b> is defined, it is assumed that the out script loops itself. <br/> If a <b>signal</b> is defined then the script will run once on startup and will only update with a signal.</p>
<p><b>restart-interval</b>: <br/> typeof: integer or float <br/> The restart interval (in seconds). <br/> Minimum value is 0.001 (1ms). Values smaller than 1ms will be set to 1ms. <br/> Can't be used with the <b>interval</b> option, so only with continuous scripts. <br/> Once the script exits, it'll be re-executed after the <b>restart-interval</b>.</p>
<p><b>signal</b>: <br/> typeof: integer <br/> The signal number used to update the module. <br/> The number is valid between 1 and N, where <b>SIGRTMIN+N</b> = <b>SIGRTMAX</b>. <br/> If no interval is defined then a signal will be the only way to update the module.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {text} <br/> The format, how information should be displayed. On {text} data gets inserted.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the set percentage, the corresponding icon gets selected. The order is <b>low</b> to <b>high</b>.</p>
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
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> The tooltip format. If specified, overrides any tooltip output from the script in <b>exec</b>. <br/> Uses the same format replacements as <b>format</b>.</p>
<p><b>escape</b>: <br/> typeof: bool <br/> default: false <br/> Option to enable escaping of script output.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>RETURN-TYPE</h2>
<p>When <b>return-type</b> is set to <b>json</b>, Waybar expects the <b>exec</b>-script to output its data in JSON format. This should look like this:</p>
 <pre>{&quot;text&quot;: &quot;$text&quot;, &quot;tooltip&quot;: &quot;$tooltip&quot;, &quot;class&quot;: &quot;$class&quot;, &quot;percentage&quot;: $percentage }</pre> <p>The <b>class</b> parameter also accepts an array of strings.</p>
<p>If nothing or an invalid option is specified, Waybar expects i3blocks style output. Values are <b>newline</b> separated. This should look like this:</p>
 <pre>$text\n$tooltip\n$class*</pre> <p><b>class</b> is a CSS class, to apply different styles in <b>style.css</b></p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{text}</b>: Output of the script.</p>
<p><b>{percentage}</b> Percentage which can be set via a json return type.</p>
<p><b>{icon}</b>: An icon from 'format-icons' according to percentage.</p> <h2>EXAMPLES</h2> <h3>Spotify:</h3> <pre>&quot;custom/spotify&quot;: {
	&quot;format&quot;: &quot; {text}&quot;,
	&quot;max-length&quot;: 40,
	&quot;interval&quot;: 30, // Remove this if your script is endless and write in loop
	&quot;exec&quot;: &quot;$HOME/.config/waybar/mediaplayer.sh 2&gt; /dev/null&quot;, // Script in resources folder
	&quot;exec-if&quot;: &quot;pgrep spotify&quot;,
	&quot;return-type&quot;: &quot;json&quot;
}</pre> <h3>mpd:</h3> <pre>&quot;custom/mpd&quot;: {
	&quot;format&quot;: &quot;♪ {text}&quot;,
	//&quot;max-length&quot;: 15,
	&quot;interval&quot;: 10,
	&quot;exec&quot;: &quot;mpc current&quot;,
	&quot;exec-if&quot;: &quot;pgrep mpd&quot;,
	&quot;on-click&quot;: &quot;mpc toggle&quot;,
	&quot;on-click-right&quot;: &quot;sonata&quot;
}</pre> <h3>cmus:</h3> <pre>&quot;custom/cmus&quot;: {
	&quot;format&quot;: &quot;♪ {text}&quot;,
	//&quot;max-length&quot;: 15,
	&quot;interval&quot;: 10,
	&quot;exec&quot;: &quot;cmus-remote -C &quot;format_print '%a - %t'&quot;&quot;, // artist - title
	&quot;exec-if&quot;: &quot;pgrep cmus&quot;,
	&quot;on-click&quot;: &quot;cmus-remote -u&quot;,                        //toggle pause
	&quot;escape&quot;: true                                       //handle markup entities
}</pre> <h3>Pacman</h3> <pre>&quot;custom/pacman&quot;: {
	&quot;format&quot;: &quot;{text}  &quot;,
	&quot;interval&quot;: &quot;once&quot;,
	&quot;exec&quot;: &quot;pacman_packages&quot;,
	&quot;on-click&quot;: &quot;update-system&quot;,
	&quot;signal&quot;: 8
}</pre> <h3>Alternate Pacman</h3> <pre>&quot;custom/pacman&quot;: {
	&quot;format&quot;: &quot;{text}  &quot;,
	&quot;exec&quot;: &quot;checkupdates | wc -l&quot;,       // # of updates
	&quot;exec-if&quot;: &quot;exit 0&quot;,                  // always run; consider advanced run conditions
	&quot;on-click&quot;: &quot;termite -e 'sudo pacman -Syu'; pkill -SIGRTMIN+8 waybar&quot;, // update system
	&quot;signal&quot;: 8
}</pre> <p>Under the premise that interval is not defined, you can use the signal and update the number of available packages with <b>pkill -RTMIN+8 waybar</b>.</p> <h2>STYLE</h2>
<ul> <li><b>#custom-&lt;name&gt;</b></li> <li><b>#custom-&lt;name&gt;.&lt;class&gt;</b></li> <li><b>&lt;class&gt;</b> can be set by the script. For more information see <b>return-type</b></li>
</ul>
