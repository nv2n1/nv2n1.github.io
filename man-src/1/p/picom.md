---
title: "picom(1)"
name: "picom"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picom/"
description: "picom – a compositor for X11"
---

<p>picom – a compositor for X11</p> <h2>SYNOPSIS</h2>
<pre><code>picom [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>picom is a compositor based on Dana Jansens' version of xcompmgr (which itself was written by Keith Packard). It includes some improvements over the original xcompmgr, like window frame opacity and inactive window transparency.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Get the usage text embedded in program code, which may be more up-to-date than this man page.</p>
<p><b>-r</b>, <b>--shadow-radius</b>=<i>RADIUS</i></p>
<p>The blur radius for shadows, in pixels. (defaults to 12)</p>
<p><b>-o</b>, <b>--shadow-opacity</b>=<i>OPACITY</i></p>
<p>The opacity of shadows. (0.0 - 1.0, defaults to 0.75)</p>
<p><b>-l</b>, <b>--shadow-offset-x</b>=<i>OFFSET</i></p>
<p>The left offset for shadows, in pixels. (defaults to -15)</p>
<p><b>-t</b>, <b>--shadow-offset-y</b>=<i>OFFSET</i></p>
<p>The top offset for shadows, in pixels. (defaults to -15)</p>
<p><b>-I</b>, <b>--fade-in-step</b>=<i>OPACITY_STEP</i></p>
<p>Opacity change between steps while fading in. (0.01 - 1.0, defaults to 0.028)</p>
<p><b>-O</b>, <b>--fade-out-step</b>=<i>OPACITY_STEP</i></p>
<p>Opacity change between steps while fading out. (0.01 - 1.0, defaults to 0.03)</p>
<p><b>-D</b>, <b>--fade-delta</b>=<i>MILLISECONDS</i></p>
<p>The time between steps in fade step, in milliseconds. (&gt; 0, defaults to 10)</p>
<p><b>-c</b>, <b>--shadow</b></p>
<p>Enabled client-side shadows on windows. Note desktop windows (windows with <i>_NET_WM_WINDOW_TYPE_DESKTOP</i>) never get shadow, unless explicitly requested using the wintypes option.</p>
<p><b>-f</b>, <b>--fading</b></p>
<p>Fade windows in/out when opening/closing and when opacity changes, unless <b>--no-fading-openclose</b> is used.</p>
<p><b>-i</b>, <b>--inactive-opacity</b>=<i>OPACITY</i></p>
<p>Opacity of inactive windows. (0.1 - 1.0, defaults to 1.0). Using this option is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific opacity.</p>
<p><b>-e</b>, <b>--frame-opacity</b>=<i>OPACITY</i></p>
<p>Opacity of window titlebars and borders. (0.1 - 1.0, disabled by default)</p>
<p><b>-b</b>, <b>--daemon</b></p>
<p>Daemonize process. Fork to background after initialization. This option can only be set from the command line, setting this in the configuration file will have no effect.</p>
<p><b>--log-level</b></p>
<p>Set the log level. Possible values are &quot;TRACE&quot;, &quot;VERBOSE&quot;, &quot;DEBUG&quot;, &quot;INFO&quot;, &quot;WARN&quot;, &quot;ERROR&quot;, in increasing level of importance. Case doesn’t matter. If using the &quot;TRACE&quot; log level, it’s better to log into a file using <b>--log-file</b>, since it can generate a huge stream of logs.</p>
<p><b>--log-file</b></p>
<p>Set the log file. If <b>--log-file</b> is never specified, logs will be written to stderr. Otherwise, logs will to written to the given file, though some of the early logs might still be written to the stderr. When setting this option from the config file, it is recommended to use an absolute path.</p>
<p><b>--show-all-xerrors</b></p>
<p>Show all X errors (for debugging).</p>
<p><b>--config</b> <i>PATH</i></p>
<p>Look for configuration file at the path. See <b>CONFIGURATION FILES</b> section below for where picom looks for a configuration file by default. Use /dev/null to avoid loading configuration file.</p>
<p><b>--write-pid-path</b> <i>PATH</i></p>
<p>Write process ID to a file. It is recommended to use an absolute path.</p>
<p><b>--plugins</b> <i>PATH</i></p>
<p>Specify plugins to load. Plugins will first be searched in current working directory (unless specified in the config file, in which case this step is skipped), then in $XDG_CONFIG_HOME/picom/plugins, then in $XDG_CONFIG_DIRS/picom/plugins. If all of the above fail, the plugin name is passed directly to the dynamic loader. Can be specified multiple times to load more than one plugins.</p>
<p><b>--shadow-color</b> <i>STRING</i></p>
<p>Color of shadow, as a hex string (e.g. <i>#000000</i>)</p>
<p><b>--shadow-red</b> <i>VALUE</i></p>
<p>Red color value of shadow (0.0 - 1.0, defaults to 0).</p>
<p><b>--shadow-green</b> <i>VALUE</i></p>
<p>Green color value of shadow (0.0 - 1.0, defaults to 0).</p>
<p><b>--shadow-blue</b> <i>VALUE</i></p>
<p>Blue color value of shadow (0.0 - 1.0, defaults to 0).</p>
<p><b>--inactive-opacity-override</b></p>
<p>Let inactive opacity set by <b>-i</b> override the <i>_NET_WM_WINDOW_OPACITY</i> values of windows. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific opacity.</p>
<p><b>--active-opacity</b> <i>OPACITY</i></p>
<p>Default opacity for active windows. (0.0 - 1.0, defaults to 1.0). Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific opacity.</p>
<p><b>--inactive-dim</b> <i>VALUE</i></p>
<p>Dim inactive windows. (0.0 - 1.0, defaults to 0.0). Using this option is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific dim levels.</p>
<p><b>--corner-radius</b> <i>VALUE</i></p>
<p>Sets the radius of rounded window corners. When &gt; 0, the compositor will round the corners of windows. Does not interact well with <b>--transparent-clipping</b>. (defaults to 0).</p>
<p><b>--corner-radius-rules</b> <i>RADIUS</i>:<i>CONDITION</i></p>
<p>Specify a list of corner radius rules. Overrides the corner radii of matching windows. This option takes precedence over the <b>--rounded-corners-exclude</b> option, and also overrides the default exclusion of fullscreen windows. The condition has the same format as <b>--opacity-rule</b>. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific corner radius.</p>
<p><b>--rounded-corners-exclude</b> <i>CONDITION</i></p>
<p>Exclude conditions for rounded corners. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific corner radius.</p>
<p><b>--no-frame-pacing</b></p>
<p>Disable vsync-aware frame pacing. By default, the compositor tries to make sure it only renders once per vblank interval, and also the render happens as late as possible to minimize the latency from updates to the screen. However this can sometimes cause stuttering, or even lowered frame rate. This option can be used to disable frame pacing.</p>
<p><b>--mark-wmwin-focused</b></p>
<p>Try to detect WM windows (a non-override-redirect window with no child that has <i>WM_STATE</i>) and mark them as active. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific rules.</p>
<p><b>--mark-ovredir-focused</b></p>
<p>Mark override-redirect windows that doesn’t have a child window with <i>WM_STATE</i> focused. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific rules.</p>
<p><b>--no-fading-openclose</b></p>
<p>Do not fade on window open/close.</p>
<p><b>--no-fading-destroyed-argb</b></p>
<p>Do not fade destroyed ARGB windows with WM frame. Workaround of bugs in Openbox, Fluxbox, etc.</p>
<p><b>--shadow-ignore-shaped</b></p>
<p>Do not paint shadows on shaped windows. Note shaped windows here means windows setting its shape through X Shape extension. Those using ARGB background is beyond our control. Deprecated, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific shadow.</p>
<p><b>--detect-rounded-corners</b></p>
<p>Try to detect windows with rounded corners and don’t consider them shaped windows. The accuracy is not very high, unfortunately.</p>
<p><b>--detect-client-opacity</b></p>
<p>Detect <i>_NET_WM_WINDOW_OPACITY</i> on client windows, useful for window managers not passing <i>_NET_WM_WINDOW_OPACITY</i> of client windows to frame windows.</p>
<p><b>--vsync</b>, <b>--no-vsync</b></p>
<p>Enable/disable VSync.</p>
<p><b>--use-ewmh-active-win</b></p>
<p>Use EWMH <i>_NET_ACTIVE_WINDOW</i> to determine currently focused window, rather than listening to 'FocusIn'/'FocusOut' event. Might have more accuracy, provided that the WM supports it.</p>
<p><b>--unredir-if-possible</b></p>
<p>Unredirect all windows in some cases. Known to cause flickering when redirecting/unredirecting windows. Currently, unredirecting is triggered by following conditions:</p>
<p>•If the top level window is taking up the entire screen. In multi-monitor setup, this means ALL monitors.</p>

<p>•If there is no window.</p>

<p>•If a window is fullscreen according to its WM hints. (can be disabled with <b>--no-ewmh-fullscreen</b>).</p>

<p>•If a window requests to bypass the compositor (<i>_NET_WM_BYPASS_COMPOSITOR</i>). Windows are also unredirected unconditionally when monitors are powered off, regardless if <b>--unredir-if-possible</b> is set.</p> <p><b>--unredir-if-possible-delay</b> <i>MILLISECONDS</i></p>
<p>Delay before unredirecting the window, in milliseconds. Defaults to 0.</p>
<p><b>--unredir-if-possible-exclude</b> <i>CONDITION</i></p>
<p>Conditions of windows that shouldn’t be considered full-screen for unredirecting screen. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific unredirect.</p>
<p><b>--shadow-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should have no shadow. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific shadow.</p>
<p><b>--clip-shadow-above</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should have no shadow painted over, such as a dock window. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific shadow clipping.</p>
<p><b>--fade-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should not be faded. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific fading.</p>
<p><b>--focus-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should always be considered focused. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way for doing this.</p>
<p><b>--inactive-dim-fixed</b></p>
<p>Use fixed inactive dim value, instead of adjusting according to window opacity.</p>
<p><b>--detect-transient</b></p>
<p>Use <i>WM_TRANSIENT_FOR</i> to group windows, and consider windows in the same group focused at the same time.</p>
<p><b>--detect-client-leader</b></p>
<p>Use <i>WM_CLIENT_LEADER</i> to group windows, and consider windows in the same group focused at the same time. This usually means windows from the same application will be considered focused or unfocused at the same time. <i>WM_TRANSIENT_FOR</i> has higher priority if <b>--detect-transient</b> is enabled, too.</p>
<p><b>--blur-method</b>, <b>--blur-size</b>, <b>--blur-deviation</b>, <b>--blur-strength</b></p>
<p>Parameters for background blurring, see the <b>BLUR</b> section for more information.</p>
<p><b>--blur-background</b></p>
<p>Blur background of semi-transparent / ARGB windows. Bad in performance, with driver-dependent behavior. The name of the switch may change without prior notifications.</p>
<p><b>--blur-background-frame</b></p>
<p>Blur background of windows when the window frame is not opaque. Implies <b>--blur-background</b>. Bad in performance, with driver-dependent behavior. The name may change.</p>
<p><b>--blur-background-fixed</b></p>
<p>Use fixed blur strength for a window during fading. This only applies to the <b>--fading</b> option, and will be a no-op if animation scripts are used.</p>
<p><b>--blur-kern</b> <i>MATRIX</i></p>
<p>Specify the blur convolution kernel, with the following format:</p> <pre>WIDTH,HEIGHT,ELE1,ELE2,ELE3,ELE4,ELE5...</pre> <p>In other words, the matrix is formatted as a list of comma separated numbers. The first two numbers must be integers, which specify the width and height of the matrix. They must be odd numbers. Then, the following width * height - 1 numbers specifies the numbers in the matrix, row by row, excluding the center element.</p>
<p>The elements are finite floating point numbers. The decimal pointer has to be <i>.</i> (a period), scientific notation is not supported.</p>
<p>The element in the center will either be 1.0 or varying based on opacity, depending on whether you have <b>--blur-background-fixed</b>. Yet the automatic adjustment of blur factor may not work well with a custom blur kernel.</p>
<p>A 7x7 Gaussian blur kernel (sigma = 0.84089642) looks like:</p>
 <pre>--blur-kern '7,7,0.000003,0.000102,0.000849,0.001723,0.000849,0.000102,0.000003,0.000102,0.003494,0.029143,0.059106,0.029143,0.003494,0.000102,0.000849,0.029143,0.243117,0.493069,0.243117,0.029143,0.000849,0.001723,0.059106,0.493069,0.493069,0.059106,0.001723,0.000849,0.029143,0.243117,0.493069,0.243117,0.029143,0.000849,0.000102,0.003494,0.029143,0.059106,0.029143,0.003494,0.000102,0.000003,0.000102,0.000849,0.001723,0.000849,0.000102,0.000003'</pre> <p>May also be one of the predefined kernels: 3x3box (default), 5x5box, 7x7box, 3x3gaussian, 5x5gaussian, 7x7gaussian, 9x9gaussian, 11x11gaussian. All Gaussian kernels are generated with sigma = 0.84089642 . If you find yourself needing to generate custom blur kernels, you might want to try the new blur configuration (see the <b>BLUR</b> section).</p> <p><b>--blur-background-exclude</b> <i>CONDITION</i></p>
<p>Exclude conditions for background blur.</p>
<p><b>--invert-color-include</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should be painted with inverted color. Resource-hogging, and is not well tested. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to do this.</p>
<p><b>--opacity-rule</b> <i>OPACITY</i>:<i>CONDITION</i></p>
<p>Specify a list of opacity rules, in the format PERCENT:PATTERN, like 50:name *= &quot;Firefox&quot;. picom-trans is recommended over this. Note we don’t make any guarantee about possible conflicts with other programs that set <i>_NET_WM_WINDOW_OPACITY</i> on frame or client windows. Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific opacity.</p>
<p><b>--crop-shadow-to-monitor</b></p>
<p>Crop shadow of a window fully on a particular monitor to that monitor. This is currently implemented using the X RandR extension.</p>
<p><b>--backend</b> <i>BACKEND</i></p>
<p>Specify the backend to use: xrender or glx. xrender is the default one.</p>
<p>•xrender backend performs all rendering operations with X Render extension. It is what xcompmgr uses, and is generally a safe fallback when you encounter rendering artifacts or instability.</p>

<p>•glx (OpenGL) backend performs all rendering operations with OpenGL. It is more friendly to some VSync methods, and has significantly superior performance on color inversion (<b>--invert-color-include</b>) or blur (<b>--blur-background</b>). It requires proper OpenGL 3.3 support from your driver and hardware. You may wish to look at the GLX performance optimization options below. <b>--xrender-sync-fence</b> might be needed on some systems to avoid delay in changes of screen contents.</p> <p><b>--no-use-damage</b></p>
<p>Disable the use of damage information. This cause the whole screen to be redrawn every time, instead of the part of the screen has actually changed. Potentially degrades the performance, but might fix some artifacts.</p>
<p><b>--xrender-sync-fence</b></p>
<p>Use X Sync fence to sync clients' draw calls, to make sure all draw calls are finished before picom starts drawing. Needed on nvidia-drivers with GLX backend for some users.</p>
<p><b>--force-win-blend</b></p>
<p>Force all windows to be painted with blending. Useful if you have a window shader that could turn opaque pixels transparent.</p>
<p><b>--dbus</b></p>
<p>Enable remote control via D-Bus. See the <b>D-BUS API</b> section below for more details.</p>
<p><b>--benchmark</b> <i>CYCLES</i></p>
<p>Benchmark mode. Repeatedly paint until reaching the specified cycles.</p>
<p><b>--benchmark-wid</b> <i>WINDOW_ID</i></p>
<p>Specify window ID to repaint in benchmark mode. If omitted or is 0, the whole screen is repainted.</p>
<p><b>--no-ewmh-fullscreen</b></p>
<p>Do not use EWMH to detect fullscreen windows. Reverts to checking if a window is fullscreen based only on its size and coordinates.</p>
<p><b>--max-brightness</b></p>
<p>Dimming bright windows so their brightness doesn’t exceed this set value. Brightness of a window is estimated by averaging all pixels in the window, so this could comes with a performance hit. Setting this to 1.0 disables this behaviour. Requires <b>--use-damage</b> to be disabled. (default: 1.0)</p>
<p><b>--transparent-clipping</b></p>
<p>Make transparent windows clip other windows like non-transparent windows do, instead of blending on top of them.</p>
<p><b>--transparent-clipping-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should never have transparent clipping applied. Useful for screenshot tools, where you need to be able to see through transparent parts of the window.</p>
<p><b>--window-shader-fg</b> <i>SHADER</i></p>
<p>Specify GLSL fragment shader path for rendering window contents. Shader is searched first relative to the directory the configuration file is in, then in the usual places for a configuration file. See section <b>SHADER INTERFACE</b> below for more details on the interface.</p>
<p><b>--window-shader-fg-rule</b> <i>SHADER</i>:<i>CONDITION</i></p>
<p>Specify GLSL fragment shader path for rendering window contents using patterns. Similar to <b>--opacity-rule</b>, arguments should be in the format of <i>SHADER:CONDITION</i>, e.g. &quot;shader.frag:name = 'window'&quot;. Leading and trailing whitespaces in <i>SHADER</i> will be trimmed. If <i>SHADER</i> is &quot;default&quot;, then the default shader will be used for the matching windows. (This also unfortunately means you can’t use a shader file named &quot;default&quot;). Using this is discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific shaders.</p>
<p><b>--root-pixmap-shader</b> <i>SHADER</i></p>
<p>Specify GLSL fragment shader path for rendering the root pixmap. The root pixmap usually is your desktop wallpaper, though for some desktop environment this is not the case. Shader is searched first relative to the directory the configuration file is in, then in the usual places for a configuration file. See section <b>SHADER INTERFACE</b> below for more details on the interface.</p>
<p><b>--dithered-present</b></p>
<p>Use higher precision during rendering, and apply dither when presenting the rendered screen. Reduces banding artifacts, but might cause performance degradation. Only works with OpenGL.</p> <h2>WINDOW RULES</h2>
<p>Window rules allow you to set window-specific options which can be used to change appearance of windows based on certain conditions. Note there are other options that also cover some of the functionality of window rules, but window rules are more flexible and powerful. If you are creating a fresh configuration file, it is recommended to use window rules instead of the other options.</p>
<p>Following is a list of all the options that are superseded by window rules:</p>
<p><b>--shadow-ignore-shaped</b>, <b>-i</b>, <b>--inactive-opacity</b>=<i>OPACITY</i>, <b>--active-opacity</b> <i>OPACITY</i>, <b>--inactive-opacity-override</b>, <b>--inactive-dim</b> <i>VALUE</i>, <b>--mark-wmwin-focused</b>, <b>--mark-ovredir-focused</b>, <b>--invert-color-include</b> <i>CONDITION</i>, <b>--shadow-exclude</b> <i>CONDITION</i>, <b>--fade-exclude</b> <i>CONDITION</i>, <b>--focus-exclude</b> <i>CONDITION</i>, <b>--rounded-corners-exclude</b> <i>CONDITION</i>, <b>--blur-background-exclude</b> <i>CONDITION</i>, <b>--opacity-rule</b> <i>OPACITY</i>:<i>CONDITION</i>, <b>--corner-radius-rules</b> <i>RADIUS</i>:<i>CONDITION</i>, <b>--window-shader-fg-rule</b> <i>SHADER</i>:<i>CONDITION</i>, <b>--clip-shadow-above</b> <i>CONDITION</i>. As well as the <b>wintypes</b> configuration file option.</p>
<p>If window rules option is used, none of the above options will have any effect. And warning messages will be issued. When the window rules option is used, the compositor will also behave somewhat differently in certain cases. One such case is that fullscreen windows will no longer have their rounded corners disabled by default.</p>
<p>If you are currently using some of these options and want to switch to window rules, or if you want to keep the existing behavior, see the <b>Migrating old rules</b> section for how to convert them.</p> <h3>Syntax</h3>
<p>Window rules are only available in the configuration file. To set window rules, set the rules option in the configuration file to something like this:</p>
 <pre>rules = (
        { match = &quot;focused&quot;; opacity = 1; },
        { match = &quot;name = 'firefox'&quot;; shadow = true; },
        # ... and so on
)</pre> <p>rules = ( ... ) sets the option to a list, which can contain multiple sub-items. For rules, each sub-item must be a group (i.e. { key = value; ... }), representing a condition and a set of options to apply when the condition is met. These sub-items are matched in the order they appear in the configuration file, options are applied as the conditions are matched. If the same option is set multiple times, the last one will take effect.</p>
<p>Within each sub-item, these keys are available:</p> <p>match</p>
<p>The condition string to match windows with. See the <b>FORMAT OF CONDITIONS</b> section below for the syntax of condition strings. If not specified, the rule will always match.</p>
<p>shadow</p>
<p>Whether to draw shadow under the matching window.</p>
<p>full-shadow</p>
<p>Controls whether shadow is drawn under the parts of the window that you normally won’t be able to see. Useful when the window has parts of it transparent, and you want shadows in those areas.</p>
<p>shadow-color</p>
<p>Color of the shadow. Same syntax as <b>--shadow-color</b> <i>STRING</i>.</p>
<p>fade</p>
<p>Whether to fade the matching window in/out when opening/closing it. When animations are used, this will have no effect. This can only be used to disable fading animations enabled by option <b>-f</b>, <b>--fading</b>.</p>
<p>opacity</p>
<p>Opacity of the matching window. (0.0 - 1.0). If not explicitly set by a rule, the opacity value from the window properties (e.g. _NET_WM_WINDOW_OPACITY) will be used.</p>
<p>blur-opacity</p>
<p>Opacity of the background blur. (0.0 - 1.0). If not explicitly set by a rule, this will be 1.0. Ignored by blur-background is not enabled.</p>
<p>dim</p>
<p>Dim level of the matching window. Larger value means more dimming. (0.0 - 1.0)</p>
<p>corner-radius</p>
<p>Corner radius of the matching window in number of pixels. 0 means no corner rounding.</p>
<p>blur-background</p>
<p>Whether the background of the matching window should be blurred.</p>
<p>invert-color</p>
<p>Whether to invert the color of the matching window.</p>
<p>clip-shadow-above</p>
<p>Whether to prevent the matching window from being painted over by shadows.</p>
<p>unredir</p>
<p>Whether the matching window should cause the compositor to unredirect the screen, and whether it should trigger the screen to be redirected again if it is currently unredirected. This could be a boolean value, if <i>true</i>, the screen will be unredirected if the matching window meets certain conditions; if <i>false</i>, it will never cause the screen to be unredirected. If the screen is currently unredirected, and there is no other window that will trigger unredirection, both of these choices will cause the screen to be redirected again. To control that behavior as well, you can set unredir to either <i>preferred</i>, such windows will not cause the screen to be redirected in this situation, and will behave like true otherwise; or <i>passive</i>, which not only won’t cause redirection in this case, but also won’t actively cause the screen to be unredirected. The last possible value for this option is <i>forced</i>, any of the windows having their unredir set to forced will cause the screen to be unredirected unconditionally. The value of the <i>_NET_WM_BYPASS_COMPOSITOR</i> property on the window will be considered iff unredir is not explicitly set by any rule.</p>
<p>transparent-clipping</p>
<p>Whether to make the matching window clip other windows like opaque windows do, instead of blending on top of them. When applied to transparent windows, this means nothing will be painted under the transparent parts of the window, essentially cuts a hole in the screen.</p>
<p>shader</p>
<p>GLSL fragment shader specification for rendering window contents. See section <b>SHADER INTERFACE</b> below for more details on the interface. This option can be a simple path to the shader file, but it’s also possible to specify extra options to the shader. Currently, the only extra options supported are macro defines. Syntax:</p> <pre>shader = {
        path = &quot;path/to/shader.glsl&quot;;
        defines = {
                COLOR = &quot;vec4(1.0, 0.0, 0.0, 1.0)&quot;;
        };
};</pre> <p>This will prepend #define COLOR vec4(1.0, 0.0, 0.0, 1.0) to your shader (note the lack of double quotes). The value of a define MUST be a string, any string will be accepted and no sanitization is performed.</p> <p>animations</p>
<p>Define window-specific animation scripts. The format of this option is the same as the top-level <i>animations</i> option. You can find more information in the <b>ANIMATIONS</b> section. If animation scripts are defined in multiple matching rules, they will be merged together. If multiple matching rules contain animation scripts for the same trigger, the last one will take effect, the same as other options.</p> <h3>Migrating old rules</h3>
<p>Most of the rule options should 1:1 map to the new window rules. Here is a list of the non-trivial ones and how to achieve the same effect with window rules.</p>
<p><b>Inactive dimming and opacity</b></p>
<p>This includes options <b>-i</b>, <b>--inactive-opacity</b>=<i>OPACITY</i>, <b>--inactive-dim</b> <i>VALUE</i>, <b>--active-opacity</b> <i>OPACITY</i>, <b>--inactive-opacity-override</b>, <b>--mark-wmwin-focused</b>, and <b>--mark-ovredir-focused</b>. When using the window rules, the compositor no longer have an &quot;active window&quot; concept, as it is easy to achieve with window rules. You can use match = &quot;focused || group_focused&quot; to match windows that would have been considered active with the old options. Then you can set the opacity and dim level for matched windows accordingly. <b>--mark-wmwin-focused</b> and <b>--mark-ovredir-focused</b> can be achieved by adding || wmwin and || override_redirect to the match string, respectively. <b>--inactive-opacity-override</b> can be achieved by setting opacity-override = true.</p>
<p><br/>
<b>Note</b></p><p>Setting <i>opacity</i> explicitly with a rule will override the opacity value from the window properties (i.e. <i>_NET_WM_WINDOW_OPACITY</i>), which is used by tools like picom-trans for setting the opacity of window. If you would like to keep using tools like picom-trans, you can choose to set the opacity only for windows without the opacity property by matching ! _NET_WM_WINDOW_OPACITY.</p>
 <p><b>Active window</b></p>
<p>This includes option <b>--focus-exclude</b> <i>CONDITION</i>. This option was only used to influence what windows are considered active, to apply inactive opacity and dimming. Since with window rules you no longer need the compositor to help you decide what is active and what is not (see above), this option is no longer needed.</p>
<p><b>Rounded corners and fullscreen windows</b></p>
<p>Rounded corners are no longer automatically disabled for fullscreen windows. If you want to disable rounded corners for fullscreen windows, you can use the following rule:</p> <pre>rules = (
        { match = &quot;fullscreen&quot;; corner-radius = 0; },
)</pre> <h2>FORMAT OF CONDITIONS</h2>
<p>Some options accept a condition string to match certain windows. A condition string is formed by one or more conditions, joined by logical operators.</p>
<p>Formal grammar for a condition looks like this:</p>
 <pre>Condition &lt;- Term ('||' Term)*
Term &lt;- Item ('&amp;&amp;' Item)*
Item &lt;- '!'? Target '@'? ('[' Index ']')? (Operator Pattern)? | '(' Condition ')'</pre> <p>Concretely speaking, a condition is a sequence of one or more simple pattern matching <i>Item</i>s, joined by logical operators &amp;&amp; (and) and || (or). &amp;&amp; has higher precedence than ||. Both operators are left-associative. Parentheses can be used to raise precedence. If an <i>Item</i> has a leading negation operator (!), the result of the item is negated.</p>
<p>Inside an <i>Item</i>:</p>
<p><i>Target</i></p>
<p>is either a predefined target name, or the name of a window property to match.</p><p>Supported predefined targets are:</p> <p>x, y, x2, y2</p>
<p>Window coordinates, from the top-left corner of the window (x, y) to the bottom-right corner (x2, y2).</p>
<p>width, height</p>
<p>Size of the window.</p>
<p>widthb, heightb</p>
<p>Like width and height, but including the window border.</p>
<p>border_width</p>
<p>Width of the window border.</p>
<p>fullscreen</p>
<p>Whether the window is fullscreen. If <b>--no-ewmh-fullscreen</b> is set, this is determined by the window size and position; otherwise, it is determined by the <i>_NET_WM_STATE_FULLSCREEN</i> property.</p>
<p>override_redirect</p>
<p>Whether the window is override-redirect.</p>
<p>argb</p>
<p>Whether the window has an ARGB visual.</p>
<p>focused</p>
<p>Whether the window is focused.</p>
<p>group_focused</p>
<p>Whether the window is in the same window group as the focused window. This requires <b>--detect-transient</b> or <b>--detect-client-leader</b>.</p>
<p>wmwin</p>
<p>Whether the window looks like a WM window, i.e. has no client window and is not override-redirected.</p>
<p>bounding_shaped</p>
<p>Whether the window has a bounding shape.</p>
<p>rounded_corners</p>
<p>Whether the window bounding shape only has rounded corners, and is otherwise rectangular. This implies bounding_shaped. Requires <b>--detect-rounded-corners</b>. This has no relation to <b>--corner-radius</b> <i>VALUE</i>.</p>
<p>window_type</p>
<p>Window type, as defined by <i>_NET_WM_WINDOW_TYPE</i>. Name only, e.g. <i>normal</i> means <i>_NET_WM_WINDOW_TYPE_NORMAL</i>. Because a window can have multiple types, testing for equality succeeds if any of the window’s types match.</p>
<p>name</p>
<p>Name of the window. This is either <i>_NET_WM_NAME</i> or <i>_WM_NAME</i>.</p>
<p>class_i, class_g</p>
<p>Instance and general class of the window. This is the first and second value of <i>_WM_CLASS</i>, respectively.</p>
<p>role</p>
<p>Window role. This is the value of <i>_WM_WINDOW_ROLE</i>.</p>
<p>urgent</p>
<p>Whether the window is expecting immediate user action, as defined by the ICCCM. This only checks if the urgency bit is set in <i>WM_HINTS</i>. Interpretation of this bit varies among applications and window managers. Some of them also sets <i>_NET_WM_STATE_DEMANDS_ATTENTION</i> in <i>_NET_WM_STATE</i> to indicate urgency, so you might want to also check that (e.g. _NET_WM_STATE@[*] = '_NET_WM_STATE_DEMANDS_ATTENTION').</p> <p><i>Target</i> can be followed by an optional @ if the window attribute should be be looked up on client window. Otherwise the frame window will be used.</p> <p><i>Index</i></p>
<p>is the index number of the property to look up. For example, [2] returns the third value of the property. If not specified, the first value (index [0]) is used implicitly. Use the special value [*] to perform matching against all available property values using logical OR. None of the predefined targets have multiple values, so do not use this with them.</p>
<p><i>Operator</i> and <i>Pattern</i></p>
<p>define how <i>Target</i> will be matched. They can be omitted together, in which case the existence of the window property is checked when <i>Target</i> is not a predefined target; for a predefined <i>Target</i>, omitting <i>Operator</i> and <i>Pattern</i> is equivalent to writing != 0.</p><p>Available operators change depends on the type of <i>Target</i> being matched. If the target is a number, the operators are =, &gt;, &lt;, &gt;=, &lt;=, as well as their negation, obtained by prefixing the operator with ! (e.g. !=, !&gt;, etc.). If the target is a string, the operators are = (strict equal), *= (substring match), ^= (starts with), %= (match with glob), ~= (match with regex), as well as their case insensitive variants ?=, *?=, ^?=, %?=, ~?=. String operators can be negated by prefixing the operator with ! as well (e.g. !=, !*=, etc.).</p>
<p><i>Pattern</i> is either an integer or a string enclosed by single or double quotes. Python-3-style escape sequences are supported for strings. Boolean values are interpreted as integers, i.e. writing true is equivalent to 1, and false 0.</p> <p>Examples:</p>
 <pre># If the window is focused
focused
focused = 1
# If the window is not override-redirected
!override_redirect
override_redirect = false
override_redirect != true
override_redirect != 1
# If the window is a menu
window_type *= &quot;menu&quot;
_NET_WM_WINDOW_TYPE@ *= &quot;MENU&quot;
# If the window is marked hidden: _NET_WM_STATE contains _NET_WM_STATE_HIDDEN
_NET_WM_STATE@[*] = &quot;_NET_WM_STATE_HIDDEN&quot;
# If the window is marked sticky: _NET_WM_STATE contains an atom that contains
# &quot;sticky&quot;, ignore case
_NET_WM_STATE@[*] *?= &quot;sticky&quot;
# If the window name contains &quot;Firefox&quot;, ignore case
name *?= &quot;Firefox&quot;
_NET_WM_NAME@ *?= &quot;Firefox&quot;
# If the window name ends with &quot;Firefox&quot;
name %= &quot;*Firefox&quot;
name ~= &quot;Firefox$&quot;
# If the window has a property _COMPTON_SHADOW with value 0, type CARDINAL,
# format 32, value 0, on its frame window
_COMPTON_SHADOW = 0
# If the third value of _NET_FRAME_EXTENTS is less than 20, or there's no
# _NET_FRAME_EXTENTS property on client window
_NET_FRAME_EXTENTS@[2] &lt; 20 || !_NET_FRAME_EXTENTS@
# The pattern here will be parsed as &quot;dd4&quot;
name = &quot;\x64\x64\o64&quot;
# These two are equivalent
name = 'Firefox' || name = 'Chromium' &amp;&amp; class_i = 'Navigator'
name = 'Firefox' || (name = 'Chromium' &amp;&amp; class_i = 'Navigator')</pre> <h2>ANIMATIONS</h2>
<p>picom supports fading animation when you open or close a window. In addition to that, picom also has a very powerful animation script system, which can be used to animate many aspects of a window based on certain triggers. Animation scripts can be defined in your configuration file by setting the option <i>animations</i>. It is also possible to define animations per-window using the <b>WINDOW RULES</b> system, by setting the animations option in a rule. (Read the rest of this section first before you go there.)</p>
<p>The basic syntax of the <i>animations</i> option is as follows:</p>
 <pre>animations = ({
        triggers = [ ... ];
        suppressions = [ ... ];
        # more options follow
        ...
}, {
        # another animation script
}, ...)</pre> <p>animations = ( ... ) sets <i>animations</i> to a list, which can contain multiple sub-items, each item is an animation script. An animation script is a group containing multiple entries (i.e. { key = value; ... }). All animation scripts share some common options, like <i>triggers</i> and <i>suppressions</i>, they also contain more options that either defines the actual animation, or selects an animation preset.</p> <h3>Common options</h3>
<p><i>triggers</i></p>
<p>A list of triggers specifying when this animation should be started. Each trigger can have at most one animation script associated to it, otherwise the behavior is undefined, and a warning will be issued.</p><p>Valid triggers are:</p> <p><i>open</i></p>
<p>When a window is opened.</p>
<p><i>close</i></p>
<p>When a window is closed.</p>
<p><i>show</i></p>
<p>When a minimized or iconified window is shown.</p>
<p><i>hide</i></p>
<p>When a window is minimized or iconified.</p>
<p><i>increase-opacity</i></p>
<p>When the opacity or the blur opacity of a window is increased. If the opacity and the blur opacity changed in different directions, the opacity change takes precedence.</p>
<p><i>decrease-opacity</i></p>
<p>When the opacity or the blur opacity of a window is decreased. If the opacity and the blur opacity changed in different directions, the opacity change takes precedence.</p>
<p><i>size</i>, <i>position</i></p>
<p>When the size or position of a window is changed. If both changed, the size trigger has priority. (EXPERIMENTAL)</p>
<p><i>color</i></p>
<p>When some color property of a window is changed. Right now this only includes <i>shadow-color</i>.</p>
<p><i>geometry</i></p>
<p>Alias of size + position.</p>
<p><br/>
<b>Warning</b></p><p>The <i>size</i> and <i>position</i> triggers are experimental. Using this means you accept the caveat that these animations will also trigger when you manually resize or move a window, like when you drag the window around with your mouse.</p>
 <p><i>suppressions</i></p>
<p>Which other animations should be suppressed when this animation is running. Normally, if another trigger is activated while an animation is already running, the animation in progress will be interrupted and the new animation will start. If you want to prevent this, you can set the suppressions option to a list of triggers that should be suppressed. This is optional, the default value for this is an empty list.</p> <h3>Presets</h3>
<p>Defining an animation is a bit involved. To make animations more approachable, without you having to learn the nitty-gritty details of the script system, picom provides a number of presets that you can use by just specifying a handful of options.</p>
<p>To choose a preset, add a <i>preset</i> option to an animation script group, like this:</p>
 <pre>animations = ({
        triggers = [ &quot;close&quot;, &quot;hide&quot; ];
        preset = &quot;slide-out&quot;;
        direction = &quot;down&quot;;
        ...
}, ...)</pre> <p>Some presets have additional options that you can set to customize the animation. In this example, the <i>slide-out</i> preset has a <i>direction</i> option specifying the direction of the sliding animation.</p>

<p><br/>
<b>Note</b></p><p>Describing animations with only words is difficult. We have short video clips showing off each preset, but sadly they cannot be included in this manpage. The web version of this document hosted on our website at <br/> <i></i> &lt;https://picom.app&gt; on the other hand, does have those clips.</p>
 <p>The following presets are available:</p> <p><i>slide-in</i>, <i>slide-out</i></p> <p>Show/hide the window with a sliding animation.</p>

<p><b>Options</b></p> <p><i>direction</i></p>
<p>The sliding direction, valid values are <i>up</i>, <i>down</i>, <i>left</i>, <i>right</i>.</p>
<p><i>duration</i></p>
<p>Duration of the animation in seconds. (Can be fractional).</p> <p><i>fly-in</i>, <i>fly-out</i></p> <p>Show/hide the window with a flying animation.</p>

<p><b>Options</b></p> <p><i>direction</i></p>
<p>The flying direction, valid values are <i>up</i>, <i>down</i>, <i>left</i>, <i>right</i>.</p>
<p><i>duration</i></p>
<p>Duration of the animation in seconds.</p> <p><i>appear</i>, <i>disappear</i></p> <p>Show/hide the window with a combination of scaling and fading.</p>

<p><b>Options</b></p> <p><i>scale</i></p>
<p>The scaling factor of the window, 1.0 means no scaling.</p>
<p><i>duration</i></p>
<p>Duration of the animation in seconds.</p> <p><i>geometry-change</i></p> <p>Animate the geometry (i.e. size and position) change of the window.</p>

<p><br/>
<b>Warning</b></p><p>This makes use of both the <i>geometry</i> trigger, and the <i>saved-image-blend</i> output variable. Both of these features are experimental and may not work as expected.</p>
 
<p><b>Options</b></p> <p><i>duration</i></p>
<p>Duration of the animation in seconds.</p> <h3>Advanced</h3>
<p>If the existing presets don’t meet your needs, it is always possible to define your own animations. To put it simply, an animation script is just a collection of variables, and how their values should be computed. Animation scripts, when running, are evaluated once per frame, and the values of some of the variables are then used to animate the window.</p>
<p><b>Basic syntax</b></p>
<p>To concretely illustrate what the above means, here is an example:</p>
 <pre># this animation script does nothing to your windows by the way.
animations = ({
        # common options, these are not part of the collection of variables
        triggers = [ &quot;open&quot; ];
        # variables
        a = 10;
        b = &quot;a * 10&quot;;
        c = &quot;a + b&quot;;
        d = {
                curve = &quot;cubic-bezier(0.25, 0.1, 0.25, 1.0)&quot;;
                duration = 0.5;
                delay = 0;
                start = 0;
                end = 1;
        };
        # more options follow
        # ...
}, ...)</pre> <p>A variable can be defined as a number, an expression, or a timing function. In the example above, <i>a</i> is defined to be a number (10), <i>b</i> is defined to be the result of the expression a * 10, and <i>c</i> similarly. Expression used to define one variable can refer to other variables in the same script. This is how you can create complex animations. Where the variables are defined in the script does not matter, as long as no circular references exist.</p>

<p><br/>
<b>Note</b></p><p>Because variable names can contain dashes (-), minus signs in expressions must be surrounded by spaces. For example, a - 10 means a minus 10, whereas a-10 is a variable named a-10.</p>
 <p><i>d</i> is a timing function, which is a group with several options specifying its behavior. Timing functions are what drives an animation. If no timing function is defined in an animation script, nothing will be animated and the animation will end instantly.</p>
<p>These options are valid for a timing function:</p> <p><i>curve</i></p>
<p>Type of the curve and its parameters. It can be <i>linear</i>, which takes no parameters and defines a linear curve; or <i>cubic-bezier</i>, which takes four parameters for the four control points of the cubic bezier curve; or <i>steps</i>, which takes one or two parameters, the first is the number of steps, the second is the &quot;jumpterm&quot;, which can be <i>jump-start</i>, <i>jump-end</i>, <i>jump-none</i>, or <i>jump-both</i>. The <i>curve</i> option is optional, is not specified, the linear curve will be used.</p>
<p><i>delay</i></p>
<p>The number of seconds to wait before the value starts changing. Optional, defaults to 0.</p>
<p><i>duration</i></p>
<p>The number of seconds it will take for the value to go from <i>start</i> to <i>end</i> once it starts changing. Mandatory. And must be greater than 0.</p>
<p><i>start</i></p>
<p>The start value of the variable. Mandatory.</p>
<p><i>end</i></p>
<p>The end value of the variable. Mandatory.</p> <p>All options except <i>curve</i> can be set to expressions. Timing function options are not variables themselves.</p>

<p><br/>
<b>Note</b></p><p>If any of <i>delay</i>, <i>duration</i>, <i>start</i>, or <i>end</i> is defined with an expression, the expression will be evaluated only once when the animation starts. The values of <i>delay</i>, <i>duration</i>, <i>start</i>, and <i>end</i> will then be fixed for the duration of the animation.</p>
 <p>The total duration of an animation is determined by the duration of the timing function with the longest duration. The animation will end when the longest timing function ends. Once an animation ends, its effects on the window will be removed.</p>
<p>There isn’t any restriction on what you can name the variables. Obviously they cannot conflict with the names of common options (<i>triggers</i>, <i>suppressions</i>, and <i>preset</i>), but other than that, you can name them whatever you want as long as libconfig allows it. Some variable names have special meanings as we will see below.</p>
<p><b>Output variables</b></p>
<p>Now you know how to write an animation script. But what we just wrote doesn’t actually do anything to the window. To animate a window, we define a set of special variable names which we will call &quot;output variables&quot;. If you define variables with these names, their values will be used to animate the window.</p>
<p>For example, if you define an animation script like this:</p>
 <pre>animations = ({
        triggers = [ &quot;open&quot; ];
        offset-x = {
                duration = 2;
                start = 0;
                end = 100;
        };
}, ...)</pre> <p>Then when a window opens, it will move 100 pixels to the right over the course of 2 seconds.</p>

<p><br/>
<b>Warning</b></p><p>Although we did say you can name your variables whatever you want, if some of them become output variables in the future, your animation script will behave unexpectedly. To avoid this kind of problems, we reserve several classes of variable names which we will never use for special variables. These are: 1) any names that start with a single letter followed by a dash (e.g. a-, b-, etc.); 2) any names that start with var-, tmp-, or user-. If you need to define a non-output variable, use one of these names.</p>
 <p>Currently, these output variables are supported:</p> <p><i>offset-x</i>, <i>offset-y</i></p>
