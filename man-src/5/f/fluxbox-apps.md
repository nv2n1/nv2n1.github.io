---
title: "fluxbox-apps(5)"
name: "fluxbox-apps"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fluxbox-apps/"
description: "fluxbox-apps – per-window attribute configuration for fluxbox(1)"
---

<p>fluxbox-apps – per-window attribute configuration for <a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>~/.fluxbox/apps</code></pre><h2>SYNTAX</h2>
<p>Variable parameters are shown in emphasis: <i>argument</i></p>
<p>All other characters shown are required verbatim. Whitespace is only required to delimit words, but it is fine to add more whitespace.</p> <h2>DESCRIPTION</h2>
<p>It is possible to force an application to always have the same dimensions, position, and other settings when it is first launched. These settings are saved in the ‘apps’ file.</p>
<p>Most simple settings can be saved using the “Remember...” submenu of the window menu, which can usually be opened with a right-click on the titlebar. More advanced features require manually editing the ‘apps’ file. This may include using <b>GROUP SECTIONS</b> to set up automatic window tab groups.</p>
<p>You do not need to “reload” fluxbox after editing the apps file, the changes should be rescanned when the next window is opened.</p>
<p>The file is made up of two main types of sections, apps and groups, detailed below.</p> <h2>APP SECTIONS</h2>
<p><b>[app]</b> sections provide settings for individual application windows.</p>
<p>These sections begin with a line of the format</p>
<p><b>[app]</b><b>(</b><i>pattern</i><b>)</b><b>{</b><i>count</i><b>}</b></p>
<p>The <i>pattern</i> can be one or more patterns which match windows. For more details, see <b>CLIENT PATTERNS</b>. If you specify more than one <i>pattern</i>, they must ALL match for the settings to be applied.</p>
<p>The <b>{</b><i>count</i><b>}</b> is optional. If specified, then the entry will only match at most that many windows at any time. If omitted, the default is to apply the settings to all matching windows.</p>
<p>This opening <b>[apps]</b> line is followed by any number of settings for the application. See <b>SETTINGS</b> for more details.</p>
<p>Each of these sections ends with the single line</p>
<p><b>[end]</b></p> <h2>GROUP SECTIONS</h2>
<p>The primary purpose of <b>[group]</b> sections is to group windows together. All windows in a group will be tabbed together automatically.</p>
<p>These sections begin with a line of the format</p>
<p><b>[group]</b><b>(</b><i>pattern</i><b>)</b></p>
<p>Where the <i>pattern</i> item is optional. If specified, this pattern must match for the group to take effect. It is common to use non-window-specific patterns such as <b>(workspace)</b> here. See <b>CLIENT PATTERNS</b> for more details.</p>
<p>This is followed by any number of <b>[app]</b> lines. These have a similar format to the <b>[app]</b> section detailed above in <b>APP SECTIONS</b>, but do not contain any settings and do not have an associated <b>[end]</b> line.</p>
<p>Like this</p>
<p><b>[app]</b><b>(</b><i>pattern</i><b>)</b></p>
<p>This section may also contain settings that are applied to every window in the group. See the <b>SETTINGS</b> section for details.</p>
<p>As with <b>[app]</b> sections, each of these sections ends with the single line</p>
<p><b>[end]</b></p> <h2>SETTINGS</h2>
<p>These settings may be stored in the ‘apps’ file. A settings line must appear inside either an <b>[app]</b> or <b>[group]</b> section.</p>
<p>The general format is</p>
<p><b>[</b><i>setting</i><b>]</b><b>{</b><i>value</i><b>}</b></p>
<p>All allowed values are described below, except for <i>bool</i> which can simply have the value <b>yes</b> or <b>no</b>, which enables or disables the associated setting, respectively.</p>
<p><b>[Workspace]</b> {<i>number</i>}</p>
<p>Forces the application to open on the <i>number</i> workspace specified. Workspaces are set by number, beginning with 0.</p>
<p><b>[Jump]</b> {<i>bool</i>}</p>
<p>Changes the active workspace to the remembered one when the application is opened. This is only useful when used in conjunction with <i>[Workspace]</i>. See <b>EXAMPLES</b>.</p>
<p><b>[Head]</b> {<i>number</i>}</p>
<p>Forces the application to open on the <i>number</i> head specified (Xinerama only).</p>
<p><b>[Layer]</b> {<i>number</i>}</p>
<p>Specify the layer to open the window on (by number). Each layer has a number. The named ones are: 2-AboveDock, 4-Dock, 6-Top, 8-Normal, 10-Bottom, 12-Desktop.</p>
<p><b>[Dimensions]</b> {<i>width[%]</i> <i>height[%]</i>}</p>
<p>Opens the application with the specified <i>width</i> and <i>height</i>, in pixels. If the value is given in percent, then the window size will be based on the current screen’s size.</p>
<p><b>[Position]</b> (<i>anchor</i>) {<i>X[%]</i> <i>Y[%]</i>}</p>
<p>Position the application at a particular spot. By default the upper-left corner is placed at screen coordinates (<i>X</i>,<i>Y</i>). If you specify an <i>anchor</i>, say BottomRight, then the lower-right corner of the window is positioned (<i>X</i>,<i>Y</i>) pixels from the lower-right corner of the screen. If the value is given in percent, then the coordinates will be based on the current screen’s size.</p><p><i>anchor</i> may be set to one of:</p>
<p><b>TopLeft Left BottomLeft Top Center Bottom TopRight Right BottomRight</b></p> <p><b>[Deco]</b> {<i>value</i>}</p> <p>Specify the decoration state. There are several predefined <i>value</i> sets:</p> <p><b>NORMAL</b></p>
<p>Standard decorations</p>
<p><b>NONE</b></p>
<p>No decorations</p>
<p><b>BORDER</b></p>
<p>Like NONE except keep the X window border</p>
<p><b>TAB</b></p>
<p>Like BORDER except keep external tabs (if enabled)</p>
<p><b>TINY</b></p>
<p>Titlebar with only an iconify button</p>
<p><b>TOOL</b></p>
<p>Titlebar only</p>
<p>The <i>value</i> may also be a bitmask for finer-grained control. The bits are, from (1&lt;&lt;0) to (1&lt;&lt;10): Titlebar, Handle/Grips, Border, Iconify Button, Maximize Button, Close Button, Menu Button, Sticky Button, Shade Button, External Tabs, Focus Enabled.</p> <p><b>[Shaded]</b> {<i>bool</i>}</p>
<p>Whether the window is Shaded (rolled-up) or not.</p>
<p><b>[Tab]</b> {<i>bool</i>}</p>
<p>Whether the window has tabs enabled.</p>
<p><b>[FocusNewWindow]</b> {<i>bool</i>}</p>
<p>If enabled, a new window will grab X focus as soon as it is opened. If disabled, a new window will not grab X focus as soon as it is opened.</p>
<p><b>[FocusHidden]</b> {<i>bool</i>}</p>
<p>If enabled, the window will not appear in <i>NextWindow</i>/<i>PrevWindow</i> lists.</p>
<p><b>[IconHidden]</b> {<i>bool</i>}</p>
<p>If enabled, the window will not appear in the icon area of the toolbar.</p>
<p><b>[Hidden]</b> {<i>bool</i>}</p>
<p>A shortcut for setting both <b>FocusHidden</b> and <b>IconHidden</b> at the same time.</p>
<p><b>[Sticky]</b> {<i>bool</i>}</p>
<p>Specify if an application should be sticky (shown on all workspaces) or not.</p>
<p><b>[Minimized]</b> {<i>bool</i>}</p>
<p>Application should start minimized</p>
<p><b>[Maximized]</b> {<i>value</i>}</p> <p>Application should start maximized. <i>value</i> may be:</p> <p><b>yes</b></p>
<p>Fully maximized</p>
<p><b>horz</b></p>
<p>Horizontally maximized</p>
<p><b>vert</b></p>
<p>Vertically maximized</p>
<p><b>no</b></p>
<p>Not maximized</p> <p><b>[Fullscreen]</b> {<i>bool</i>}</p>
<p>Application should start in fullscreen mode (fully maximized without any decorations).</p>
<p><b>[Close]</b> {<i>bool</i>}</p>
<p>Save settings on close. By default, application settings are not updated when a window is closed.</p>
<p><b>[Alpha]</b> {<i>value</i> [<i>value</i>]}</p>
<p>Set the alpha value for this window. If two values are given, they correspond to the focused and unfocused transparency, respectively. One number only will be used for both values. <i>value</i> is an integer between 0 and 255.</p> <h2>CLIENT PATTERNS</h2>
<p>A <i>pattern</i> looks like this</p>
<p><b>(</b>[<i>propertyname</i>[!]=]<i>regexp</i><b>)</b> ...</p>
<p>Match definitions are enclosed in parentheses <b>(</b>...<b>)</b>, and if no <i>propertyname</i> is given then <b>Name</b> is assumed. The <i>regexp</i> can contain any regular expression, or the special value <b>[current]</b>, which matches the corresponding value of the currently focused window. See <i><a href="/docs/linux/man/7-regex/">regex</a>(7)</i> for more information on acceptable regular expressions.</p>
<p><i>propertyname</i> is not case sensitive, whereas the <i>regexp</i> is.</p>
<p>If you specify multiple <b>(</b><b></b><i>pattern</i>) arguments, this implies an AND condition - All specified patterns must match.</p>
<p>You can use <b>=</b> to test for equality or <b>!=</b> to test for inequality.</p>
<p>The following values are accepted for <i>propertyname</i></p> <p><b>Name</b></p>
<p>A string, corresponding to the CLASSNAME property (The first field of WM_CLASS from the output of the <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b> utility).</p>
<p><b>Class</b></p>
<p>A string, corresponding to the CLASSCLASS property (The second field of WM_CLASS from the output of the <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b> utility).</p>
<p><b>Title</b></p>
<p>A string, corresponding to the window title (WM_NAME from <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b>).</p>
<p><b>Role</b></p>
<p>A string, corresponding to the ROLE property (WM_WINDOW_ROLE from <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b>).</p>
<p><b>Transient</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is transient (typically, a popup dialog) or not.</p>
<p><b>Maximized</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is maximized or not.</p>
<p><b>MaximizedHorizontal</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is maximized horizontally or not.</p>
<p><b>MaximizedVertical</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is maximized vertically or not.</p>
<p><b>Minimized</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is minimized (iconified) or not.</p>
<p><b>Fullscreen</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is fullscreen or not.</p>
<p><b>Shaded</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is shaded or not.</p>
<p><b>Stuck</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is sticky (on all workspaces) or not.</p>
<p><b>FocusHidden</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window has asked to be left off the focus list (or, the alt-tab list), or not.</p>
<p><b>IconHidden</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window has asked to be left off the icon list (or, the taskbar), or not.</p>
<p><b>Urgent</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window has the urgent hint set.</p>
<p><b>Workspace</b></p>
<p>A number corresponding to the workspace number to which the window is attached. The first workspace here is <b>0</b>. You may also use <b>[current]</b> to match the currently visible workspace.</p>
<p><b>WorkspaceName</b></p>
<p>A string corresponding to the name of the workspace to which the window is attached.</p>
<p><b>Head</b></p>
<p>The number of the display head to which the window is attached. You may match this against the special value <b>[mouse]</b> which refers to the head where the mouse pointer currently resides.</p>
<p><b>Layer</b></p>
<p>The string name of the window’s layer, which is one of <b>AboveDock</b>, <b>Dock</b>, <b>Top</b>, <b>Normal</b>, <b>Bottom</b>, <b>Desktop</b></p>
<p><b>Screen</b></p>
<p>The number of the currently used <i>screen</i>. If the setup of the running xserver involves independent screens (<i>not Xinerama</i>), the $DISPLAY environment contains something like <i>:0.1</i> or <i>:1.0</i>. The part after the dot (<i>.</i>) is the number of the screen.</p>
<p><b>@XPROP</b></p>
<p>A string, corresponding to any xproperty (Use either the <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b> utility or the <i>SetXProp</i> command to set a xproperty to a window)</p> <p><b>Matches any windows with the CLASSNAME of &quot;xterm&quot;</b>.</p>
 <pre>(xterm)</pre> <p><b>Matches any windows with the same CLASSNAME as the currently focused window</b>.</p>
 <pre>(Name=[current])</pre> <p><b>Matches any windows on the same head as the mouse but on a different layer than the currently focused window</b>.</p>
 <pre>(Head=[mouse]) (Layer!=[current])</pre> <p><b>Matches any windows having a xproperty named FOO with &quot;bar&quot; in it</b>.</p>
 <pre>(@FOO=.*bar.*)</pre>  <h2>FILES</h2>
