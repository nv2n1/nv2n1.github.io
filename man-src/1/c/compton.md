---

title: "compton(1)"
name: "compton"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compton/"
description: "compton – a compositor for X11"
---

<p>compton – a compositor for X11</p> <h2>SYNOPSIS</h2>
<pre><code>compton [OPTIONS]</code></pre><h2>WARNING</h2>
<p>This man page may be less up-to-date than the usage text in compton (compton -h).</p> <h2>DESCRIPTION</h2>
<p>compton is a compositor based on Dana Jansens' version of xcompmgr (which itself was written by Keith Packard). It includes some improvements over the original xcompmgr, like window frame opacity and inactive window transparency.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Get the usage text embedded in program code, which may be more up-to-date than this man page.</p>
<p><b>-d</b> <i>DISPLAY</i></p>
<p>Display to be managed.</p>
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
<p><b>-m</b>, <b>--menu-opacity</b>=<i>OPACITY</i></p>
<p>Default opacity for dropdown menus and popup menus. (0.0 - 1.0, defaults to 1.0)</p>
<p><b>-c</b>, <b>--shadow</b></p>
<p>Enabled client-side shadows on windows. Note desktop windows (windows with <i>_NET_WM_WINDOW_TYPE_DESKTOP</i>) never get shadow.</p>
<p><b>-C</b>, <b>--no-dock-shadow</b></p>
<p>Avoid drawing shadows on dock/panel windows.</p>
<p><b>-z</b>, <b>--clear-shadow</b></p>
<p>Zero the part of the shadow’s mask behind the window. Note this may not work properly on ARGB windows with fully transparent areas.</p>
<p><b>-f</b>, <b>--fading</b></p>
<p>Fade windows in/out when opening/closing and when opacity changes, unless <b>--no-fading-openclose</b> is used.</p>
<p><b>-F</b></p>
<p>Equals to <b>-f</b>. Deprecated.</p>
<p><b>-i</b>, <b>--inactive-opacity</b>=<i>OPACITY</i></p>
<p>Opacity of inactive windows. (0.1 - 1.0, defaults to 1.0)</p>
<p><b>-e</b>, <b>--frame-opacity</b>=<i>OPACITY</i></p>
<p>Opacity of window titlebars and borders. (0.1 - 1.0, disabled by default)</p>
<p><b>-G</b>, <b>--no-dnd-shadow</b></p>
<p>Don’t draw shadows on drag-and-drop windows.</p>
<p><b>-b</b>, <b>--daemon</b></p>
<p>Daemonize process. Fork to background after initialization. Causes issues with certain (badly-written) drivers.</p>
<p><b>-S</b></p>
<p>Enable synchronous X operation (for debugging).</p>
<p><b>--show-all-xerrors</b></p>
<p>Show all X errors (for debugging).</p>
<p><b>--config</b> <i>PATH</i></p>
<p>Look for configuration file at the path. See <b>CONFIGURATION FILES</b> section below for where compton looks for a configuration file by default. Use /dev/null to avoid loading configuration file.</p>
<p><b>--write-pid-path</b> <i>PATH</i></p>
<p>Write process ID to a file.</p>
<p><b>--shadow-red</b> <i>VALUE</i></p>
<p>Red color value of shadow (0.0 - 1.0, defaults to 0).</p>
<p><b>--shadow-green</b> <i>VALUE</i></p>
<p>Green color value of shadow (0.0 - 1.0, defaults to 0).</p>
<p><b>--shadow-blue</b> <i>VALUE</i></p>
<p>Blue color value of shadow (0.0 - 1.0, defaults to 0).</p>
<p><b>--inactive-opacity-override</b></p>
<p>Let inactive opacity set by <b>-i</b> overrides the windows' <i>_NET_WM_OPACITY</i> values.</p>
<p><b>--active-opacity</b> <i>OPACITY</i></p>
<p>Default opacity for active windows. (0.0 - 1.0, defaults to 1.0)</p>
<p><b>--inactive-dim</b> <i>VALUE</i></p>
<p>Dim inactive windows. (0.0 - 1.0, defaults to 0.0)</p>
<p><b>--mark-wmwin-focused</b></p>
<p>Try to detect WM windows (a non-override-redirect window with no child that has WM_STATE) and mark them as active.</p>
<p><b>--mark-ovredir-focused</b></p>
<p>Mark override-redirect windows that doesn’t have a child window with WM_STATE focused.</p>
<p><b>--no-fading-openclose</b></p>
<p>Do not fade on window open/close.</p>
<p><b>--no-fading-destroyed-argb</b></p>
<p>Do not fade destroyed ARGB windows with WM frame. Workaround of bugs in Openbox, Fluxbox, etc.</p>
<p><b>--shadow-ignore-shaped</b></p>
<p>Do not paint shadows on shaped windows. Note shaped windows here means windows setting its shape through X Shape extension. Those using ARGB background is beyond our control. Deprecated, use --shadow-exclude 'bounding_shaped' or --shadow-exclude 'bounding_shaped &amp;&amp; !rounded_corners' instead.</p>
<p><b>--detect-rounded-corners</b></p>
<p>Try to detect windows with rounded corners and don’t consider them shaped windows. The accuracy is not very high, unfortunately.</p>
<p><b>--detect-client-opacity</b></p>
<p>Detect <i>_NET_WM_OPACITY</i> on client windows, useful for window managers not passing <i>_NET_WM_OPACITY</i> of client windows to frame windows.</p>
<p><b>--refresh-rate</b> <i>REFRESH_RATE</i></p>
<p>Specify refresh rate of the screen. If not specified or 0, compton will try detecting this with X RandR extension.</p>
<p><b>--vsync</b> <i>VSYNC_METHOD</i></p>
<p>Set VSync method. VSync methods currently available:</p>
<p>•<i>none</i>: No VSync</p>

