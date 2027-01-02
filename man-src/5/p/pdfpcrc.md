---
title: "pdfpcrc(5)"
name: "pdfpcrc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pdfpcrc/"
description: "pdfpcrc – pdfpc configuration file"
---

<p>pdfpcrc – pdfpc configuration file</p>
 <h2>DESCRIPTION</h2>
<p><b>pdfpc</b>(1) first reads its system-wide configuration file, followed by the user-specific one if it exists.</p>
 <h3>Keybindings</h3>
<p>The following commands are accepted:</p>
<dl> 
<dt><b>bind &lt;key&gt; &lt;action&gt; [&lt;arg&gt;]</b></dt> 
<dd>Bind a key to an action, passing a specified argument for actions that require one</dd> 
<dt><b>unbind &lt;key&gt;</b></dt> 
<dd>Unbind the given key</dd> 
<dt><b>unbind_all</b></dt> 
<dd>Clear all the key bindings</dd> 
<dt><b>mouse &lt;button&gt; &lt;action&gt;</b></dt> 
<dd>Bind a mouse button to an action</dd> 
<dt><b>unmouse &lt;button&gt;</b></dt> 
<dd>Unbind a mouse button</dd> 
<dt><b>unmouse_all</b></dt> 
<dd>Clear all the mouse bindings  </dd>
</dl>
<p>Key names can be obtained with the help of the <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1) utility. Note that names are case sensitive. Key combinations with modifiers can be specified in the form &lt;mod&gt;+&lt;key&gt;, where &lt;mod&gt; is one of S (for shift), C (for control) and A/M (for Alt/Meta).</p>

<p>A shorthand for specifying key combinations constituting shift and an alphabetic character is to simply give the uppercase version of the alphabetic character. For example, S+r and R are equivalent.</p>

<p>A list of all possible actions can be obtained via the <b>-L</b> command line option of <b>pdfpc</b>(1). Use the <b>-B</b> command line option to list the action bindings defined.</p>
 <h3>Options</h3>
<p>Some permanent changes can be configured via the config file. The syntax is:</p>
<dl> 
<dt><b>option &lt;option_name&gt; &lt;option_value&gt;</b></dt> 

</dl>
<p>The following option_name's are recognized:</p>

