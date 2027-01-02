---
title: "waybar-image(5)"
name: "waybar-image"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-image/"
description: "waybar – image module"
---

<p>waybar – image module</p> <h2>DESCRIPTION</h2>
<p>The <b>image</b> module displays an image from a path.</p> <h2>CONFIGURATION</h2>
<p><b>path</b>: <br/> typeof: string <br/> The path to the image.</p>
<p><b>exec</b>: <br/> typeof: string <br/> The path to the script, which should return image path file. <br/> It will only execute if the path is not set</p>
<p><b>size</b>: <br/> typeof: integer <br/> The width/height to render the image.</p>
<p><b>interval</b>: <br/> typeof: integer or float <br/> The interval (in seconds) to re-render the image. <br/> Minimum value is 0.001 (1ms). Values smaller than 1ms will be set to 1ms. <br/> This is useful if the contents of <b>path</b> changes. <br/> If no <b>interval</b> is defined, the image will only be rendered once.</p>
<p><b>signal</b>: <br/> typeof: integer <br/> The signal number used to update the module. <br/> This can be used instead of <b>interval</b> if the file changes irregularly. <br/> The number is valid between 1 and N, where <b>SIGRTMIN+N</b> = <b>SIGRTMAX</b>.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to enable tooltip on hover.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>SCRIPT OUTPUT</h2>
<p>Similar to the <b>custom</b> module, output values of the script are <b>newline</b> separated. The following is the output format:</p>
 <pre>$path\n$tooltip</pre> <h2>EXAMPLES</h2> <pre>&quot;image#album-art&quot;: {
	&quot;path&quot;: &quot;/tmp/mpd_art&quot;,
	&quot;size&quot;: 32,
	&quot;interval&quot;: 5,
	&quot;on-click&quot;: &quot;mpc toggle&quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#image</b></li> <li><b>#image.empty</b></li>
</ul>