<p>•<i>drm</i>: VSync with <i>DRM_IOCTL_WAIT_VBLANK</i>. May only work on some (DRI-based) drivers.</p>

<p>•<i>opengl</i>: Try to VSync with <i>SGI_video_sync</i> OpenGL extension. Only work on some drivers.</p>

<p>•<i>opengl-oml</i>: Try to VSync with <i>OML_sync_control</i> OpenGL extension. Only work on some drivers.</p>

<p>•<i>opengl-swc</i>: Try to VSync with <i>SGI_swap_control</i> OpenGL extension. Only work on some drivers. Works only with GLX backend. Known to be most effective on many drivers. Does not guarantee to control paint timing.</p>

<p>•<i>opengl-mswc</i>: Try to VSync with <i>MESA_swap_control</i> OpenGL extension. Basically the same as <i>opengl-swc</i> above, except the extension we use.</p>
<p>(Note some VSync methods may not be enabled at compile time.)</p> <p><b>--vsync-aggressive</b></p>
<p>Attempt to send painting request before VBlank and do XFlush() during VBlank. Reported to work pretty terribly. This switch may be lifted out at any moment.</p>
<p><b>--alpha-step</b> <i>VALUE</i></p>
<p>X Render backend: Step for pregenerating alpha pictures. (0.01 - 1.0, defaults to 0.03)</p>
<p><b>--dbe</b></p>
<p>Enable DBE painting mode, intended to use with VSync to (hopefully) eliminate tearing. Reported to have no effect, though.</p>
<p><b>--paint-on-overlay</b></p>
<p>Painting on X Composite overlay window instead of on root window.</p>
<p><b>--sw-opti</b></p>
<p>Limit compton to repaint at most once every 1 / <i>refresh_rate</i> second to boost performance. This should not be used with <b>--vsync</b> drm/opengl/opengl-oml as they essentially does <b>--sw-opti</b>'s job already, unless you wish to specify a lower refresh rate than the actual value.</p>
<p><b>--use-ewmh-active-win</b></p>
<p>Use EWMH <i>_NET_ACTIVE_WINDOW</i> to determine currently focused window, rather than listening to <i>FocusIn</i>/<i>FocusOut</i> event. Might have more accuracy, provided that the WM supports it.</p>
<p><b>--respect-prop-shadow</b></p>
<p>Respect <i>_COMPTON_SHADOW</i>. This a prototype-level feature, which you must not rely on.</p>
<p><b>--unredir-if-possible</b></p>
<p>Unredirect all windows if a full-screen opaque window is detected, to maximize performance for full-screen windows. Known to cause flickering when redirecting/unredirecting windows. <b>--paint-on-overlay</b> may make the flickering less obvious.</p>
<p><b>--unredir-if-possible-delay</b> <i>MILLISECONDS</i></p>
<p>Delay before unredirecting the window, in milliseconds. Defaults to 0.</p>
<p><b>--unredir-if-possible-exclude</b> <i>CONDITION</i></p>
<p>Conditions of windows that shouldn’t be considered full-screen for unredirecting screen.</p>
<p><b>--shadow-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should have no shadow.</p>
<p><b>--fade-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should not be faded.</p>
<p><b>--focus-exclude</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should always be considered focused.</p>
<p><b>--inactive-dim-fixed</b></p>
<p>Use fixed inactive dim value, instead of adjusting according to window opacity.</p>
<p><b>--detect-transient</b></p>
<p>Use <i>WM_TRANSIENT_FOR</i> to group windows, and consider windows in the same group focused at the same time.</p>
<p><b>--detect-client-leader</b></p>
<p>Use <i>WM_CLIENT_LEADER</i> to group windows, and consider windows in the same group focused at the same time. <i>WM_TRANSIENT_FOR</i> has higher priority if <b>--detect-transient</b> is enabled, too.</p>
<p><b>--blur-background</b></p>
<p>Blur background of semi-transparent / ARGB windows. Bad in performance, with driver-dependent behavior. The name of the switch may change without prior notifications.</p>
<p><b>--blur-background-frame</b></p>
<p>Blur background of windows when the window frame is not opaque. Implies <b>--blur-background</b>. Bad in performance, with driver-dependent behavior. The name may change.</p>
<p><b>--blur-background-fixed</b></p>
<p>Use fixed blur strength rather than adjusting according to window opacity.</p>
<p><b>--blur-kern</b> <i>MATRIX</i></p>
<p>Specify the blur convolution kernel, with the following format:</p> <pre>WIDTH,HEIGHT,ELE1,ELE2,ELE3,ELE4,ELE5...</pre> <p>The element in the center must not be included, it will be forever 1.0 or changing based on opacity, depending on whether you have --blur-background-fixed. Yet the automatic adjustment of blur factor may not work well with a custom blur kernel.</p>
<p>A 7x7 Gaussian blur kernel (sigma = 0.84089642) looks like:</p>
 <pre>--blur-kern '7,7,0.000003,0.000102,0.000849,0.001723,0.000849,0.000102,0.000003,0.000102,0.003494,0.029143,0.059106,0.029143,0.003494,0.000102,0.000849,0.029143,0.243117,0.493069,0.243117,0.029143,0.000849,0.001723,0.059106,0.493069,0.493069,0.059106,0.001723,0.000849,0.029143,0.243117,0.493069,0.243117,0.029143,0.000849,0.000102,0.003494,0.029143,0.059106,0.029143,0.003494,0.000102,0.000003,0.000102,0.000849,0.001723,0.000849,0.000102,0.000003'</pre> <p>May also be one of the predefined kernels: 3x3box (default), 5x5box, 7x7box, 3x3gaussian, 5x5gaussian, 7x7gaussian, 9x9gaussian, 11x11gaussian. All Gaussian kernels are generated with sigma = 0.84089642 . You may use the accompanied compton-convgen.py to generate blur kernels.</p> <p><b>--blur-background-exclude</b> <i>CONDITION</i></p>