<p>The offset of the window in the X and Y direction, respectively. The window body will be moved by this amount. Note this does not affect the shadow, so if you define these but not <i>shadow-offset-x</i> or <i>shadow-offset-y</i>, the shadow will remain where the window was without the animation.</p>
<p><i>shadow-offset-x</i>, <i>shadow-offset-y</i></p>
<p>The offset of the shadow in the X and Y direction, respectively. The shadow will be moved by this amount. This offset applies <b>after</b> the window and the shadow has been scaled.</p>
<p><i>opacity</i></p>
<p>The opacity of the window. This is a number between 0 and 1.</p>
<p><i>blur-opacity</i></p>
<p>The opacity of the blur behind the window. This is a number between 0 and 1.</p>
<p><i>shadow-opacity</i></p>
<p>The opacity of the shadow. This is a number between 0 and 1.</p>
<p><i>shadow-red</i>, <i>shadow-green</i>, <i>shadow-blue</i></p>
<p>Color of the shadow. Each component is specified separately, each number is between 0 and 1.</p>
<p><i>scale-x</i>, <i>scale-y</i>, <i>shadow-scale-x</i>, <i>shadow-scale-y</i></p>
<p>The scaling factor of the window and shadow in the X and Y direction, respectively. 1.0 means no scaling. The window body and the shadow are scaled independently. When they are scaled, the scale origin will be the top-left corner of the window, for <b>both</b> of them.</p>
<p><i>crop-x</i>, <i>crop-y</i>, <i>crop-width</i>, <i>crop-height</i></p>
<p>These four values combined defines a rectangle on the screen. The window and its shadow will be cropped to this rectangle. If not defined, the window and shadow will not be cropped.</p>
<p><i>saved-image-blend</i></p>
<p>When the window’s geometry changes, its content will often change drastically, creating a jarring discontinuity. This output variable allows you to blend the window’s content before and after the geometry change, the before and after images will be stretched appropriately to match the animation. This way you can smoothly animated geometry changes. This is a number between 0 and 1. 0 means the saved image is not used, whereas 1 means you will only see the saved image. (EXPERIMENTAL)</p>
<p><br/>
<b>Warning</b></p><p>The <i>saved-image-blend</i> variable is experimental. It might work incorrectly, cause visual artifacts, or slow down your system. You are welcome to open an issue on GitHub if you encounter any problems to help us improve it, though resolution is not guaranteed.</p>
 <p>All coordinates are in pixels, and are in the coordinate system of the screen. Sizes are also in pixels.</p>