<dl> 
<dt><b>black-on-end</b></dt> 
<dd>Add an additional black slide at the end of the presentation (bool, Default is false).</dd> 
<dt><b>cache-clean-period</b></dt> 
<dd>Period (in units of s) to check for expired cached content (int, Default is 60).</dd> 
<dt><b>cache-expiration</b></dt> 
<dd>Time (in units of s) to keep (pre)rendered slides in the cache (int, Default is 600). Set to a negative value to keep cached slides permanently.</dd> 
<dt><b>cache-max-rtime</b></dt> 
<dd>Maximal time (in units of ms) it takes to render a slide for its cache to be protected from expiration (int, Default is 1000).</dd> 
<dt><b>cache-min-rtime</b></dt> 
<dd>Minimal time (in units of ms) it takes to render a slide for it to be cached (int, Default is 10).</dd> 
<dt><b>cache-max-usize</b></dt> 
<dd>Maximal size (in units of kB) of a slide image to store it uncompressed in the cache (int, Default is 256).</dd> 
<dt><b>current-height</b></dt> 
<dd>Percentage of the height of the &quot;main&quot; presenter area to be used for the current slide (int, Default is 80).</dd> 
<dt><b>current-size</b></dt> 
<dd>Percentage of the width of the presenter screen to be used for the current slide (int, Default is 60).</dd> 
<dt><b>cursor-timeout</b></dt> 
<dd>Mouse inactivity timeout (in units of s) after which the cursor gets hidden (int, Default is 2).</dd> 
<dt><b>disable-input-autodetection</b></dt> 
<dd>Do not automatically detect type (pen or eraser) of tablet input devices (bool, Default is false).</dd> 
<dt><b>disable-input-pressure</b></dt> 
<dd>Ignore pressure sensitivity of tablet input devices (pen or eraser) even when it is supported by the hardware (bool, Default is false).</dd> 
<dt><b>disable-scrolling</b></dt> 
<dd>Disable scrolling events on the presenter window (bool, Default is false).</dd> 
<dt><b>disable-tooltips</b></dt> 
<dd>Disable tooltips for the toolbox (bool, Default is false).</dd> 
<dt><b>enable-auto-srt-load</b></dt> 
<dd>Try loading video subtitle files automatically. For each video media, pdfpc will append &quot;.srt&quot; to the media URI and attempt to load a subtitle file (in the SRT format) from that location (bool, Default is false).</dd> 
<dt><b>final-slide</b></dt> 
<dd>Show the final slide of an overlay group instead of the next slide. If the user reaches the last slide of the overlay group the next slide will be shown again.</dd> 
<dt><b>move-on-mapped</b></dt> 
<dd>Dual-monitor full-screen window placement is a tricky business. Some window managers (e.g., FVWM) ignore the placement if made before the window is shown. This option enables a workaround (bool, Default is false).</dd> 
<dt><b>next-height</b></dt> 
<dd>Percentage of the height of the &quot;main&quot; presenter area to be used for the next slide (int, Default is 70).</dd> 
<dt><b>next-slide-first-overlay</b></dt> 
<dd>If the next slide is an overlay group, show the first slide of that group in the next slide view instead of the last slide of that group (bool, Default is false).</dd> 
<dt><b>overview-min-size</b></dt> 
<dd>Minimum width for the overview miniatures, in pixels (int, Default is 150).</dd> 
<dt><b>pointer-color</b></dt> 
<dd>Set the pointer color. Can be a literal color name or a #rrggbb representation (default is red).</dd> 
<dt><b>pointer-opacity</b></dt> 
<dd>Set the pointer opacity in percent (int, default is 50).</dd> 
<dt><b>pointer-size</b></dt> 
<dd>Set the initial pointer size, in pixels (int, default is 10).</dd> 
<dt><b>prerender-delay</b></dt> 
<dd>Delay (in seconds) to launch the pre-rendering process after a slide change (int, default is 4).</dd> 
<dt><b>prerender-slides</b></dt> 
<dd>Number of slides ahead of the current one to pre-render (int, default is 2). Set to 0 to disable the pre-rendering; set to a negative number to pre-render all at once.</dd> 
<dt><b>presentation-interactive</b></dt> 
<dd>Let the presentation window react to user actions, similar to the presenter (bool, default is false). Note that if the presentation window is the only pdfpc GUI (i.e., if run with <b>-sS</b>), it will be interactive irrespective of this flag.</dd> 
<dt><b>presentation-screen</b></dt> 
<dd>Screen to be used for the presentation (output name, see e.g. &quot;xrandr --listmonitors&quot;).</dd> 
<dt><b>presenter-screen</b></dt> 
<dd>Screen to be used for the presenter (output name).</dd> 
<dt><b>rest-https</b></dt> 
<dd>Run the REST server in the TLS mode (bool, Default is false).</dd> 
<dt><b>rest-port</b></dt> 
<dd>Port of the REST server (int, Default is 8088).</dd> 
<dt><b>rest-passwd</b></dt> 
<dd>Password to authenticate against the REST server (string, if not set, a randomly generated one is used).</dd> 
<dt><b>rest-static-root</b></dt> 
<dd>Root path to serve static HTML content. If begins with &quot;/&quot;, it is interpreted as the absolute path; otherwise, relative to /usr/share/pdfpc (string, Default is &quot;www&quot;).</dd> 
<dt><b>spotlight-opacity</b></dt> 
<dd>Set opacity of the area outside of the spotlight, in percent (int, default is 50).</dd> 
<dt><b>spotlight-size</b></dt> 
<dd>Set the initial spotlight size, in pixels (int, default is 100).</dd> 
<dt><b>status-height</b></dt> 
<dd>Percentage of the height of the presenter screen left for the status area (timer, progress, icons), leaving (100 - status_height)% for the &quot;main&quot; area (int, Default is 10).</dd> 
<dt><b>switch-screens</b></dt> 
<dd>Switch the presentation and the presenter screen (bool, Default is false).</dd> 
<dt><b>time-of-day</b></dt> 
<dd>Display the current time instead of the timer</dd> 
<dt><b>timer-pace-color</b></dt> 
<dd>Enable color hints of the timer, continuously indicating whether the presentation is progressing according to the expected pace (bool, Default is true). See the timer operation description in <b><b>pdfpc</b>(1).</b></dd> 
<dt><b>toolbox</b></dt> 
<dd>Show the toolbox on startup (bool, Default is false).</dd> 
<dt><b>toolbox-direction</b></dt> 
<dd>Set the toolbox direction. LtoR, RtoL, TtoB, or BtoT for the left-to-right, right-to-left, top-to-bottom, or botton-to-top, respectively (Default is LtoR).</dd> 
<dt><b>toolbox-minimized</b></dt> 
<dd>Set the initial toolbox state minimized (bool, Default is false).</dd> 
<dt><b>transition-fps</b></dt> 
<dd>Frames-per-second for slide transitions (int, Default is 25). Set to 0 to disable all transitions.</dd> 
<dt><b>windowed-mode</b></dt> 
<dd>Set the initial windowed mode: none, presenter, presentation, or both (Default is presenter).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To change the drawing pen color using the numerical pad keys:</p>

<p>bind S+KP_1 setPenColor red
<br/>
bind S+KP_2 setPenColor green
<br/>
bind S+KP_3 setPenColor blue</p>

<p>To always activate the black-on-end option, one could add the following to the config file</p>

<p>option black-on-end true</p>
 <h2>FILES</h2>
<p><b>/etc/pdfpcrc</b></p>
<p>System-wide configuration file</p>
<p><b>$XDG_CONFIG_HOME/pdfpc/pdfpcrc</b></p>
<p>User configuration file (if $XDG_CONFIG_HOME is not set, $HOME/.config will be used).</p>
 <h2>SEE ALSO</h2>
<p><b>pdfpc</b>(1)</p>