<p>Exclude conditions for background blur.</p>
<p><b>--resize-damage</b> <i>INTEGER</i></p>
<p>Resize damaged region by a specific number of pixels. A positive value enlarges it while a negative one shrinks it. If the value is positive, those additional pixels will not be actually painted to screen, only used in blur calculation, and such. (Due to technical limitations, with <b>--dbe</b> or <b>--glx-swap-method</b>, those pixels will still be incorrectly painted to screen.) Primarily used to fix the line corruption issues of blur, in which case you should use the blur radius value here (e.g. with a 3x3 kernel, you should use <b>--resize-damage</b> 1, with a 5x5 one you use <b>--resize-damage</b> 2, and so on). May or may not work with --glx-no-stencil. Shrinking doesn’t function correctly.</p>
<p><b>--invert-color-include</b> <i>CONDITION</i></p>
<p>Specify a list of conditions of windows that should be painted with inverted color. Resource-hogging, and is not well tested.</p>
<p><b>--opacity-rule</b> <i>OPACITY</i>:'CONDITION'</p>
<p>Specify a list of opacity rules, in the format PERCENT:PATTERN, like 50:name *= &quot;Firefox&quot;. compton-trans is recommended over this. Note we don’t make any guarantee about possible conflicts with other programs that set <i>_NET_WM_WINDOW_OPACITY</i> on frame or client windows.</p>
<p><b>--shadow-exclude-reg</b> <i>GEOMETRY</i></p>
<p>Specify a X geometry that describes the region in which shadow should not be painted in, such as a dock window region. Use --shadow-exclude-reg x10+0-0, for example, if the 10 pixels on the bottom of the screen should not have shadows painted on.</p>
<p><b>--xinerama-shadow-crop</b></p>
<p>Crop shadow of a window fully on a particular Xinerama screen to the screen.</p>
<p><b>--backend</b> <i>BACKEND</i></p>
<p>Specify the backend to use: xrender, glx, or xr_glx_hybrid. xrender is the default one.</p>
<p>•xrender backend performs all rendering operations with X Render extension. It is what xcompmgr uses, and is generally a safe fallback when you encounter rendering artifacts or instability.</p>