<p><br/>
<b>Important</b></p><p>If an output variable name is not defined in your animation script, it will take the default value for whichever state the window is in. Specifically, if you don’t define an <i>opacity</i> variable in the animation script for the &quot;close&quot; or &quot;hide&quot; trigger, a closed window will, by default, have 0 opacity. So you will just see it disappear instantly. Oftentimes, you will want to set <i>opacity</i> to 1 to make the window visible for the duration of the animation.</p>
 <p><b>Context variables</b></p>
<p>Now you know how to animate a window. But this is still not powerful enough to support most animations you might want to define. For example, if you want your window to fly out the right side of your screen, the amount of pixels it has to move depends on where it is on the screen, and its width. For the last piece of the puzzle, we have context variables.</p>
<p>A context variable is a variable picom defines for you, and you can use them in expressions like any other variables. Their values reflect certain attributes of the window you are animating.</p>

<p><br/>
<b>Warning</b></p><p>If you define a variable with the same name as a context variable, your variable will shadow the context variable. Since more context variables can be added in the future, this can be difficult to avoid. Thus, the same rule for output variables applies here as well: if you need to define a temporary variable, use one of the reserved names.</p>
 <p>Currently, these context variables are defined:</p> <p><i>window-x</i>, <i>window-y</i></p>