<p><b>~/.fluxbox/apps</b></p>
<p>This is the default location for the application settings.</p> <h2>RESOURCES</h2>
<p><b>session.appsFile:</b> <i>location</i></p>
<p>This may be set to override the location of the application settings.</p> <h2>EXAMPLES</h2>
<p>Here are some interesting and/or useful examples you can do with your apps file.</p>
 <pre># Put the first two windows which end with 'term' on workspace 1
[app] (name=.*[tT]erm) {2}
  [Workspace]   {1}
[end]
# Center kate with a specific size, and update these values when the window is
# closed.
[app] (name=kate)
  [Dimensions]  {1022 747}
  [Position]    (CENTER) {0 0}
  [Close]       {yes}
[end]
# When starting konqueror, jump to workspace 1 first and start it there.
[app] (name=konqueror)
  [Workspace]   {1}
  [Jump]        {yes}
[end]
# start all aterm without decorations
[app] (name=aterm)
  [Deco]        {NONE}
[end]
# a group with the gimp dock and toolbox
# appears on layer 4 (bottom)
[group]
  [app] (name=gimp) (role=gimp-dock)
  [app] (name=gimp) (role=gimp-toolbox)
  [Layer]       {4}
[end]</pre> <h2>AUTHORS</h2>
<p>•Jim Ramsay &lt;i.am at jimramsay com&gt; (&gt;fluxbox-1.0.0)</p>

<p>•Curt Micol &lt;asenchi at asenchi com&gt; (&gt;fluxbox-0.9.11)</p>

<p>•Tobias Klausmann &lt;klausman at users sourceforge net&gt; (⟨fluxbox-0.9.11)</p>

<p>•Grubert &lt;grubert at users sourceforge net&gt; (fluxbox)</p>

<p>•Matthew Hawkins &lt;matt at mh dropbear id au&gt; (blackbox)</p>

<p>•Wilbert Berendsen &lt;wbsoft at xs4all nl&gt; (blackbox)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) <a href="/docs/linux/man/1-xprop/">xprop</a>(1) <a href="/docs/linux/man/7-regex/">regex</a>(7)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>