<p>•glx (OpenGL) backend performs all rendering operations with OpenGL. It is more friendly to some VSync methods, and has significantly superior performance on color inversion (--invert-color-include) or blur (--blur-background). It requires proper OpenGL 2.0 support from your driver and hardware. You may wish to look at the GLX performance optimization options below. --xrender-sync and --xrender-sync-fence might be needed on some systems to avoid delay in changes of screen contents.</p>

<p>•xr_glx_hybrid backend renders the updated screen contents with X Render and presents it on the screen with GLX. It attempts to address the rendering issues some users encountered with GLX backend and enables the better VSync of GLX backends. --vsync-use-glfinish might fix some rendering issues with this backend.</p> <p><b>--glx-no-stencil</b></p>
<p>GLX backend: Avoid using stencil buffer, useful if you don’t have a stencil buffer. Might cause incorrect opacity when rendering transparent content (but never practically happened) and may not work with <b>--blur-background</b>. My tests show a 15% performance boost. Recommended.</p>
<p><b>--glx-copy-from-front</b></p>
<p>GLX backend: Copy unmodified regions from front buffer instead of redrawing them all. My tests with nvidia-drivers show a 10% decrease in performance when the whole screen is modified, but a 20% increase when only 1/4 is. My tests on nouveau show terrible slowdown. Useful with --glx-swap-method, as well.</p>
<p><b>--glx-use-copysubbuffermesa</b></p>
<p>GLX backend: Use <i>MESA_copy_sub_buffer</i> to do partial screen update. My tests on nouveau shows a 200% performance boost when only 1/4 of the screen is updated. May break VSync and is not available on some drivers. Overrides <b>--glx-copy-from-front</b>.</p>
<p><b>--glx-no-rebind-pixmap</b></p>
<p>GLX backend: Avoid rebinding pixmap on window damage. Probably could improve performance on rapid window content changes, but is known to break things on some drivers (LLVMpipe, xf86-video-intel, etc.). Recommended if it works.</p>
<p><b>--glx-swap-method</b> undefined/exchange/copy/3/4/5/6/buffer-age</p>
<p>GLX backend: GLX buffer swap method we assume. Could be undefined (0), copy (1), exchange (2), 3-6, or buffer-age (-1). undefined is the slowest and the safest, and the default value. copy is fastest, but may fail on some drivers, 2-6 are gradually slower but safer (6 is still faster than 0). Usually, double buffer means 2, triple buffer means 3. buffer-age means auto-detect using <i>GLX_EXT_buffer_age</i>, supported by some drivers. Useless with <b>--glx-use-copysubbuffermesa</b>. Partially breaks --resize-damage. Defaults to undefined.</p>
<p><b>--glx-use-gpushader4</b></p>
<p>GLX backend: Use <i>GL_EXT_gpu_shader4</i> for some optimization on blur GLSL code. My tests on GTX 670 show no noticeable effect.</p>
<p><b>--xrender-sync</b></p>
<p>Attempt to synchronize client applications' draw calls with XSync(), used on GLX backend to ensure up-to-date window content is painted.</p>
<p><b>--xrender-sync-fence</b></p>
<p>Additionally use X Sync fence to sync clients' draw calls. Needed on nvidia-drivers with GLX backend for some users. May be disabled at compile time with NO_XSYNC=1.</p>
<p><b>--glx-fshader-win</b> <i>SHADER</i></p>
<p>GLX backend: Use specified GLSL fragment shader for rendering window contents. See compton-default-fshader-win.glsl and compton-fake-transparency-fshader-win.glsl in the source tree for examples.</p>
<p><b>--force-win-blend</b></p>
<p>Force all windows to be painted with blending. Useful if you have a <b>--glx-fshader-win</b> that could turn opaque pixels transparent.</p>
<p><b>--dbus</b></p>
<p>Enable remote control via D-Bus. See the <b>D-BUS API</b> section below for more details.</p>
<p><b>--benchmark</b> <i>CYCLES</i></p>
<p>Benchmark mode. Repeatedly paint until reaching the specified cycles.</p>
<p><b>--benchmark-wid</b> <i>WINDOW_ID</i></p>
<p>Specify window ID to repaint in benchmark mode. If omitted or is 0, the whole screen is repainted.</p> <h2>FORMAT OF CONDITIONS</h2>
<p>Some options accept a condition string to match certain windows. A condition string is formed by one or more conditions, joined by logical operators.</p>
<p>A condition with &quot;exists&quot; operator looks like this:</p>
 <pre>&lt;NEGATION&gt; &lt;TARGET&gt; &lt;CLIENT/FRAME&gt; [&lt;INDEX&gt;] : &lt;FORMAT&gt; &lt;TYPE&gt;</pre> <p>With equals operator it looks like:</p>
 <pre>&lt;NEGATION&gt; &lt;TARGET&gt; &lt;CLIENT/FRAME&gt; [&lt;INDEX&gt;] : &lt;FORMAT&gt; &lt;TYPE&gt; &lt;NEGATION&gt; &lt;OP QUALIFIER&gt; &lt;MATCH TYPE&gt; = &lt;PATTERN&gt;</pre> <p>With greater-than/less-than operators it looks like:</p>
 <pre>&lt;NEGATION&gt; &lt;TARGET&gt; &lt;CLIENT/FRAME&gt; [&lt;INDEX&gt;] : &lt;FORMAT&gt; &lt;TYPE&gt; &lt;NEGATION&gt; &lt;OPERATOR&gt; &lt;PATTERN&gt;</pre> <p><i>NEGATION</i> (optional) is one or more exclamation marks;</p>