<p>The coordinates of the top-left corner of the window.</p>
<p><i>window-width</i>, <i>window-height</i></p>
<p>The size of the window.</p>
<p><i>window-x-before</i>, <i>window-y-before</i>, <i>window-width-before</i>, <i>window-height-before</i></p>
<p>The size and coordinates of the window from the previous frame. This is only meaningfully different from the normal window geometry variables inside animations triggered by the <i>geometry</i> trigger.</p>
<p><i>window-monitor-x</i>, <i>window-monitor-y</i>, <i>window-monitor-width</i>, <i>window-monitor-height</i></p>
<p>Defines the rectangle which reflects the monitor the window is on. If the window is not fully contained in any monitor, the rectangle will reflect the entire virtual screen.</p>
<p><i>window-raw-opacity-before</i>, <i>window-raw-opacity</i></p>
<p>Animation triggers are usually accompanied by a change in the window’s opacity. For example, when a window is opened, its opacity changes from 0 to 1. These two variables reflect the opacity of the window for the previous and current frame. They are useful if you want to smoothly transition the window’s opacity.</p>
<p><i>window-blur-opacity-before</i>, <i>window-blur-opacity</i></p>
<p>The blur opacity of the window for the previous and current frame.</p>
<p><i>window-shadow-red</i>, <i>window-shadow-green</i>, <i>window-shadow-blue</i>, <i>window-shadow-red-before</i>, <i>window-shadow-green-before</i>, <i>window-shadow-blue-before</i></p>
<p>Color of the shadow before and after the shadow color change. (See notes below about <i>window-*-before</i> variables.</p> 
<p><br/>
<b>Important</b></p><p>All of the <i>window-*-before</i> variables are updated every frame, and reflects the state of the window in the previous frame. Which means they will only be meaningful for a single frame, when an animation has just been triggered. Which means you should only use them to define the <i>start</i>, <i>end</i>, <i>duration</i>, or <i>delay</i> values of a timing function, since these values are only evaluated once when the animation starts.</p>
 <h3>Share your animations</h3>
<p>If you have created an animation script that you think is particularly cool, you are encouraged to share it with the community. You can submit an issue or a pull request to picom on GitHub, and get a chance to have your animation included as one of the presets, so it can be used by everyone.</p> <h2>SHADER INTERFACE</h2>
<p>This section describes the interface of a custom shader, how it is used by picom, and what parameters are passed by picom to the shader.</p>
<p>A custom shader is a GLSL fragment shader program, which can be used to override the default way of how a window is rendered. If a custom shader is used, the default picom effects (e.g. dimming, color inversion, etc.) will no longer be automatically applied. It would be the custom shader’s responsibility to apply these effects.</p>
<p>The interface between picom and a custom shader is dependent on which backend is being used. The xrender backend doesn’t support shader at all. Here we describe the interface provided by the glx backend.</p>
<p>The shader must define a function, <i>vec4 window_shader()</i>, which would be the entry point of the shader. The returned <i>vec4</i> will be used to set <i>gl_FragColor</i>. A function, <i>vec4 default_post_processing(vec4 c)</i>, is provided for applying the default picom effects to input color 'c'.</p>
<p>The following uniform/input variables are made available to the shader:</p>
 <pre>in vec2 texcoord;             // texture coordinate of the fragment
uniform float opacity;        // opacity of the window (0.0 - 1.0)
uniform float dim;            // dimming factor of the window (0.0 - 1.0, higher means more dim)
uniform float corner_radius;  // corner radius of the window (pixels)
uniform float border_width;   // estimated border width of the window (pixels)
uniform bool invert_color;    // whether to invert the color of the window
uniform sampler2D tex;        // texture of the window
uniform vec2 effective_size;  // effective dimensions of the texture (repeats pixels if larger than tex)
uniform sampler2D brightness; // estimated brightness of the window, 1x1 texture
uniform float max_brightness; // configured maximum brightness of the window (0.0 - 1.0)
uniform float time;           // time in milliseconds, counting from an unspecified starting point</pre> <p>The default behavior of picom window rendering can be replicated by the following shader:</p>
 <pre>#version 330
in vec2 texcoord;             // texture coordinate of the fragment
uniform sampler2D tex;        // texture of the window
// Default window post-processing:
// 1) invert color
// 2) opacity / transparency
// 3) max-brightness clamping
// 4) rounded corners
vec4 default_post_processing(vec4 c);
// Default window shader:
// 1) fetch the specified pixel
// 2) apply default post-processing
vec4 window_shader() {
    vec2 texsize = textureSize(tex, 0);
    vec4 c = texture2D(tex, texcoord / texsize, 0);
    return default_post_processing(c);
}</pre> <p>The interface is expected to be mostly stable.</p> <h2>CONFIGURATION FILES</h2>
<p>picom could read from a configuration file if libconfig support is compiled in. If <b>--config</b> is not used, picom will seek for a configuration file in $XDG_CONFIG_HOME/picom.conf (~/.config/picom.conf, usually), then $XDG_CONFIG_HOME/picom/picom.conf, then $XDG_CONFIG_DIRS/picom.conf (often /etc/xdg/picom.conf), then $XDG_CONFIG_DIRS/picom/picom.conf.</p>
<p>When @include directive is used in the config file, picom will first search for the included file in the parent directory of picom.conf, then in $XDG_CONFIG_HOME/picom/include/, then in $XDG_CONFIG_DIRS/picom/include.</p>
<p>picom uses general libconfig configuration file format. A sample configuration file is available as picom.sample.conf in the source tree. Most of command line switches can be used as options in configuration file as well. For example, <b>--vsync</b> option documented above can be set in the configuration file using `vsync = `. Command line options will always overwrite the settings in the configuration file.</p>
<p>Some options can only be set in the configuration file. Such options include rules (see <b>WINDOW RULES</b>), animations (see <b>ANIMATIONS</b>), wintypes (see below).</p>
<p>Window-type-specific settings allow you to set window-specific options based on the window type. These settings are exposed only in configuration file. The format of this option is as follows:</p>
 <pre>wintypes:
{
  WINDOW_TYPE = { fade = BOOL; shadow = BOOL; opacity = FLOAT; focus = BOOL; blur-background = BOOL; full-shadow = BOOL; clip-shadow-above = BOOL; redir-ignore = BOOL; };
};</pre> 
<p><br/>
<b>Warning</b></p><p>Using this is highly discouraged, see the <b>WINDOW RULES</b> section for the recommended way to set window-specific options.</p>
 
<p><br/>
<b>Important</b></p><p>According to the window manager specification, a window can have multiple types. But due to the limitation of how <i>wintypes</i> was implemented, if a window has multiple types, then for the purpose of applying wintypes options, one of the window types will be chosen at random. Again, you are recommended to use <b>WINDOW RULES</b> instead.</p>
 <p><i>WINDOW_TYPE</i> is one of the 15 window types defined in EWMH standard: &quot;unknown&quot;, &quot;desktop&quot;, &quot;dock&quot;, &quot;toolbar&quot;, &quot;menu&quot;, &quot;utility&quot;, &quot;splash&quot;, &quot;dialog&quot;, &quot;normal&quot;, &quot;dropdown_menu&quot;, &quot;popup_menu&quot;, &quot;tooltip&quot;, &quot;notification&quot;, &quot;combo&quot;, and &quot;dnd&quot;.</p>
<p>Following per window-type options are available:</p> <p>fade, shadow</p>
<p>Controls window-type-specific shadow and fade settings.</p>
<p>opacity</p>
<p>Controls default opacity of the window type.</p>
<p>focus</p>
<p>Controls whether the window of this type is to be always considered focused. (By default, all window types except &quot;normal&quot; and &quot;dialog&quot; has this on.)</p>
<p>blur-background</p>
<p>Controls whether the window of this type will have its transparent background blurred.</p>
<p>full-shadow</p>
<p>Controls whether shadow is drawn under the parts of the window that you normally won’t be able to see. Useful when the window has parts of it transparent, and you want shadows in those areas.</p>
<p>clip-shadow-above</p>
<p>Controls whether shadows that would have been drawn above the window should be clipped. Useful for dock windows that should have no shadow painted on top.</p>
<p>redir-ignore</p>
<p>Controls whether this type of windows should cause screen to become redirected again after been unredirected. If you have <b>--unredir-if-possible</b> set, and doesn’t want certain window to cause unnecessary screen redirection, you can set this to true.</p> <h2>BLUR</h2>
<p>You can configure how the window background is blurred using a 'blur' section in your configuration file. Here is an example:</p>
 <pre>blur:
{
  method = &quot;gaussian&quot;;
  size = 10;
  deviation = 5.0;
};</pre> <p>Available options of the <i>blur</i> section are:</p> <p><b>method</b></p>
<p>A string. Controls the blur method. Corresponds to the <b>--blur-method</b> command line option. Available choices are: <i>none</i> to disable blurring; <i>gaussian</i> for gaussian blur; <i>box</i> for box blur; <i>kernel</i> for convolution blur with a custom kernel; <i>dual_kawase</i> for dual-filter kawase blur. (default: none)</p>
<p><b>size</b></p>
<p>An integer. The size of the blur kernel, required by <i>gaussian</i> and <i>box</i> blur methods. For the <i>kernel</i> method, the size is included in the kernel. Corresponds to the <b>--blur-size</b> command line option (default: 3).</p>
<p><b>deviation</b></p>
<p>A floating point number. The standard deviation for the <i>gaussian</i> blur method. Corresponds to the <b>--blur-deviation</b> command line option (default: 0.84089642).</p>
<p><b>strength</b></p>
<p>An integer in the range 0-20. The strength of the <i>dual_kawase</i> blur method. Corresponds to the <b>--blur-strength</b> command line option. If set to zero, the value requested by <b>--blur-size</b> is approximated (default: 5).</p>
<p><b>kernel</b></p>
<p>A string. The kernel to use for the <i>kernel</i> blur method, specified in the same format as the <b>--blur-kern</b> option. Corresponds to the <b>--blur-kern</b> command line option.</p> <h2>SIGNALS</h2>
<p>•picom reinitializes itself upon receiving SIGUSR1.</p> <h2>D-BUS API</h2>
<p>It’s possible to control picom via D-Bus messages, by running picom with <b>--dbus</b> and send messages to com.github.chjj.compton.&lt;DISPLAY&gt;. &lt;DISPLAY&gt; is the display used by picom, with all non-alphanumeric characters transformed to underscores. For DISPLAY=:0.0 you should use com.github.chjj.compton._0_0, for example.</p>
<p>The D-Bus methods and signals are not yet stable, thus undocumented right now.</p> <h2>EXAMPLES</h2>
<p>•Disable configuration file parsing:</p> <pre>$ picom --config /dev/null</pre> 
<p>•Run picom with client-side shadow and fading:</p> <pre>$ picom -cf</pre> 
<p>•Same thing as above, plus making inactive windows 80% transparent, making frame 80% transparent, don’t fade on window open/close, and fork to background:</p> <pre>$ picom -bcf -i 0.8 -e 0.8 --no-fading-openclose</pre> 
<p>•Draw white shadows:</p> <pre>$ picom -c --shadow-red 1 --shadow-green 1 --shadow-blue 1</pre> 
<p>•Avoid drawing shadows on wbar window:</p> <pre>$ picom -c --shadow-exclude 'class_g = &quot;wbar&quot;'</pre> 
<p>•Enable VSync with GLX backend:</p> <pre>$ picom --backend glx --vsync</pre> <h2>BUGS</h2>
<p>Please submit bug reports to <i></i> &lt;https://github.com/yshui/picom&gt;.</p>
<p>Out dated information in this man page is considered a bug.</p> <h2>RESOURCES</h2>
<p>Homepage: <i></i> &lt;https://github.com/yshui/picom&gt;</p> <h2>SEE ALSO</h2>
<p><b>xcompmgr</b>(1), <b>picom-inspect</b>(1), <b>picom-trans</b>(1)</p> <h2>AUTHOR</h2>
<p>Yuxuan Shui</p>
