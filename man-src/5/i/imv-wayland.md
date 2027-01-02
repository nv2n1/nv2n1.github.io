---
title: "imv-wayland(5)"
name: "imv-wayland"
section: "5"
letter: "i"
url: "/docs/linux/man/5-imv-wayland/"
description: "imv – imv configuration file"
---

<p>imv – imv configuration file</p> <h2>DESCRIPTION</h2>
<p>imv can be customised with this configuration file, changing its default behaviour, key bindings, and appearance.</p>
<p>The imv configuration file is an ini-style file, with multiple <i>key = value</i> settings, separated into several '[section]'s.</p> <h2>OPTIONS</h2>
<p>The <b>[options]</b> section accepts the following settings:</p>
<p><b>background</b> = &lt;hex-code|<i>checks</i>&gt;</p>
<p>Set the background in imv. Can either be a 6-digit hexadecimal colour code, or <i>checks</i> for a chequered background. Defaults to <i>000000</i></p>
<p><b>fullscreen</b> = &lt;true|false&gt;</p>
<p>Start imv fullscreen. Defaults to <i>false</i>.</p>
<p><b>width</b> = &lt;width&gt;</p>
<p>Initial width of the imv window. Defaults to 1280.</p>
<p><b>height</b> = &lt;height&gt;</p>
<p>Initial height of the imv window. Defaults to 720.</p>
<p><b>initial_pan</b> = &lt;pan_factor_x&gt; &lt;pan_factor_y&gt;</p>
<p>Initial pan/focus position factor of the opened images. A value of 50 represents the middle point of the image (50%). Defaults to <i>50 50</i></p>
<p><b>list_files_at_exit</b> = &lt;true|false&gt;</p>
<p>Print open files to stdout at exit, each on a separate line. Defaults to <i>false</i>.</p>
<p><b>loop_input</b> = &lt;true|false&gt;</p>
<p>Return to first image after viewing the last one. Defaults to <i>true</i>.</p>
<p><b>overlay</b> = &lt;true|false&gt;</p>
<p>Start with the overlay visible. Defaults to <i>false</i>.</p>
<p><b>overlay_font</b> = &lt;typeface:size&gt;</p>
<p>Use the specified font in the overlay. Defaults to <i>Monospace:24</i>.</p>
<p><b>overlay_text</b> = &lt;text&gt;</p>
<p>Use the given text as the overlay’s text. The provided text is shell expanded, so the output of commands can be used (for example, <i>$(ls)</i>). Environment variables can also be used, including the ones accessible to imv’s <i>exec</i> command.</p>
<p><b>overlay_text_color</b> = &lt;hex-code&gt;</p>
<p>Set the color for the text in the overlay. Is a 6-digit hexadecimal color code. Defaults to <i>ffffff</i>.</p>
<p><b>overlay_text_alpha</b> = &lt;hex-code&gt;</p>
<p>Set the alpha for the text in the overlay. Is a 2-digit hexadecimal color code. Defaults to <i>ff</i>.</p>
<p><b>overlay_background_color</b> = &lt;hex-code&gt;</p>
<p>Set the color for the background of the overlay. Is a 6-digit hexadecimal color code. Defaults to <i>000000</i>.</p>
<p><b>overlay_background_alpha</b> = &lt;hex-code&gt;</p>
<p>Set the alpha for the background of the overlay. Is a 2-digit hexadecimal color code. Defaults to <i>c3</i>.</p>
<p><b>overlay_position_bottom</b> = &lt;true|false&gt;</p>
<p>Display the overlay at the bottom of the imv window, instead of the top.</p>
<p><b>recursively</b> = &lt;true|false&gt;</p>
<p>Load input paths recursively. Defaults to <i>false</i>.</p>
<p><b>scaling_mode</b> = &lt;none|shrink|full|crop&gt;</p>
<p>Set scaling mode to use. <i>none</i> will show each image at its actual size. <i>shrink</i> will scale down the image to fit inside the window. <i>full</i> will both scale up and scale down the image to fit perfectly inside the window. <i>crop</i> will scale and crop the image to fill the window. Defaults to <i>full</i>.</p>
<p><b>slideshow_duration</b> = &lt;duration&gt;</p>
<p>Start imv in slideshow mode, and set the amount of time to show each image for in seconds. Defaults to <i>0</i>, i.e. no slideshow.</p>
<p><b>suppress_default_binds</b> = &lt;true|false&gt;</p>
<p>Disable imv’s built-in binds so they don’t conflict with custom ones. Defaults to <i>false</i>.</p>
<p><b>title_text</b> = &lt;text&gt;</p>
<p>Use the given text as the window’s title. The provided text is shell expanded, so the output of commands can be used: <i>$(ls)</i> as can environment variables, including the ones accessible to imv’s <i>exec</i> command.</p>
<p><b>upscaling_method</b> = &lt;linear|nearest_neighbour&gt;</p>
<p>Use the specified method to upscale images. Defaults to <i>linear</i>.</p> <h2>ALIASES</h2>
<p>The <b>[aliases]</b> section allows aliases to be added for imv’s build in commands. For example, <i>x = close</i> would add a <i>x</i> command that simply executes the <i>close</i> command. Any arguments provided to an alias are appended to the command configured by the alias.</p> <h2>BINDS</h2>
<p>The <b>[binds]</b> section allows custom key bindings to be added to imv.</p>
<p>Binds are in the format <i>key combination = command</i>. A key combination can consist of multiple keys in succession. Multiple commands for a single key combination can be defined by separating each command with a <i>;</i>. Single and double quotes are honoured, as is escaping with a backslash, to allow the proper quoting of shell commands.</p>
<p>Single keys such as <i>q</i> are just that: <i>q = quit</i> will bind the <i>q</i> key to the <i>quit</i> command.</p>
<p>Modifier keys can be specified by prefixing them: <i>Ctrl+q</i>, <i>Meta+f</i>, <i>Shift+G</i>. If multiple modifier keys are desired, they are specified in the order <i>Ctrl+Meta+Shift</i>. When a key’s name is more than a single character, or a modifier is used it must be wrapped in <i>&lt;</i> and <i>&gt;</i>, for example: <i>&lt;Ctrl+q&gt;</i>.</p>
<p>Multiple keys in succession can be specified by listing them in order: <i>gg = goto 1</i> will bind two presses of the <i>g</i> key to jump to the first image, and <i>&lt;Ctrl+a&gt;p = exec echo hi</i> will bind the key sequence of <i>Ctrl+a</i> followed by <i>p</i> to executing the shell command <i>echo hi</i>.</p>
<p>Many keys, such as <i>&lt;</i>, and <i>&gt;</i> have special names. On X11, these can be easily found with the <a href="/docs/linux/man/1-xev/">xev</a>(1) command. For example, <i>!</i> is called <i>exclam</i>, <i>&lt;</i> is called <i>less</i>, <i>&gt;</i> is called <i>greater</i>.</p>
<p>A complete list of keysyms can also be found on most systems with the <i>dumpkeys -l</i> command.</p>
<p><b>imv</b>(1)</p>