<p><i>TARGET</i> is either a predefined target name, or the name of a window property to match. Supported predefined targets are id, x, y, x2 (x + widthb), y2, width, height, widthb (width + 2 * border_width), heightb, override_redirect, argb (whether the window has an ARGB visual), focused, wmwin (whether the window looks like a WM window, i.e. has no child window with WM_STATE and is not override-redirected), bounding_shaped, rounded_corners (requires <b>--detect-rounded-corners</b>), client (ID of client window), window_type (window type in string), leader (ID of window leader), name, class_g (= WM_CLASS[1]), class_i (= WM_CLASS[0]), and role.</p>
<p><i>CLIENT/FRAME</i> is a single @ if the window attribute should be be looked up on client window, nothing if on frame window;</p>
<p><i>INDEX</i> (optional) is the index number of the property to look up. For example, [2] means look at the third value in the property. Do not specify it for predefined targets.</p>
<p><i>FORMAT</i> (optional) specifies the format of the property, 8, 16, or 32. On absence we use format X reports. Do not specify it for predefined or string targets.</p>
<p><i>TYPE</i> is a single character representing the type of the property to match for: c for <i>CARDINAL</i>, a for <i>ATOM</i>, w for <i>WINDOW</i>, d for <i>DRAWABLE</i>, s for <i>STRING</i> (and any other string types, such as <i>UTF8_STRING</i>). Do not specify it for predefined targets.</p>
<p><i>OP QUALIFIER</i> (optional), applicable only for equals operator, could be ? (ignore-case).</p>
<p><i>MATCH TYPE</i> (optional), applicable only for equals operator, could be nothing (exact match), * (match anywhere), ^ (match from start), % (wildcard), or ~ (PCRE regular expression).</p>
<p><i>OPERATOR</i> is one of = (equals), &lt;, &gt;, &lt;=, =&gt;, or nothing (exists). Exists operator checks whether a property exists on a window (but for predefined targets, exists means != 0 then).</p>
<p><i>PATTERN</i> is either an integer or a string enclosed by single or double quotes. Python-3-style escape sequences and raw string are supported in the string format.</p>
<p>Supported logical operators are &amp;&amp; (and) and || (or). &amp;&amp; has higher precedence than ||, left-to-right associativity. Use parentheses to change precedence.</p>
<p>Examples:</p>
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
_NET_WM_WINDOW_TYPE@:a *= &quot;MENU&quot;
# If the window name contains &quot;Firefox&quot;, ignore case
name *?= &quot;Firefox&quot;
_NET_WM_NAME@:s *?= &quot;Firefox&quot;
# If the window name ends with &quot;Firefox&quot;
name %= &quot;*Firefox&quot;
name ~= &quot;Firefox$&quot;
# If the window has a property _COMPTON_SHADOW with value 0, type CARDINAL,
# format 32, value 0, on its frame window
_COMPTON_SHADOW:32c = 0
# If the third value of _NET_FRAME_EXTENTS is less than 20, or there's no
# _NET_FRAME_EXTENTS property on client window
_NET_FRAME_EXTENTS@[2]:32c &lt; 20 || !_NET_FRAME_EXTENTS@:32c
# The pattern here will be parsed as &quot;dd4&quot;
name = &quot;\x64\x64\o64&quot;
# The pattern here will be parsed as &quot;\x64\x64\x64&quot;
name = r&quot;\x64\x64\o64&quot;</pre> <h2>LEGACY FORMAT OF CONDITIONS</h2>
<p>This is the old condition format we once used. Support of this format might be removed in the future.</p>
 <pre>condition = TARGET:TYPE[FLAGS]:PATTERN</pre> <p><i>TARGET</i> is one of &quot;n&quot; (window name), &quot;i&quot; (window class instance), &quot;g&quot; (window general class), and &quot;r&quot; (window role).</p>
