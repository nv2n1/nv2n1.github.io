---
title: "labwc-config(5)"
name: "labwc-config"
section: "5"
letter: "l"
url: "/docs/linux/man/5-labwc-config/"
description: "labwc – configuration files"
---

<p>labwc – configuration files</p> <h2>DESCRIPTION</h2>
<p>Labwc uses openbox-3.6 specification for configuration and theming, but does not support all options. The following files form the basis of the labwc configuration: rc.xml, menu.xml, autostart, shutdown, environment and xinitrc.</p>
<p>No configuration files are needed to start and run labwc.</p>
<p>In accordance with XDG Base Directory Specification, configuration files are searched for in the following order:</p>

<ul> <li>${XDG_CONFIG_HOME:-$HOME/.config}/labwc</li> <li>${XDG_CONFIG_DIRS:-/etc/xdg}/labwc</li>
</ul>
<p>When $XDG_CONFIG_HOME is defined, it replaces (rather than augments) $HOME/.config. The same is the case for $XDG_CONFIG_DIRS and /etc/xdg.</p>
<p>The XDG Base Directory Specification does not specify whether or not programs should (a) allow the first-identified configuration file to supersede any others, or (b) define rules for merging the information from more than one file.</p>
<p>By default, labwc uses option (a), reading only the first file identified. With the --merge-config option, the search order is reversed, but every configuration file encountered is processed in turn. Thus, user-specific files will augment system-wide configurations, with conflicts favoring the user-specific alternative.</p>
<p>The configuration directory location can be overridden with the -C command line option.</p>
<p>All configuration and theme files except autostart and shutdown are re-loaded on receiving signal SIGHUP.</p>
<p>Environment variables may be set within <b>environment</b> files, wherein each line defines shell variables in the format <b>variable=value</b>. It is recommended to specify keyboard layout settings and cursor size/theme here; see environment variable section below for details. Within an XDG Base Directory, a file named &quot;environment&quot; will be parsed first, followed by any file matching the glob &quot;environment.d/*.env&quot;. Files within the environment.d directory are parsed in alphabetical order. Unless the --merge-config option is specified, labwc will consider a particular XDG Base Directory to have provided an environment file if that directory contains either the &quot;environment&quot; file or at least one &quot;environment.d/*.env&quot; file.</p>
<p>Note: environment files are treated differently by Openbox, which will simply source the file as a valid shell script before running the window manager. Files are instead parsed directly by labwc so that environment variables can be re-loaded on --reconfigure.</p>
<p>Any environment variables referenced as $VARIABLE or ${VARIABLE} will be substituted and the tilde (~) will be expanded as the user's home directory.</p>
<p>Any line beginning with the character '#' in an environment file will be treated as a comment. Trailing comments are not supported.</p>
<p>Please note that as labwc reloads the environment file(s) on reconfigure, recursive/circular assignments (for example FOO=$FOO:bar) should not be made.</p>
<p>The <b>autostart</b> file is executed as a shell script after labwc has read its configuration and set variables defined in the environment file. Additionally, the environment variables WAYLAND_DISPLAY and (when labwc is built with Xwayland support) DISPLAY will be defined. This is the place for executing clients for handling background images, panels and other tasks that should run automatically when labwc launches.</p>
<p>The <b>shutdown</b> file is executed as a shell script when labwc is preparing to terminate itself. All environment variables, including WAYLAND_DISPLAY and DISPLAY, will be available to the script. However, because the script runs asynchronously with other termination tasks, the shutdown file should not assume that the display will be usable. This file is useful to perform any custom operations necessary to finalize a labwc session.</p>
<p>The <b>menu.xml</b> file defines the context/root-menus and is described in labwc-menu(5).</p>
<p>There is a small &lt;theme&gt; section in rc.xml, for example to set rounded corners, but the remainder of the theme specification and associated files are described in labwc-theme(5).</p>
<p><b>rc.xml</b> is the main configuration file and all its options are described in detail below.</p>
<p>The <b>xinitrc</b> file is executed as a shell script whenever labwc launches the Xwayland X11 server. This may happen multiple times throughout the session if Xwayland is not configured to persist when no X11 clients are connected.</p> <h2>CONFIGURATION</h2>
<p>This section describes <b>rc.xml</b> configuration options.</p> <h3>SYNTAX</h3>
<p>Configuration must be wrapped in a &lt;labwc_config&gt; root-element like this:</p>
 <pre>&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;labwc_config&gt;
&lt;!-- settings --&gt;
&lt;/labwc_config&gt;</pre> <p><b>labwc</b> parses XML in an element/attribute agnostic way. This is a design decision to increase config file flexibility and keep code simple. In practical terms, this means that `&lt;a&gt;&lt;b&gt;c&lt;/b&gt;&lt;/a&gt;` is usually equivalent to `&lt;a b=&quot;c&quot; /&gt;`. However, there are some caveats:</p>

<p>1. In menu.xml, the attributes <b>id</b>, <b>label</b> and <b>execute</b> must be expressed as attributes rather than as separate child elements.</p><p>2. Ordering of attributes can sometimes be significant. For example, when setting fonts via attributes rather than children,</p>

<p><b>&lt;font place=&quot;ActiveWindow&quot; name=&quot;...&quot; size=&quot;...&quot; /&gt;</b></p>
<p>will set a font for active window titles, while</p>

<p><b>&lt;font name=&quot;...&quot; size=&quot;...&quot; place=&quot;ActiveWindow&quot; /&gt;</b></p>
<p>will set a font as if <b>place</b> were unspecified, because <b>name</b> and <b>size</b> will be processed before <b>place</b>.</p> <p>In general, it is recommended that attributes not be used to collapse more than one level of the configuration hierarchy.</p>
<p>The following three are therefore treated the same:</p>
 <pre>&lt;action&gt;
  &lt;name&gt;Execute&lt;/name&gt;
  &lt;command&gt;foot&lt;/command&gt;
&lt;/action&gt;</pre>  <pre>&lt;action name=&quot;Execute&quot;&gt;
  &lt;command&gt;foot&lt;/command&gt;
&lt;/action&gt;</pre>  <pre>&lt;action name=&quot;Execute&quot; command=&quot;foot&quot; /&gt;</pre> <p>The benefit of the final one is brevity whereas the advantage of the first two is that you can add ' and &quot; within the `&lt;command&gt;` block, for example:</p>
 <pre>&lt;command&gt;sh -c 'grim -g &quot;`slurp`&quot;'&lt;/command&gt;</pre> <p>Elements at the same level can have the same name whereas attributes cannot. Therefore, where multiple objects of the same kind are required (for example <b>&lt;action&gt;</b> and <b>&lt;keybind&gt;</b>) the top-node of the object has to be an element.</p> <h3>BOOLEANS</h3>
<p>Note that in this manual, Boolean values are listed as [yes|no] for simplicity, but it's also possible to use [true|false] and/or [on|off]; this is for compatibility with Openbox.</p> <h3>CORE</h3> <pre>&lt;core&gt;
  &lt;decoration&gt;server&lt;/decoration&gt;
  &lt;gap&gt;0&lt;/gap&gt;
  &lt;adaptiveSync&gt;no&lt;/adaptiveSync&gt;
  &lt;allowTearing&gt;no&lt;/allowTearing&gt;
  &lt;autoEnableOutputs&gt;yes&lt;/autoEnableOutputs&gt;
  &lt;hdr&gt;no&lt;/hdr&gt;
  &lt;reuseOutputMode&gt;no&lt;/reuseOutputMode&gt;
  &lt;xwaylandPersistence&gt;no&lt;/xwaylandPersistence&gt;
  &lt;primarySelection&gt;yes&lt;/primarySelection&gt;
  &lt;promptCommand&gt;[see details below]&lt;/promptCommand&gt;
&lt;/core&gt;</pre> <p><b>&lt;core&gt;&lt;decoration&gt;</b> [server|client]</p>
<p>Specify server or client side decorations for xdg-shell windows. Note that it is not always possible to turn off client side decorations. Default is server.</p>
<p><b>&lt;core&gt;&lt;gap&gt;</b></p>
<p>The distance in pixels between windows and output edges when using movement actions, for example MoveToEdge. Default is 0.</p>
<p><b>&lt;core&gt;&lt;adaptiveSync&gt;</b> [yes|no|fullscreen]</p>
<p>Enable adaptive sync. Default is no.</p><p><b>fullscreen</b> enables adaptive sync whenever a window is in fullscreen mode.</p> <p><b>&lt;core&gt;&lt;allowTearing&gt;</b> [yes|no|fullscreen|fullscreenForced]</p>
<p>Allow tearing to reduce input lag. Default is no.</p><p><b>yes</b> allows tearing if requested by the active window.</p>
<p><b>fullscreen</b> allows tearing if requested by the active window, but only when the window is in fullscreen mode.</p>
<p><b>fullscreenForced</b> enables tearing whenever the active window is in fullscreen mode, whether or not the application has requested tearing.</p>
<p>Use the <b>ToggleTearing</b> action for forcefully enable tearing.</p>
<p>Note: Enabling this option with atomic mode setting is experimental. If you experience undesirable side effects when tearing is allowed, consider setting the environment variable WLR_DRM_NO_ATOMIC=1 when launching labwc.</p> <p><b>&lt;core&gt;&lt;autoEnableOutputs&gt;</b> [yes|no]</p>
<p>Automatically enable outputs at startup and when new outputs are connected. This option applies only to drm outputs. Default is yes.</p><p>Caution: Disabling this option will make the labwc session unusable unless an external tool such as `wlr-randr` or `kanshi` is used to manage outputs.</p>
<p>The reason for the existence of this option is that after losing signal from the PC (e.g. by `wlopm -off`), some monitors do an input detection that makes it appear (from the PC side) to disconnect and reconnect a few seconds later, causing the monitor to turn back on again (as labwc auto-enables newly connected outputs by default).</p>
<p>An example usage pattern to avoid the above behavior looks as follows:</p>
<ul> <li>Set <b>&lt;core&gt;&lt;autoEnableOutputs&gt;</b> to <b>no</b></li> <li>Run kanshi (e.g. from autostart) and rely on it to enable new outputs</li> <li>Have swayidle kill and restart kanshi when entering powersave as follows:</li>
</ul>
 <pre>swayidle -w timeout 600 \
    'pkill kanshi ; wlopm --off *' resume 'kanshi &amp; wlopm --on *'</pre> <p><b>&lt;core&gt;&lt;hdr&gt;</b> [yes|no]</p>
<p>Automatically enable HDR support on outputs when configuring them, where supported by the particular output device and display. Default is no. Additionally requires the Vulkan backend. Can be set via `WLR_RENDERER=vulkan` in `~/.config/labwc/environment`.</p>
<p><b>&lt;core&gt;&lt;reuseOutputMode&gt;</b> [yes|no]</p>
<p>Try to re-use the existing output mode (resolution / refresh rate). This may prevent unnecessary screenblank delays when starting labwc (also known as flicker free boot). If the existing output mode can not be used with labwc the preferred mode of the monitor is used instead. Default is no.</p>
<p><b>&lt;core&gt;&lt;xwaylandPersistence&gt;</b> [yes|no]</p>
<p>Keep XWayland alive even when no clients are connected, rather than using a &quot;lazy&quot; policy that allows the server to launch on demand and die when it is no longer needed. Default is no.</p><p>Note: changing this setting requires a restart of labwc.</p> <p><b>&lt;core&gt;&lt;primarySelection&gt;</b> [yes|no]</p>
<p>Enable or disable the primary selection clipboard. May only be configured at launch. This enables autoscroll (middle-click to scroll up/down) in Chromium and electron based clients without inadvertently pasting the primary clipboard. Default is yes.</p>
<p><b>&lt;core&gt;&lt;promptCommand&gt;</b></p>
<p>Set command to be invoked for an action prompt (<b>&lt;action&gt;&lt;prompt&gt;</b>)</p><p>The following conversion specifiers are supported:</p>
<ul> <li><b>%m</b>: the <b>&lt;prompt&gt;</b> message option</li> <li><b>%n</b>: &quot;No&quot; (in local language if translation is available)</li> <li><b>%y</b>: &quot;Yes&quot; (in local language if translation is available)</li> <li><b>%b</b>: osd.bg.color</li> <li><b>%t</b>: osd.label.text.color</li>
</ul>
<p>The default prompt command is:</p>
 <pre>labnag \
	--message '%m' \
	--button-dismiss '%n' \
	--button-dismiss '%y' \
	--background-color '%b' \
	--text-color '%t' \
	--button-border-color '%t' \
	--border-bottom-color '%t' \
	--button-background-color '%b' \
	--button-text-color '%t' \
	--border-bottom-size 1 \
	--button-border-size 3 \
	--keyboard-focus on-demand \
	--layer overlay \
	--timeout 0</pre> <p>Example 1: The prompt can be configured to use a different dialog client</p>
 <pre>&lt;core&gt;
  &lt;promptCommand&gt;zenity --question --text=&quot;%m&quot;&lt;/promptCommand&gt;
&lt;/core&gt;</pre> <p>Example 2: A more complex zenity command could be used:</p>
 <pre>zenity \
	--question \
	--title=&quot;&quot; \
	--text=&quot;%m&quot; \
	--ok-label=&quot;%y&quot; \
	--cancel-label=&quot;%n&quot;</pre> <h3>PLACEMENT</h3> <pre>&lt;placement&gt;
  &lt;policy&gt;cascade&lt;/policy&gt;
  &lt;cascadeOffset x=&quot;40&quot; y=&quot;30&quot; /&gt;
&lt;/placement&gt;</pre> <p><b>&lt;placement&gt;&lt;policy&gt;</b> [center|automatic|cursor|cascade]</p>
<p>Specify a placement policy for new windows. The &quot;center&quot; policy will always place windows at the center of the active output. The &quot;automatic&quot; policy will try to place new windows in such a way that they will have minimal overlap with existing windows. The &quot;cursor&quot; policy will center new windows under the cursor. The &quot;cascade&quot; policy will try to place new windows at the center of the active output, but possibly shifts its position to bottom-right not to cover existing windows. Default is &quot;cascade&quot;.</p>
<p><b>&lt;placement&gt;&lt;cascadeOffset&gt;&lt;x&gt;</b> <br/> <b>&lt;placement&gt;&lt;cascadeOffset&gt;&lt;y&gt;</b></p>
<p>Specify the offset by which a new window can be shifted from an existing window when &lt;placement&gt;&lt;policy&gt; is &quot;cascade&quot;. These values must be positive. Default is the height of titlebar (the sum of <b>titlebar.height</b> and <b>border.width</b> from theme) plus 5 for both <b>x</b> and <b>y</b>.</p> <h3>WINDOW SWITCHER</h3> <pre>&lt;windowSwitcher preview=&quot;yes&quot; outlines=&quot;yes&quot;&gt;
  &lt;osd show=&quot;yes&quot; style=&quot;classic&quot; output=&quot;all&quot; thumbnailLabelFormat=&quot;%T&quot; /&gt;
  &lt;fields&gt;
    &lt;field content=&quot;icon&quot; width=&quot;5%&quot; /&gt;
    &lt;field content=&quot;desktop_entry_name&quot; width=&quot;30%&quot; /&gt;
    &lt;field content=&quot;title&quot; width=&quot;65%&quot; /&gt;
  &lt;/fields&gt;
&lt;/windowSwitcher&gt;</pre> <p><b>&lt;windowSwitcher preview=&quot;&quot; outlines=&quot;&quot; unshade=&quot;&quot; order=&quot;&quot;&gt;</b></p>
<p><b>preview</b> [yes|no] Preview the contents of the selected window when switching between windows. Default is yes.</p><p><b>outlines</b> [yes|no] Draw an outline around the selected window when switching between windows. Default is yes.</p>
<p><b>unshade</b> [yes|no] Temporarily unshade windows when switching between them and permanently unshade on the final selection. Default is yes.</p>
<p><b>order</b> [focus|age] The order in which windows are cycled. <b>focus</b> cycles by recent focus history, starting with the previously focused window. <b>age</b> cycles by creation/open order, a stable taskbar-style ordering that doesn’t change on focus. Default is <b>focus</b>.</p> <p><b>&lt;windowSwitcher&gt;&lt;osd show=&quot;&quot; style=&quot;&quot; output=&quot;&quot; thumbnailLabelFormat=&quot;&quot; /&gt;</b></p>
<p><b>show</b> [yes|no] Draw the OnScreenDisplay when switching between windows. Default is yes.</p><p><b>style</b> [classic|thumbnail] Configures the style of the OSD. &quot;classic&quot; displays window information like icons and titles in a vertical list. &quot;thumbnail&quot; shows window thumbnail, icon and title in grids.</p>
<p><b>output</b> [all|focused|cursor] Configures which monitor(s) show the OSD. &quot;all&quot; displays the OSD on all monitors. &quot;focused&quot; displays the OSD on the monitor with keyboard focus. &quot;cursor&quot; displays the OSD on the monitor containing the mouse pointer. Default is &quot;all&quot;.</p>
<p><b>thumbnailLabelFormat</b> Format to be used for the thumbnail label according to <b>custom</b> field below, only applied when using <b>&lt;osd style=&quot;thumbnail&quot; /&gt;</b>. Default is &quot;%T&quot;.</p> <p><b>&lt;windowSwitcher&gt;&lt;fields&gt;&lt;field content=&quot;&quot; width=&quot;%&quot;&gt;</b></p>
<p>Define window switcher fields when using <b>&lt;osd style=&quot;classic&quot; /&gt;</b>.</p><p><b>content</b> defines what the field shows and can be any of:</p>

<dl> 
<dt>•</dt> 
<dd><b>type</b> Show window type (&quot;xdg-shell&quot; or &quot;xwayland&quot;)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>identifier</b> Show identifier (app_id for native Wayland windows and WM_CLASS for XWayland clients)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>trimmed_identifier</b> Show trimmed identifier. Trimming removes the first two nodes of 'org.' strings.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>icon</b> Show application icon</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>desktop_entry_name</b> Show application name from freedesktop.org desktop entry/file. Falls back to trimmed identifier (trimmed_identifier).</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>title</b> Show window title</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>workspace</b> Show workspace name</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>state</b> Show window state, M/m/F (max/min/full)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>type_short</b> Show window type (&quot;W&quot; or &quot;X&quot;)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>output</b> Show output id</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>custom</b> A printf style config that can replace all the above fields are:</dd>
</dl> <ul> <li>'B' - shell type, values [xwayland|xdg-shell]</li> <li>'b' - shell type (short form), values [X|W]</li> <li>'S' - state of window, values [m|s|M|F] (4 spaces allocated) <br/> (minimized, shaded, maximized, fullscreen)</li> <li>'s' - state of window (short form), values [m|s|M|F] (1 space)</li> <li>'I' - wm-class/app-id</li> <li>'i' - wm-class/app-id trimmed, remove &quot;org.&quot; if available</li> <li>'n' - desktop entry/file application name, falls back to <br/> wm-class/app-id trimmed</li> <li>'W' - workspace name</li> <li>'w' - workspace name (if more than 1 ws configured)</li> <li>'O' - output name</li> <li>'o' - output name (show if more than 1 monitor active)</li> <li>'T' - title of window</li> <li>'t' - title of window (if different than wm-class/app-id)</li>
</ul>
<p>Recommend using with a monospace font, to keep alignment.</p><dl> 
<dt>•</dt> 
<dd><b>custom - subset of printf options allowed -- man 3 printf</b></dd>
</dl> <ul> <li>random text may be inserted</li> <li>field length, example &quot;%10&quot; use 10 spaces, even if text uses less</li> <li>left justify text, example &quot;%-&quot;</li> <li>right justify text, example &quot;%&quot; instead of &quot;%-&quot;</li> <li>example, %-10 would left justify and make room for 10 characters</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Only one custom format allowed now. Future enhancements may allow more than one.</dd>
</dl>
<p><b>width</b> defines the width of the field expressed as a percentage of the overall window switcher width. The &quot;%&quot; character is required.</p> <h3>RESISTANCE</h3>
<p><b>&lt;resistance&gt;&lt;screenEdgeStrength&gt;</b> <br/> <b>&lt;resistance&gt;&lt;windowEdgeStrength&gt;</b></p>
<p>Resist interactive moves and resizes of a window across screen edges or the edges of any other window, respectively.</p><p>When an edge strength is positive, it indicates a distance, in pixels, that the cursor must move past any relevant encountered edge before an interactive move or resize operation will continue across that edge.</p>
<p>When the strength is negative, any interactive move or resize operation that brings the cursor within the absolute value of the specified distance, in pixels, from any relevant edge will snap the operation to that edge. Thus, as a move or resize approaches an edge, it will &quot;attract&quot; the cursor to that edge within the specified distance. As the move or resize continues past the edge, it will provide resistance until the cursor has moved beyond the distance.</p>
<p>A strength of zero disables the corresponding resistance effect.</p>
<p>The default value for both parameters is 20 pixels.</p> <p><b>&lt;resistance&gt;&lt;unSnapThreshold&gt;</b></p>
<p>Sets the movement of cursor in pixel required for a tiled or maximized window to be moved with an interactive move. Default is 20.</p>
<p><b>&lt;resistance&gt;&lt;unMaximizeThreshold&gt;</b></p>
<p>Sets the one-dimensional movement of cursor in pixel required for a <b>vertically or horizontally</b> maximized window to be moved with an interactive move. Default is 150.</p> <h3>FOCUS</h3>
<p><b>&lt;focus&gt;&lt;followMouse&gt;</b> [yes|no]</p>
<p>Make focus follow mouse, i.e. focus is given to window under mouse cursor. Default is no.</p>
<p><b>&lt;focus&gt;&lt;followMouseRequiresMovement&gt;</b> [yes|no]</p>
<p>Requires cursor movement if followMouse is enabled. It is the same as the &quot;underMouse&quot; setting in Openbox. If set to &quot;no&quot;, labwc will additionally focus the window under the cursor in all situations which change the position of a window (e.g. switching workspaces, opening/closing windows). Focusing a different window via A-Tab is still possible, even with this setting set to &quot;no&quot;. Default is yes.</p>
<p><b>&lt;focus&gt;&lt;raiseOnFocus&gt;</b> [yes|no]</p>
<p>Raise window to top when focused. Default is no.</p>
<p><b>&lt;focus&gt;&lt;raiseOnFocusDelay&gt;</b> [milliseconds]</p>
<p>When raiseOnFocus is enabled, delay the actual raise by this many milliseconds. Default is 0 (raise immediately). A subsequent focus change before the timer elapses restarts or cancels the pending raise. Useful together with followMouse to avoid brief passes of the cursor stacking up z-order changes.</p> <h3>WINDOW SNAPPING</h3>
<p>Windows may be &quot;snapped&quot; to an edge or user-defined region of an output when activated with SnapToEdge actions or, optionally, by dragging windows to the edges of an output. Edge snapping causes a window to occupy half of its output, extending outward from the snapped edge.</p>
<p><b>&lt;snapping&gt;&lt;range&gt;&lt;inner&gt;</b> <br/> <b>&lt;snapping&gt;&lt;range&gt;&lt;outer&gt;</b> <br/> <b>&lt;snapping&gt;&lt;cornerRange&gt;</b></p>
<p>If an interactive move ends with the cursor within <b>inner</b> or <b>outer</b> pixels of an output edge, the window is snapped to the edge. <b>inner</b> edges are edges with an adjacent output and <b>outer</b> edges are edges without an adjacent output. If it's also within <b>&lt;cornerRange&gt;</b> pixels of an output corner, the window is snapped to the corner instead. If <b>inner</b> and <b>outer</b> is 0, snapping is disabled. Default is 10 for <b>&lt;range&gt;&lt;inner&gt;</b> and <b>&lt;range&gt;&lt;outer&gt;</b>, and 50 for <b>&lt;cornerRange&gt;</b>.</p>
<p><b>&lt;snapping&gt;&lt;overlay&gt;&lt;enabled&gt;</b> [yes|no]</p>
<p>Show an overlay when snapping a window to an output edge. Default is yes.</p>
<p><b>&lt;snapping&gt;&lt;overlay&gt;&lt;delay&gt;&lt;inner&gt;</b> <br/> <b>&lt;snapping&gt;&lt;overlay&gt;&lt;delay&gt;&lt;outer&gt;</b></p>
<p>Sets the delay to show an overlay when snapping a window to each type of edge. Defaults are 500 ms. <b>inner</b> edges are edges with an adjacent output and <b>outer</b> edges are edges without an adjacent output.</p>
<p><b>&lt;snapping&gt;&lt;topMaximize&gt;</b> [yes|no]</p>
<p>If <b>yes</b>, an interactive move that snaps a window to the top edge will maximize the window. If <b>no</b>, snapping will behave as it does with other edges, causing the window to occupy the top half of an output. Default is yes.</p>
<p><b>&lt;snapping&gt;&lt;notifyClient&gt;</b> [always|region|edge|never]</p>
<p>Snapping windows can trigger corresponding tiling events for native Wayland clients. Clients may use these events to alter their rendering based on knowledge that some edges of the window are confined to edges of a snapping region or output. For example, rounded corners may become square when tiled, or media players may letter-box or pillar-box video rather than imposing rigid aspect ratios on windows that will violate the constraints of window snapping.</p>
<dl> 
<dt>•</dt> 
<dd>When <b>always</b> is specified, any window that is snapped to either an output edge or a user-defined region will receive a tiling event.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>When <b>region</b> is specified, only windows snapped to a user-defined region will receive an event.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>When <b>edge</b> is specified, only windows snapped to an output edge will receive an event.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>When <b>never</b> is specified, tiling events will never be triggered.</dd>
</dl>
<p>The default is &quot;always&quot;.</p> <h3>REGIONS</h3>
<p><b>&lt;regions&gt;&lt;region name=&quot;snap-1&quot; x=&quot;10%&quot; y=&quot;10%&quot; width=&quot;80%&quot; height=&quot;80%&quot;&gt;</b></p>
<p>Define snap regions. The regions are calculated based on the usable area of each output. Usable area in this context means space not exclusively used by layershell clients like panels. The &quot;%&quot; character is required. Windows can either be snapped to regions by keeping a keyboard modifier pressed while moving a window (Ctrl, Alt, Shift, Logo) or by using the SnapToRegion action. By default there are no regions defined.</p> <h3>WORKSPACES</h3>
<p><b>&lt;desktops number=&quot;&quot;&gt;&lt;names&gt;&lt;name&gt;</b></p>
<p>Define workspaces. A workspace covers all outputs. Workspaces can be switched to with GoToDesktop and windows can be moved with SendToDesktop. See labwc-actions(5) for more information about their arguments.</p><p>The number attribute defines the minimum number of workspaces. Default is 1. The number attribute is optional. If the number attribute is specified, names.name is not required.</p> <p><b>&lt;desktops&gt;&lt;initial&gt;</b></p>
<p>Define the initial starting workspace. This must match one of the names defined in &lt;names&gt; or must be an index equal to or lower than &lt;number&gt;. If not set, the first workspace is used.</p>
<p><b>&lt;desktops&gt;&lt;popupTime&gt;</b></p>
<p>Define the timeout after which to hide the workspace OSD. A setting of 0 disables the OSD. Default is 1000 ms.</p>
<p><b>&lt;desktops&gt;&lt;prefix&gt;</b></p>
<p>Set the prefix to use when using &quot;number&quot; above. Default is &quot;Workspace&quot;.</p> <h3>THEME</h3>
<p><b>&lt;theme&gt;&lt;name&gt;</b></p>
<p>The name of the Openbox theme to use. It is not set by default.</p>
<p><b>&lt;theme&gt;&lt;icon&gt;</b></p>
<p>The name of the icon theme to use. Inherits <b>&lt;theme&gt;&lt;name&gt;</b> if not set.</p>
<p><b>&lt;theme&gt;&lt;fallbackAppIcon&gt;</b></p>
<p>The name of the icon to use as a fallback when the application icon (e.g. window icon in the titlebar) is not available. The name follows the ones specified in &quot;Icon=&quot; entries in desktop files. Default is 'labwc'.</p>
<p><b>&lt;theme&gt;&lt;titlebar&gt;&lt;layout&gt;</b></p>
<p>Selection and order of buttons in a window's titlebar. The following identifiers can be used, each only once:</p><ul> <li>'icon': window icon</li> <li>'menu': window menu</li> <li>'iconify': iconify</li> <li>'max': maximize toggle</li> <li>'close': close</li> <li>'shade': shade toggle</li> <li>'desk': all-desktops toggle</li>
</ul>
<p>A colon deliminator is used to separate buttons on the left and right, whereas commas are used to separate items within a section. It is mandatory to use one colon.</p>
<p>Default: icon:iconify,max,close</p> <p><b>&lt;theme&gt;&lt;titlebar&gt;&lt;showTitle&gt;</b> [yes|no]</p>
<p>Show the window title in the titlebar. Default is yes.</p>
<p><b>&lt;theme&gt;&lt;cornerRadius&gt;</b></p>
<p>The radius of server side decoration top corners. Default is 8.</p>
<p><b>&lt;theme&gt;&lt;keepBorder&gt;</b> [yes|no]</p>
<p>Even when disabling server side decorations via ToggleDecorations, keep a small border (and resize area) around the window. Default is yes.</p>
<p><b>&lt;theme&gt;&lt;maximizedDecoration&gt;</b> [titlebar|none]</p>
<p>Specify how server side decorations are shown for maximized windows. <b>titlebar</b> shows titlebar above a maximized window. <b>none</b> shows no server side decorations around a maximized window. Default is titlebar.</p>
<p><b>&lt;theme&gt;&lt;dropShadows&gt;</b> [yes|no]</p>
<p>Should drop-shadows be rendered behind windows. Default is no.</p>
<p><b>&lt;theme&gt;&lt;dropShadowsOnTiled&gt;</b> [yes|no]</p>
<p>Should drop-shadows be rendered behind tiled windows. This won't take effect if &lt;core&gt;&lt;gap&gt; is smaller than window.active.shadow.size in theme.</p><p>Default is no.</p> <p><b>&lt;theme&gt;&lt;font place=&quot;&quot;&gt;</b></p>
<p>The font to use for a specific element of a window, menu or OSD. Places can be any of:</p><ul> <li>ActiveWindow - titlebar of active window</li> <li>InactiveWindow - titlebar of all windows that aren't focused by the cursor</li> <li>MenuHeader - menu title</li> <li>MenuItem - menu item (currently only root menu)</li> <li>OnScreenDisplay - items in the on screen display</li>
</ul><p>If no place attribute is provided, the setting will be applied to all</p><p>places.</p>
<p><b>&lt;theme&gt;&lt;font place=&quot;&quot;&gt;&lt;name&gt;</b></p>
<p>Describes font name. Default is sans.</p>
<p><b>&lt;theme&gt;&lt;font place=&quot;&quot;&gt;&lt;size&gt;</b></p>
<p>Font size in pixels. Default is 10.</p>
<p><b>&lt;theme&gt;&lt;font place=&quot;&quot;&gt;&lt;slant&gt;</b></p>
<p>Font slant (normal, oblique or italic). Default is normal.</p>
<p><b>&lt;theme&gt;&lt;font place=&quot;&quot;&gt;&lt;weight&gt;</b></p>
<p>Font weight (normal, thin, ultralight, light, semilight, book, medium, semibold, bold, ultrabold, heavy, ultraheavy). Default is normal.</p> <h3>MARGIN</h3>
<p><b>&lt;margin top=&quot;&quot; bottom=&quot;&quot; left=&quot;&quot; right=&quot;&quot; output=&quot;&quot; /&gt;</b></p>
<p>Specify the number of pixels to reserve at the edges of an output (typically a display/screen/monitor). New, maximized and tiled windows will not be placed in these areas. The use-case for <b>&lt;margin&gt;</b> is as a workaround for clients such as panels that do NOT support the wlr-layer-shell protocol.</p><p><b>output</b> is optional; if this attribute is not provided (rather than leaving it an empty string) the margin will be applied to all outputs.</p> <h3>RESIZE</h3>
<p><b>&lt;resize&gt;&lt;popupShow&gt;</b> [Never|Always|Nonpixel]</p>
<p>Show a small indicator on top of the window when resizing or moving. When the application sets size-hints (usually X11 terminal emulators), the indicator will show the dimensions divided by size hints instead. In the case of terminal emulators this usually means columns x rows.</p><p>The different values mean:</p>
<ul> <li><b>Never</b> Do not render the indicator</li> <li><b>Always</b> Render the indicator while moving and resizing windows</li> <li><b>Nonpixel</b> Only render the indicator during resize for windows using size-hints</li>
</ul>
<p>Default is Never.</p> <p><b>&lt;resize&gt;&lt;drawContents&gt;</b> [yes|no]</p>
<p>Let the application redraw its contents while resizing. If disabled, an outlined rectangle is shown to indicate the geometry of resized window. Default is yes.</p>
<p><b>&lt;resize&gt;&lt;cornerRange&gt;</b></p>
<p>The size of corner regions to which the 'TLCorner', 'TRCorner', 'BLCorner' and 'RLCorner' mousebind contexts apply, as well as the size of the border region for which mouse resizing will apply both horizontally and vertically rather than one or the other. Default is half the titlebar height.</p>
<p><b>&lt;resize&gt;&lt;minimumArea&gt;</b></p>
<p>Treat borders of server-side decorations as if they were at least the indicated thickness, regardless of their visual size. Borders visually narrower than the minimum effective thickness will be augmented with invisible zones just beyond the window that serve as click targets for mouse actions. Default is 8.</p> <h2>INPUT CONFIGURATION</h2>
<p>This section describes configuration of input devices including:</p>

<ul> <li>Keyboards</li> <li>Mice</li> <li>Touchpads (sometimes referred to as laptop trackpads)</li> <li>Touchscreens</li> <li>Tablets</li> <li>Tablet tools (like stylus pens)</li>
</ul>
<p>It aims to clarify related terminology and separation of concerns.</p>
<p>Keyboards are configured in the <b>&lt;keyboard&gt;</b> section below and are simple in this regard.</p>
<p>Touchpads and mice are harder. They are both considered to be <b>pointer</b> devices by the compositor, and can be configured in the <b>&lt;mouse&gt;</b> and <b>&lt;libinput&gt;</b> sections. Any setting that is supported by libinput is configured in the <b>&lt;libinput&gt;</b> section, and anything else is in <b>&lt;mouse&gt;</b>. Touchpad devices can generate gesture events, like swipe and pinch. There are some related settings (e.g. <b>threeFingerDrag</b> and <b>twoFingerScroll</b>) in the <b>&lt;libinput&gt;</b> section.</p>
<p>In the Wayland Compositor domain, events associated with touchscreens are sometimes simply referred to as <b>touch</b> events. Touchscreens can be configured in both the <b>&lt;touch&gt;</b> and <b>&lt;libinput&gt;</b> sections. Note that touchscreen gestures are not interpreted by libinput, nor labwc. Any touch point is passed to the client (application) for any interpretation of gestures.</p>
<p>Tablets are considered special by libinput although in the eyes of the Wayland protocol they are merely a <b>touch</b> capability. Tablets and associated tablet tools are configured in the <b>&lt;tablet&gt;</b>, <b>&lt;tablettool&gt;</b> and <b>&lt;libinput&gt;</b> sections. Note that the term <b>tablet</b> in libinput (and labwc) refers to graphics tablets only (e.g. Wacom Intuos), not to tablet devices like the Apple iPad.</p>
<p>References:</p>
<ul> <li>https://wayland.freedesktop.org/libinput/doc/latest/tablet-support.html</li> <li>https://wayland.freedesktop.org/libinput/doc/latest/gestures.html</li>
</ul> <h3>KEYBOARD</h3>
<p><b>&lt;keyboard&gt;&lt;numlock&gt;</b> [on|off]</p>
<p>When recognizing a new keyboard enable or disable Num Lock. Default is unset.</p>
<p><b>&lt;keyboard layoutScope=&quot;&quot;&gt;</b> [global|window]</p>
<p>Stores the keyboard layout either globally or per window and restores it when switching back to the window. Default is global.</p>
<p><b>&lt;keyboard&gt;&lt;keybind key=&quot;&quot; layoutDependent=&quot;&quot; onRelease=&quot;&quot; allowWhenLocked=&quot;&quot;</b> <b>overrideInhibition=&quot;&quot;&gt;</b></p>
<p>Define a <b>key</b> binding in the format <b>modifier-key</b>, where supported modifiers are:</p><ul> <li>S (shift)</li> <li>C (control)</li> <li>A or Mod1 (alt)</li> <li>H or Mod3 (hyper)</li> <li>W or Mod4 (super / logo)</li> <li>M or Mod5 (meta)</li>
</ul>
<p>Multiple modifiers can be combined like <b>A-S-f</b> for Alt-Shift-f. The key itself can be any unicode character or a keyname like <b>Return</b>.</p>
<p>Unlike Openbox, multiple space-separated key combinations and key-chains are not supported. The application &quot;wev&quot; (wayland event viewer) is packaged in a lot of distributions and can be used to view all available keynames.</p>
<p>When matching against keybinds, input keys are processed in the following order of precedence:</p>
<ul> <li>Keycodes of physical keys (except if keybind is layoutDependent)</li> <li>Translated keysyms taking into account modifiers (so if Shift+1 were pressed on a us keyboard, the keysym would be '!')</li> <li>Raw keysyms ignoring modifiers such as shift (so in the above example the keysym would just be '1')</li>
</ul>
<p>The reasons for this approach are:</p>
<ul> <li>To make keybinds keyboard-layout agnostic (by checking keycodes before keysyms). This means that in a multi-layout situation, keybinds work regardless of which layout is active at the time of the key-press.</li> <li>To support keybinds relating to keysyms that are only available in a particular layout, for example å, ä and ö.</li> <li>To support keybinds that are only valid with a modifier, for example the numpad keys with NumLock enabled: KP_x. These would only be matched by the translated keysyms.</li> <li>To support keybinds such as `S-1` (by checking raw keysyms).</li>
</ul>
<p><b>layoutDependent</b> [yes|no] Make this specific keybind depend on the currently active keyboard layout. If enabled, a keybind using a key which does not exist in the currently active layout will not be executed. The physical key to trigger a keybind may also change along with the active layout. If set to &quot;no&quot; (or is absent) the keybind will be layout agnostic. Default is no.</p>
<p><b>allowWhenLocked</b> [yes|no] Make this keybind work even if the screen is locked. Default is no.</p>
<p><b>overrideInhibition</b> [yes|no] Make this keybind work even if the view inhibits keybinds. This can be used to prevent W-Tab and similar keybinds from being delivered to Virtual Machines, VNC clients or nested compositors. Default is no.</p>
<p><b>onRelease</b> [yes|no] When yes, fires the keybind action when the key or key combination is released, rather than first pressed. This is useful to bind actions to only modifier keys, where the action should fire when the modifier is used without another key. Default is no.</p>
<p>The example below will trigger the launch of rofi when the super key is pressed &amp; released, without interference from other multi-key combinations that include the super key:</p>
 <pre>&lt;keybind key=&quot;Super_L&quot; onRelease=&quot;yes&quot;&gt;
  &lt;action name=&quot;Execute&quot; command=&quot;rofi -show drun&quot; /&gt;
&lt;/keybind&gt;</pre> <p><b>&lt;keyboard&gt;&lt;keybind key=&quot;&quot;&gt;&lt;action name=&quot;&quot;&gt;</b></p>
<p>Keybind action. See labwc-actions(5).</p>
<p><b>&lt;keyboard&gt;&lt;default /&gt;</b></p>
<p>Load the default keybinds listed below. This is an addition to the openbox specification and provides a way to keep config files simpler whilst allowing your specific keybinds. Note that if no rc.xml is found, or if no &lt;keyboard&gt;&lt;keybind&gt; entries exist, the same default keybinds will be loaded even if the &lt;default /&gt; element is not provided.</p>
 <pre>  A-Tab - next window
  A-S-Tab - previous window
  W-Return - lab-sensible-terminal
  A-F4 - close window
  W-a - toggle maximize
  W-d - toggle show-desktop
  W-&lt;arrow&gt; - resize window to fill half or quarter of the output
  A-Space - show window menu</pre> 
<p>Audio and MonBrightness keys are also bound to pactl and brightnessctl, respectively.</p>
<p><b>&lt;keyboard&gt;&lt;repeatRate&gt;</b></p>
<p>Set the rate at which keypresses are repeated per second. Default is 25.</p>
<p><b>&lt;keyboard&gt;&lt;repeatDelay&gt;</b></p>
<p>Set the delay before keypresses are repeated in milliseconds. Default is 600.</p> <h3>MOUSE</h3>
<p>This section relates to mice and touchpads - which are both considered pointer input-devices by the Wayland protocol.</p>
<p><b>&lt;mouse&gt;&lt;doubleClickTime&gt;</b></p>
<p>Set double click time in milliseconds. Default is 500.</p>
<p><b>&lt;mouse&gt;&lt;context name=&quot;&quot;&gt;&lt;mousebind button=&quot;&quot; direction=&quot;&quot; action=&quot;&quot;&gt;&lt;action&gt;</b></p>
<p>Multiple <b>&lt;mousebind&gt;</b> can exist within one <b>&lt;context&gt;</b>; and multiple <b>&lt;action&gt;</b> can exist within one <b>&lt;mousebind&gt;</b>.</p><p>Define a mouse binding. Supported context-names include:</p>
<ul> <li>TitleBar: The decoration on top of the window, where the window buttons and the window title are shown.</li> <li>Title: The area of the titlebar (including blank space) between the window buttons, where the window title is displayed.</li> <li>Icon: A window icon that, by default, displays a window menu.</li> <li>WindowMenu: A button that, by default, displays a window menu.</li> <li>Iconify: A button that, by default, iconifies a window.</li> <li>Maximize: A button that, by default, toggles maximization of a window.</li> <li>Shade: A button that, by default, toggles window shading.</li> <li>AllDesktops: A button that, by default, toggles omnipresence of a window.</li> <li>Close: A button that, by default, closes a window.</li> <li>Border: The window's border including Top...BRCorner below.</li> <li>Top: The top edge of the window's border.</li> <li>Bottom: The bottom edge of the window's border.</li> <li>Left: The left edge of the window's border.</li> <li>Right: The right edge of the window's border.</li> <li>TRCorner: The top-right corner of the window's border.</li> <li>TLCorner: The top-left corner of the window's border.</li> <li>BLCorner: The bottom-left corner of the window's border.</li> <li>BRCorner: The bottom-right edge of the window's border.</li> <li>Client: The client area of a window, inside its decorations. Events bound to Client are also passed to applications.</li> <li>Frame: Any part of a window, but events bound to Frame are not passed through to the application.</li> <li>Desktop: The desktop background, where no windows are present.</li> <li>Root: A synonym for Desktop (for compatibility).</li> <li>All: Anywhere on the screen.</li>
</ul>
<p>Supported mouse <b>buttons</b> are:</p>
<ul> <li>Left</li> <li>Middle</li> <li>Right</li> <li>Side</li> <li>Extra</li> <li>Forward</li> <li>Back</li> <li>Task</li>
</ul>
<p>Supported scroll <b>directions</b> are:</p>
<ul> <li>Up</li> <li>Down</li> <li>Left</li> <li>Right</li>
</ul>
<p>Mouse buttons and directions can be combined with modifier-keys (shift (S), super/logo (W), control (C), alt (A), meta (M) and hyper (H)), for example:</p>  <pre>&lt;mousebind button=&quot;A-Right&quot; action=&quot;Press&quot;&gt;...
&lt;mousebind direction=&quot;W-Up&quot; action=&quot;Scroll&quot;&gt;...</pre> 
<p>Supported mouse <b>actions</b> include:</p><ul> <li>Press: Pressing the specified button down in the context.</li> <li>Release: Releasing the specified button in the context.</li> <li>Click: Pressing and then releasing inside of the context.</li> <li>DoubleClick: Two presses within the doubleClickTime.</li> <li>Drag: Pressing the button within the context, then moving the cursor.</li> <li>Scroll: Scrolling in specified <b>direction</b> in the context.</li>
</ul>
<p>Example to resize window on Logo + Shift + ScrollUp:</p>  <pre>&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;labwc_config&gt;
&lt;mouse&gt;
  &lt;default /&gt;
  &lt;context name=&quot;Frame&quot;&gt;
    &lt;mousebind direction=&quot;W-S-Up&quot; action=&quot;Scroll&quot;&gt;
      &lt;action name=&quot;ResizeRelative&quot; left=&quot;10%&quot; right=&quot;10%&quot; top=&quot;10%&quot; bottom=&quot;10%&quot; /&gt;
    &lt;/mousebind&gt;
    &lt;mousebind button=&quot;W-Left&quot; action=&quot;Drag&quot;&gt;
      &lt;action name=&quot;Move&quot; /&gt;
    &lt;/mousebind&gt;
  &lt;/context&gt;
&lt;/mouse&gt;
&lt;/labwc_config&gt;</pre> 
<p>Example to un-bind the default Super + left-button-press to move window:</p>
 <pre>&lt;mouse&gt;
  &lt;default /&gt;
  &lt;context name=&quot;Frame&quot;&gt;
    &lt;mousebind button=&quot;W-Left&quot; action=&quot;Press&quot; /&gt;
    &lt;mousebind button=&quot;W-Left&quot; action=&quot;Drag&quot; /&gt;
  &lt;/context&gt;
&lt;/mouse&gt;</pre> <p><b>&lt;mouse&gt;&lt;default /&gt;</b></p>
<p>Load default mousebinds. This is an addition to the openbox specification and provides a way to keep config files simpler whilst allowing user specific binds. Note that if no rc.xml is found, or if no &lt;mouse&gt;&lt;mousebind&gt; entries exist, the same default mousebinds will be loaded even if the &lt;default /&gt; element is not provided.</p> <h3>TOUCH</h3>
<p>This section relates to touchscreens and <b>not</b> touchpads.</p>
<p>Note: To rotate touch events with output rotation, use the libinput <b>calibrationMatrix</b> setting.</p>
 <pre>&lt;touch deviceName=&quot;&quot; mapToOutput=&quot;&quot; mouseEmulation=&quot;no&quot; /&gt;</pre> <p><b>&lt;touch deviceName=&quot;&quot; /&gt;</b></p>
<p>A touch configuration can be bound to a specific device. If device name is left empty, the touch configuration applies to all touch devices or functions as a fallback. Multiple touch configurations can exist. See the libinput device section for obtaining the device names.</p>
<p><b>&lt;touch mapToOutput=&quot;&quot; /&gt;</b></p>
<p>Direct cursor movement to a specified output. If the compositor is running in nested mode, this does not take effect.</p>
<p><b>&lt;touch mouseEmulation=&quot;&quot; /&gt;</b></p>
<p>If mouseEmulation is enabled, all touch up/down/motion events are translated to mouse button and motion events.</p> <h3>TABLET</h3> <pre>&lt;tablet mapToOutput=&quot;&quot; rotate=&quot;0&quot; mouseEmulation=&quot;no&quot;&gt;
  &lt;area top=&quot;0.0&quot; left=&quot;0.0&quot; width=&quot;0.0&quot; height=&quot;0.0&quot; /&gt;
  &lt;map button=&quot;Tip&quot; to=&quot;Left&quot; /&gt;
  &lt;map button=&quot;Stylus&quot; to=&quot;Right&quot; /&gt;
  &lt;map button=&quot;Stylus2&quot; to=&quot;Middle&quot; /&gt;
&lt;/tablet&gt;</pre> <p><b>&lt;tablet mapToOutput=&quot;&quot; /&gt;</b></p>
<p>The tablet cursor movement can be restricted to a single output. If the output name is left empty or the output does not exists, the tablet will span all outputs.</p><p>The tablet cursor automatically applies the orientation/rotation of a mapped output for absolute motion.</p> <p><b>&lt;tablet rotate=&quot;&quot; /&gt;</b> [0|90|180|270]</p>
<p>The tablet orientation can be changed in 90 degree steps. Default is no rotation (0). Rotation will be applied before applying tablet area transformation.</p><p>See also <b>calibrationMatrix</b> in libinput section below for advanced transformation.</p> <p><b>&lt;tablet&gt;&lt;area top=&quot;mm&quot; left=&quot;mm&quot; width=&quot;mm&quot; height=&quot;mm&quot; /&gt;</b></p>
<p>By default the complete tablet area is mapped to the full output. The <b>area</b> element can be used to truncate the active area of the tablet surface. By truncating the active area, it is e.g. possible to maintain the same aspect ratio between output and tablet.</p><p>The active tablet area can be specified by setting the <b>top</b>/<b>left</b> coordinate (in mm) and/or <b>width</b>/<b>height</b> (in mm). If width or height are omitted or default (0.0), width/height will be set to the remaining width/height seen from top/left.</p>
<p>Aspect ratio example: The dimensions of the tablet are 215mm x 115mm and the output has a resolution of 3440x1440. When setting height to &quot;90&quot;, because 215 x 1440 / 3440 = 90, the responsive tablet area height will be truncated to match the 21:9 aspect ratio of the output. By additionally setting top to &quot;12.5&quot;, the active area is centered vertically on the tablet surface.</p> <p><b>&lt;tablet mouseEmulation=&quot;&quot; /&gt;</b> [yes|no]</p>
<p>The tablet can be forced to always use mouse emulation. This prevents tablet specific restrictions, e.g. no support for drag-and-drop, but also omits tablet specific features like reporting pen pressure.</p><p>Use the <b>ToggleTabletMouseEmulation</b> action for toggling between mouse emulation on and off.</p> <p><b>&lt;tablet&gt;&lt;map button=&quot;&quot; to=&quot;&quot; /&gt;</b></p>
<p>Pen and pad buttons behave like regular mouse buttons.With mouse emulation set to &quot;no&quot;, which is the default, and if not specified otherwise, the first pen button is mapped to the right mouse button, the second pen button to the middle mouse button and a third pen button is mapped to the side mouse button.</p><p>Supported map <b>buttons</b> are:</p>
<ul> <li>Stylus</li> <li>Stylus2</li> <li>Stylus3</li>
</ul>
<p>The stylus buttons can be mapped <b>to</b>:</p>
<ul> <li>Right</li> <li>Middle</li> <li>Side</li>
</ul>
<p>The tip cannot be remapped.</p>
<p>When using mouse emulation, all pen buttons emulate regular mouse buttons. The tip, stylus and pad buttons can be mapped to all available mouse buttons. If not specified otherwise, the tip is mapped to left mouse click, the first pen button (Stylus) is mapped to right mouse button click and the second pen button (Stylus2) emulates a middle mouse button click. Buttons of a tablet tool mouse are by default mapped to their (regular) mouse counterparts.</p>
<p>Supported map <b>buttons</b> for mouse emulation are:</p>
<ul> <li>Tip</li> <li>Stylus</li> <li>Stylus2</li> <li>Stylus3</li> <li>Left..Task</li> <li>Pad</li> <li>Pad2..Pad9</li>
</ul>
<p>See mouse section above for all supported mouse buttons.</p> <h3>TABLET TOOL</h3> <pre>&lt;tabletTool motion=&quot;absolute&quot; relativeMotionSensitivity=&quot;1.0&quot;
			minPressure=&quot;0.0&quot; maxPressure=&quot;1.0&quot; /&gt;</pre> <p><b>&lt;tabletTool motion=&quot;&quot;&gt;</b> [absolute|relative]</p>
<p>All tablet tools, except of type mouse and lens, use &quot;absolute&quot; positioning by default. The <b>motion</b> attribute allows to set tools to relative motion instead. Positioning for a tablet mouse or tablet lens cannot be changed, those tools always use relative mode.</p>
<p><b>&lt;tabletTool relativeMotionSensitivity=&quot;&quot;&gt;</b></p>
<p>When using relative motion, <b>relativeMotionSensitivity</b> controls the speed of the cursor. Using a value lower than 1.0 decreases the speed, using a value greater than 1.0 increases the speed of the cursor. The default is &quot;1.0&quot;.</p>
<p><b>&lt;tabletTool minPressure=&quot;&quot;&gt;</b> <b>&lt;tabletTool maxPressure=&quot;&quot;&gt;</b></p>
<p>The pressure range of a tablet tool can be controlled by adjusting <b>minPressure</b> and <b>maxPressure</b>. Setting the minimum pressure to a value greater than zero requires more pressure for the tip threshold, setting the maximum pressure to a value less than 1.0 requires less pressure for the user before the maximum is reached. The default is 0 for the minimum pressure and 1.0 for the maximum pressure.</p> <h3>LIBINPUT</h3> <pre>&lt;libinput&gt;
  &lt;device category=&quot;CATEGORY&quot;&gt;
    &lt;naturalScroll&gt;&lt;/naturalScroll&gt;
    &lt;leftHanded&gt;&lt;/leftHanded&gt;
    &lt;pointerSpeed&gt;&lt;/pointerSpeed&gt;
    &lt;accelProfile&gt;&lt;/accelProfile&gt;
    &lt;tap&gt;yes&lt;/tap&gt;
    &lt;tapButtonMap&gt;&lt;/tapButtonMap&gt;
    &lt;tapAndDrag&gt;&lt;/tapAndDrag&gt;
    &lt;dragLock&gt;&lt;/dragLock&gt;
    &lt;threeFingerDrag&gt;&lt;/threeFingerDrag&gt;
    &lt;middleEmulation&gt;&lt;/middleEmulation&gt;
    &lt;disableWhileTyping&gt;&lt;/disableWhileTyping&gt;
    &lt;clickMethod&gt;&lt;/clickMethod&gt;
    &lt;scrollMethod&gt;&lt;/scrollMethod&gt;
    &lt;scrollButton&gt;&lt;/scrollButton&gt;
    &lt;sendEventsMode&gt;&lt;/sendEventsMode&gt;
    &lt;calibrationMatrix&gt;&lt;/calibrationMatrix&gt;
    &lt;scrollFactor&gt;1.0&lt;/scrollFactor&gt;
  &lt;/device&gt;
&lt;/libinput&gt;</pre> <p><b>&lt;libinput&gt;&lt;device&gt;</b></p>
<p>Define a new libinput configuration category (profile).</p><p><b>CATEGORY</b> Defines a category of devices (by type or name) to apply the settings that follow. The category attribute as optional. If no category attribute is provided, a 'default' device profile will created that will act as the fallback for all libinput devices. Category can be set to any of the following types:</p>
<ul> <li><b>touch</b> - Includes touchscreens and drawing-tablets.</li> <li><b>touchpad</b> - Includes touchpads (also known as laptop trackpads)</li> <li><b>non-touch</b> - Includes traditional mice</li> <li><b>default</b> - Defines a device-category applicable to all devices not matched by anything else. This can be useful for a fallback, or if you want the same settings to be applied to all devices.</li>
</ul>
<p>If the provided category value is different from all of the above key words, it will be used to match the device name directly.</p>
<p>A list of device names can be obtained by running <b>libinput list-devices</b> (you may need to be root or a part of the input group to perform this).</p> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;naturalScroll&gt;</b> [yes|no]</p>
<p>Use natural scrolling for this category if available.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;leftHanded&gt;</b> [yes|no]</p>
<p>Use your devices left-handed mode if available.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;pointerSpeed&gt;</b> [-1.0 to 1.0]</p>
<p>Set the pointer speed for this category. The speed is a number between -1.0 and 1.0, with 0.0 being the default in most cases, and 1.0 being the fastest.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;accelProfile&gt;</b> [flat|adaptive]</p>
<p>Set the pointer's acceleration profile for this category. Flat applies no acceleration (the pointers velocity is constant), while adaptive changes the pointers speed based the actual speed of your mouse or finger on your touchpad.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;tap&gt;</b> [yes|no]</p>
<p>Enable or disable tap-to-click for this category. This is enabled by default for all categories.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;tapButtonMap&gt;</b> [lrm|lmr]</p>
<p>Set the buttons mapped to one-, two-, and three-finger taps to the left button, right button, and middle button, respectively (lrm) (the default), or to left button, middle button, and right button (lmr).</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;tapAndDrag&gt;</b> [yes|no]</p>
<p>Enable or disable tap-and-drag for this category. Tap-and-drag processes a tap immediately followed by a finger down as the start of a drag.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;dragLock&gt;</b> [yes|no|timeout]</p>
<p>Enable or disable drag lock for this category. Drag lock ignores a temporary release of a finger during tap-and-dragging.</p><p><b>timeout</b> also enables drag lock, but with a timeout: if your fingers are released for a certain amount of time, the drag gesture is cancelled. In libinput &lt; 1.27, the behavior of <b>yes</b> is equivalent to <b>timeout</b>.</p> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;threeFingerDrag&gt;</b> [yes|no|3|4]</p>
<p>Enable or disable the three-finger drag feature. When enabled, three fingers down will result in a button down event and subsequent finger motions triggers a drag.</p><p>The available options are:</p>
<ul> <li><b>no</b> - Disable three-finger drag.</li> <li><b>yes</b> | <b>3</b> - Enable three-finger drag for 3 fingers.</li> <li><b>4</b> - Enable three-finger drag for 4 fingers.</li>
</ul> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;middleEmulation&gt;</b> [yes|no]</p>
<p>Enable or disable middle button emulation for this category. Middle emulation processes a simultaneous left and right click as a press of the middle mouse button (scroll wheel).</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;disableWhileTyping&gt;</b> [yes|no]</p>
<p>Enable or disable while typing for this category. DWT ignores any motion events while a keyboard is typing, and for a short while after as well.</p>
<p><b>&lt;libinput&gt;&lt;device&gt;&lt;clickMethod&gt;</b> [none|buttonAreas|clickfinger]</p>
<p>Configure the method by which physical clicks on a touchpad are mapped to mouse-button events.</p><p>The click methods available are:</p>
<ul> <li><b>buttonAreas</b> - The bottom of the touchpad is divided into distinct regions corresponding to left, middle and right buttons; clicking within the region will trigger the corresponding event. Clicking the main area further up produces a left button event.</li> <li><b>clickfinger</b> - Clicking with one, two or three finger(s) will produce left, right or middle button event without regard to the location of a click.</li> <li><b>none</b> - Physical clicks will not produce button events.</li>
</ul>
<p>The default method depends on the touchpad hardware.</p> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;scrollMethod&gt;</b> [none|twofinger|edge|onbutton]</p>
<p>Configure the method by which physical movements are mapped to scroll events.</p><p>The scroll methods available are:</p>
<ul> <li><b>twofinger</b> - Scroll by two fingers being placed on the surface of the touchpad, then moving those fingers vertically or horizontally.</li> <li><b>edge</b> - Scroll by moving a single finger along the right edge (vertical scroll) or bottom edge (horizontal scroll).</li> <li><b>onbutton</b> - Scroll by pressing a button.</li> <li><b>none</b> - No scroll events will be produced.</li>
</ul>
<p>The default method depends on the touchpad hardware.</p> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;scrollButton&gt;</b> [button]</p>
<p>Set the button used for the <b>onbutton</b> scroll method.</p><p><b>button</b> is the decimal form of a value from `linux/input-event-codes.h`.</p> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;sendEventsMode&gt;</b> [yes|no|disabledOnExternalMouse]</p>
<p>Optionally enable or disable sending any device events.</p><p>The options available are:</p>
<ul> <li><b>yes</b> - Events are sent as usual</li> <li><b>no</b> - No events are sent from this device</li> <li><b>disabledOnExternalMouse</b> - This device does not send events if an external mouse has been detected.</li>
</ul>
<p>It is possible to prevent events from a device in the config and then do a Reconfigure to temporarily enable / disable specific devices.</p>
<p>By default, this setting is not configured.</p> <p><b>&lt;libinput&gt;&lt;device&gt;&lt;calibrationMatrix&gt;</b> [six float values split by space]</p>
<p>Apply the 3x3 transformation matrix to absolute device coordinates. This matrix has no effect on relative events.</p><p>Given a 6-element array [a b c d e f], the matrix is applied as</p> <pre>    [ a  b  c ]   [ x ]
    [ d  e  f ] * [ y ]
    [ 0  0  1 ]   [ 1 ]
The most common matrices are:
    90 deg cw:      180 deg cw:     270 deg cw:     reflect along y axis:
    [ 0 -1 1]       [ -1  0 1]      [  0 1 0 ]      [ -1 0 1 ]
    [ 1  0 0]       [  0 -1 1]      [ -1 0 1 ]      [  1 0 0 ]
    [ 0  0 1]       [  0  0 1]      [  0 0 1 ]      [  0 0 1 ]</pre> 
<p>visit https://wayland.freedesktop.org/libinput/doc/latest/absolute-axes.html#calibration-of-absolute-devices for more information.</p>
<p><b>&lt;libinput&gt;&lt;scrollFactor&gt;</b></p>
<p>Set scroll factor. Default is 1.0.</p> <h3>WINDOW RULES</h3>
<p>Two types of window rules are supported, actions and properties. They are defined as shown below.</p>
 <pre>&lt;windowRules&gt;
  &lt;!-- Action --&gt;
  &lt;windowRule identifier=&quot;&quot; title=&quot;&quot; type=&quot;&quot;&gt;
    &lt;action name=&quot;&quot; /&gt;
  &lt;/windowRule&gt;
  &lt;!-- Property --&gt;
  &lt;windowRule identifier=&quot;&quot; serverDecoration=&quot;&quot; /&gt;
&lt;/windowRules&gt;</pre> <p><b>Criteria</b></p>
<p><b>&lt;windowRules&gt;&lt;windowRule identifier=&quot;&quot; title=&quot;&quot; sandboxEngine=&quot;&quot;</b> <b>sandboxAppId=&quot;&quot; type=&quot;&quot; matchOnce=&quot;&quot;&gt;</b></p>
<p>Define a window rule for any window which matches the criteria defined by the attributes <b>identifier</b>, <b>title</b>, or <b>type</b>. If more than one is defined, AND logic is used, so all have to match. Matching is case-insensitive and is performed using shell wildcard patterns (see <a href="/docs/linux/man/7-glob/">glob</a>(7)) so '*' (not between brackets) matches any string and '?' matches any single character.</p><p><b>identifier</b> relates to app_id for native Wayland windows and WM_CLASS for XWayland clients.</p>
<p><b>title</b> is the title of the window.</p>
<p><b>sandboxEngine</b> is a sandbox engine name from the security context.</p>
<p><b>sandboxAppId</b> is a sandbox-specific identifier for an application from the security context.</p>
<p><b>type</b> [desktop|dock|toolbar|menu|utility|splash|dialog|dropdown_menu| popup_menu|tooltip|notification|combo|dnd|normal] relates to NET_WM_WINDOW_TYPE for XWayland clients. Native wayland clients have type &quot;dialog&quot; when they have a parent or a fixed size, or &quot;normal&quot; otherwise.</p>
<p><b>matchOnce</b> can be true|false. If true, the rule will only apply to the first instance of the window with the specified identifier or title.</p> <p><b>Properties</b></p>
<p>Most property values can be <b>yes</b>, <b>no</b> or <b>default</b>.</p>
<p>If a window matches criteria for multiple rules which set the same property, later config entries have higher priority. <b>default</b> can be useful in this situation.</p>
<p><b>&lt;windowRules&gt;&lt;windowRule serverDecoration=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>serverDecoration</b> over-rules any other setting for server-side window decoration on first map.</p>
<p><b>&lt;windowRules&gt;&lt;windowRule skipTaskbar=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>skipTaskbar</b> removes window foreign-toplevel protocol handle so that it does not appear in clients such as panels and taskbars using that protocol.</p>
<p><b>&lt;windowRules&gt;&lt;windowRule skipWindowSwitcher=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>skipWindowSwitcher</b> removes window from the Window Switcher (alt-tab on-screen-display).</p>
<p><b>&lt;windowRules&gt;&lt;windowRule ignoreFocusRequest=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>ignoreFocusRequest</b> prevents window to activate itself.</p>
<p><b>&lt;windowRules&gt;&lt;windowRule ignoreConfigureRequest=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>ignoreConfigureRequest</b> prevents a X11 window to position and size itself.</p>
<p><b>&lt;windowRules&gt;&lt;windowRule allowAlwaysOnTop=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>allowAlwaysOnTop</b> allows a X11 window to control its always-on-top state ('above' in X11 terms).</p><p>Note: X11 window always-on-top requests are disallowed by default. This window rule offers a means of allowing it.</p> <p><b>&lt;windowRules&gt;&lt;windowRule fixedPosition=&quot;&quot;&gt;</b> [yes|no|default]</p>
<p><b>fixedPosition</b> disallows interactive move/resize and prevents re-positioning in response to changes in reserved output space, which can be caused by <b>&lt;margin&gt;</b> settings or exclusive layer-shell clients such as panels.</p>
<p><b>&lt;windowRules&gt;&lt;windowRule iconPriority=&quot;&quot;&gt;</b> [client|server]</p>
<p>By default, labwc tries to find application icons based on their app-id, either via .desktop file or by finding an icon with the same name. If that fails labwc will then try to use client supplied icons, accomplished with the xdg-toplevel-icon protocol for wayland native applications or the _NET_WM_ICON property for X11 applications.</p><p>This property allows prioritizing client supplied icons for specific applications. Default is server.</p> <h3>MENU</h3> <pre>&lt;menu&gt;
  &lt;ignoreButtonReleasePeriod&gt;250&lt;/ignoreButtonReleasePeriod&gt;
  &lt;showIcons&gt;yes&lt;/showIcons&gt;
&lt;/menu&gt;</pre> <p><b>&lt;menu&gt;&lt;ignoreButtonReleasePeriod&gt;</b></p>
<p>How long (in milliseconds) the initial button release event is ignored for. The reason for this logic and behaviour is to avoid a fast press-move-release sequence intended to just open the menu resulting in the closure of the menu or the selection of (typically the first) menu item. This behaviour only affects the first button-release. It is not anticipated that most users will want to change this, but the config option has been exposed for unusual use-cases. It is equivalent to Openbox's `&lt;hideDelay&gt;`. Default is 250 ms.</p>
<p><b>&lt;menu&gt;&lt;showIcons&gt;</b></p>
<p>Show menu icons based on the `icon` attribute of menu label elements. Default is yes. Requires libsfdo. If labwc is built without it, no icons will be shown.</p> <h3>MAGNIFIER</h3> <pre>&lt;magnifier&gt;
  &lt;width&gt;400&lt;/width&gt;
  &lt;height&gt;400&lt;/height&gt;
  &lt;initScale&gt;2&lt;/initScale&gt;
  &lt;increment&gt;0.2&lt;/increment&gt;
  &lt;useFilter&gt;true&lt;/useFilter&gt;
&lt;/magnifier&gt;</pre> <p><b>&lt;magnifier&gt;&lt;width&gt;</b></p>
<p>Width of magnifier window in pixels. Default is 400. Set to -1 to use fullscreen magnifier.</p>
<p><b>&lt;magnifier&gt;&lt;height&gt;</b></p>
<p>Height of magnifier window in pixels. Default is 400. Set to -1 to use fullscreen magnifier.</p>
<p><b>&lt;magnifier&gt;&lt;initScale&gt;</b></p>
<p>Initial number of times by which magnified image is scaled. Value is the default at boot; can be modified at run-time in a keyboard or mouse binding by calling 'ZoomIn' or 'ZoomOut'. Default is x2.0.</p>
<p><b>&lt;magnifier&gt;&lt;increment&gt;</b></p>
<p>Step by which magnification changes on each call to 'ZoomIn' or 'ZoomOut'. Default is 0.2.</p>
<p><b>&lt;magnifier&gt;&lt;useFilter&gt;</b> [yes|no|default]</p>
<p>Whether to apply a bilinear filter to the magnified image, or just to use nearest-neighbour. Default is true - bilinear filtered.</p> <h3>PRIVILEGED INTERFACES</h3>
<p>Labwc supports a small set of privileged wayland interfaces. All of these interfaces are enabled by default for applications unless they are running via a sandbox environment supporting the security-context-v1 protocol.</p>
<p>Security conscious users are suggested to use a sandbox framework to run potentially untrusted applications as it additionally limits access to the filesystem (including labwc configuration) and other services like dbus.</p>
<p>In addition to that, privileged protocols can be restricted for non-sandboxed clients by defining a `&lt;privilegedInterfaces&gt;` block:</p>
 <pre>&lt;privilegedInterfaces&gt;
  &lt;allow&gt;zwlr_layer_shell_v1&lt;/allow&gt;
  &lt;allow&gt;zwlr_virtual_pointer_manager_v1&lt;/allow&gt;
&lt;/privilegedInterfaces&gt;</pre> <p><b>&lt;privilegedInterfaces&gt;&lt;allow&gt;</b></p>
<p>Name of the interface that should be allowed.</p>
<p>This is the full list of interfaces that can be controlled with this mechanism:</p>

<ul> <li>`wp_drm_lease_device_v1`</li> <li>`zwlr_gamma_control_manager_v1`</li> <li>`zwlr_output_manager_v1`</li> <li>`zwlr_output_power_manager_v1`</li> <li>`zwp_input_method_manager_v2`</li> <li>`zwlr_virtual_pointer_manager_v1`</li> <li>`zwp_virtual_keyboard_manager_v1`</li> <li>`zwlr_export_dmabuf_manager_v1`</li> <li>`zwlr_screencopy_manager_v1`</li> <li>`ext_data_control_manager_v1`</li> <li>`zwlr_data_control_manager_v1`</li> <li>`wp_security_context_manager_v1`</li> <li>`ext_idle_notifier_v1`</li> <li>`zwlr_foreign_toplevel_manager_v1`</li> <li>`ext_foreign_toplevel_list_v1`</li> <li>`ext_session_lock_manager_v1`</li> <li>`zwlr_layer_shell_v1`</li> <li>`ext_workspace_manager_v1`</li> <li>`ext_image_copy_capture_manager_v1`</li> <li>`ext_output_image_capture_source_manager_v1`</li>
</ul> <h3>ENVIRONMENT VARIABLES</h3>
<p><b>XCURSOR_PATH</b></p>
<p>Specify a colon-separated list of paths to look for mouse cursors in. Default is ~/.local/share/icons: ~/.icons: /usr/share/icons: /usr/share/pixmaps: ~/.cursors: /usr/share/cursors/xorg-x11: /usr/X11R6/lib/X11/icons:</p>
<p><b>XCURSOR_SIZE</b></p>
<p>Specify an alternative mouse cursor size in pixels. Requires XCURSOR_THEME to be set also. Default is 24.</p>
<p><b>XCURSOR_THEME</b></p>
<p>Specify a mouse cursor theme within XCURSOR_PATH.</p>
<p>System cursor themes can typically be found with a command such as:</p>
 <pre>find /usr/share/icons/ -type d -name &quot;cursors&quot;</pre> <p>The following keyboard-configuration variables are supported: <b>XKB_DEFAULT_RULES</b>, <b>XKB_DEFAULT_MODEL</b>, <b>XKB_DEFAULT_LAYOUT</b>, <b>XKB_DEFAULT_VARIANT</b> and <b>XKB_DEFAULT_OPTIONS</b>.</p>
<p>See <a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a>(7) for details.</p> <h2>SEE ALSO</h2>
<p>labwc(1), labwc-actions(5), labwc-theme(5)</p>