<p><i>TYPE</i> is one of &quot;e&quot; (exact match), &quot;a&quot; (match anywhere), &quot;s&quot; (match from start), &quot;w&quot; (wildcard), and &quot;p&quot; (PCRE regular expressions, if compiled with the support).</p>
<p><i>FLAGS</i> could be a series of flags. Currently the only defined flag is &quot;i&quot; (ignore case).</p>
<p><i>PATTERN</i> is the actual pattern string.</p> <h2>CONFIGURATION FILES</h2>
<p>compton could read from a configuration file if libconfig support is compiled in. If <b>--config</b> is not used, compton will seek for a configuration file in $XDG_CONFIG_HOME/compton.conf (~/.config/compton.conf, usually), then ~/.compton.conf, then compton.conf under $XDG_CONFIG_DIRS (often /etc/xdg/compton.conf).</p>
<p>compton uses general libconfig configuration file format. A sample configuration file is available as compton.sample.conf in the source tree. Most commandline switches each could be replaced with an option in configuration file, thus documented above. Window-type-specific settings are exposed only in configuration file and has the following format:</p>
 <pre>wintypes:
{
  WINDOW_TYPE = { fade = BOOL; shadow = BOOL; opacity = FLOAT; focus = BOOL; };
};</pre> <p><i>WINDOW_TYPE</i> is one of the 15 window types defined in EWMH standard: &quot;unknown&quot;, &quot;desktop&quot;, &quot;dock&quot;, &quot;toolbar&quot;, &quot;menu&quot;, &quot;utility&quot;, &quot;splash&quot;, &quot;dialog&quot;, &quot;normal&quot;, &quot;dropdown_menu&quot;, &quot;popup_menu&quot;, &quot;tooltip&quot;, &quot;notify&quot;, &quot;combo&quot;, and &quot;dnd&quot;. &quot;fade&quot; and &quot;shadow&quot; controls window-type-specific shadow and fade settings. &quot;opacity&quot; controls default opacity of the window type. &quot;focus&quot; controls whether the window of this type is to be always considered focused. (By default, all window types except &quot;normal&quot; and &quot;dialog&quot; has this on.)</p> <h2>SIGNALS</h2>
<p>•compton reinitializes itself upon receiving SIGUSR1.</p> <h2>D-BUS API</h2>
<p>It’s possible to control compton via D-Bus messages, by running compton with <b>--dbus</b> and send messages to com.github.chjj.compton.&lt;DISPLAY&gt;. &lt;DISPLAY&gt; is the display used by compton, with all non-alphanumeric characters transformed to underscores. For DISPLAY=:0.0 you should use com.github.chjj.compton._0_0, for example.</p>
<p>The D-Bus methods and signals are not yet stable, thus undocumented right now.</p> <h2>EXAMPLES</h2>
<p>•Disable configuration file parsing:</p> <pre>$ compton --config /dev/null</pre> 
<p>•Run compton with client-side shadow and fading, disable shadow on dock windows and drag-and-drop windows:</p> <pre>$ compton -cCGf</pre> 
<p>•Same thing as above, plus making inactive windows 80% transparent, making frame 80% transparent, don’t fade on window open/close, enable software optimization, and fork to background:</p> <pre>$ compton -bcCGf -i 0.8 -e 0.8 --no-fading-openclose --sw-opti</pre> 
<p>•Draw white shadows:</p> <pre>$ compton -c --shadow-red 1 --shadow-green 1 --shadow-blue 1</pre> 
<p>•Avoid drawing shadows on wbar window:</p> <pre>$ compton -c --shadow-exclude 'class_g = &quot;wbar&quot;'</pre> 
<p>•Enable OpenGL SGI_swap_control VSync with GLX backend:</p> <pre>$ compton --backend glx --vsync opengl-swc</pre> <h2>BUGS</h2>
<p>Please report any you find to https://github.com/chjj/compton .</p> <h2>AUTHORS</h2>
<p>xcompmgr, originally written by Keith Packard, with contributions from Matthew Allum, Eric Anholt, Dan Doel, Thomas Luebking, Matthew Hawn, Ely Levy, Phil Blundell, and Carl Worth. Compton by Christopher Jeffrey, based on Dana Jansens' original work, with contributions from Richard Grenville.</p> <h2>RESOURCES</h2>
<p>Homepage: https://github.com/chjj/compton</p> <h2>SEE ALSO</h2>
<p><b>xcompmgr</b>(1), <b><a href="/docs/linux/man/1-compton-trans/">compton-trans</a></b>(1)</p>
