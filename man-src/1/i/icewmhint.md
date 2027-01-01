---
title: "icewmhint(1)"
name: "icewmhint"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icewmhint/"
description: "icewmhint – Specifies which functions are disabled or enabled (0/1) for windows with CLASS.INSTANCE."
---

<h3>NAME</h3>
<p>icewmhint - set IceWM hints by window class and instance</p> <h3>SYNOPSIS</h3>
<p><b>icewmhint</b> <i>CLASS</i><b>.</b><i>INSTANCE</i> <i>OPTION</i> <i>VALUE</i> ...</p> <h3>DESCRIPTION</h3>
<p><b>icewmhint</b> is a utility for passing IceWM hints to <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1). <b>icewm</b> uses these hints for the first <i>X11 client</i> which is subsequently started. They take precedence over hints from the <b>icewm-winoptions</b>(1) file.</p>
<p>A hint is a triplet consisting of a <i>class.instance</i>, an <i>IceWM winoption</i> and its value. Multiple hints can be given per invocation of <b>icewmhint</b>.</p>
<p>The hints are communicated over the &quot;_ICEWM_WINOPTHINT&quot; property on the root window. <b>icewmhint</b> appends hints to this property, while <b>icewm</b> removes the property after reading it.</p> <h3>OPTIONS</h3>
<p><b>icewmhint</b> recognizes the following options:</p> <h3>COMMAND OPTIONS</h3>
<p>Only one command option can be specified per invocation. If no command option is specified, argument parsing and processing is performed.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief usage statement to <i>stdout</i> and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version to <i>stdout</i> and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions to <i>stdout</i> for the program and exit.</dd>
</dl> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-d</b>, <b>--display</b>=<i>DISPLAY</i></dt> 
<dd>Specifies the X11 DISPLAY. If unspecified, defaults to <b>$DISPLAY</b><b></b>.</dd>
</dl> <h3>ARGUMENTS</h3>
<p>The following three arguments are required for each hint.</p>
<dl> 
<dt><i>CLASS</i><b>.</b><i>INSTANCE</i></dt> 
<dd>Specifies the ICCCM 2.0 <b>WM_CLASS</b> property in terms of resource class and resource name separated by a period (&quot;.&quot;). For example: &quot;XTerm.xterm&quot;. Just the resource class or resource name without a dot is also acceptable, like &quot;XTerm&quot; or &quot;xterm&quot;.</dd> 
<dt><i>OPTION</i></dt> 
<dd>Specifies the <i>OPTION</i> to affect.</dd> 
<dt><i>VALUE</i></dt> 
<dd>Gives the <i>VALUE</i> for the option.</dd>
</dl>
<p>Multiple hints can be given.</p> <h3>GENERAL OPTION ARGUMENTS</h3>
<dl> 
<dt><b>icon</b> <i>NAME</i></dt> 
<dd>Specifies the icon name for windows of <i>CLASS</i><b>.</b><i>INSTANCE</i>. <i>NAME</i> should be the name of the icon. <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) will use its usual method to locate the icon. The default is the name provided by window manager hints.</dd> 
<dt><b>workspace</b> <i>WORKSPACE</i></dt> 
<dd>Specifies the workspace on which a window of <i>CLASS</i><b>.</b><i>INSTANCE</i> will be initially placed. The default is the current workspace. <i>WORKSPACE</i> should be a workspace number counting from 0.</dd> 
<dt><b>geometry</b> <i>GEOMETRY</i></dt> 
<dd>Specifies the initial geometry for windows of the given <i>CLASS</i><b>.</b><i>INSTANCE</i>. <i>GEOMETRY</i> must be a geometry that can be parsed by <b><a href="/docs/linux/man/3-xparsegeometry/">XParseGeometry</a></b>(3). The default is the geometry provided by window manager hints.</dd> 
<dt><b>order</b> <i>NUMBER</i></dt> 
<dd>The sorting order of task buttons and tray icons. The default value is zero. Increasing positive values go farther right, while decreasing negative values go farther left. The order option applies to the task pane, the tray pane and the system tray.</dd> 
<dt><b>opacity</b> <i>NUMBER</i></dt> 
<dd>Set the _NET_WM_WINDOW_OPACITY property if <i>NUMBER</i> is a value between 1 and 100. <i>NUMBER</i> is interpreted as percentage of maximum opaqueness.</dd> 
<dt><b>layer</b> {<i>LAYER</i>|<i>NUMBER</i>}</dt> 
<dd>This command option specifies the layer to be associated with a <i>CLASS</i><b>.</b><i>INSTANCE</i>. The default is the &quot;Normal&quot; layer. <i>VALUE</i> is either a layer number or a symbolic layer name. Symbolic layer names are:  <pre>    Desktop     (0)  Desktop window.
    Below       (2)  Below the default layer.
    Normal      (4)  Default layer for windows.
    OnTop       (6)  Above the default layer.
    Dock        (8)  Docked windows at edge of screen.
    AboveDock  (10)  Windows above the dock.
    Menu       (12)  The layer for menu's.
    Fullscreen (14)  When fullscreen and focused.
    AboveAll   (15)  Always above anything.
    </pre> </dd> 
<dt><b>tray</b> {<b>Ignore</b>|<b>Minimized</b>|<b>Exclusive</b>|<i>NUMBER</i>}</dt> 
<dd>Specifies the tray handling to be applied to windows with <i>CLASS</i><b>.</b><i>INSTANCE</i>. This option is specific to <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) and sets the &quot;_ICEWM_TRAY&quot; property associated with the window. The default is &quot;Ignore&quot;. <i>VALUE</i> can be an option number or a symbolic name as follows:  <pre>    Ignore     (0)  only in task list.
    Minimized  (1)  icon in tray, task list unminimized.
    Exclusive  (2)  only in tray, not in task list.
    </pre> </dd> 
<dt><b>frame</b> <i>label</i> (default: none)</dt> 
<dd>All windows with the same frame label become tabs in a single frame.</dd>
</dl> <h3>FUNCTION OPTION ARGUMENTS</h3>
<p>Specifies which functions are disabled or enabled (0/1) for windows with <i>CLASS</i><b>.</b><i>INSTANCE</i>. All functions have a default value of enabled (1) unless overridden by the application. The Motif-like functions are as follows:</p>

<pre>    fClose     can be closed:        (default: 1).
    fHide      can be hidden:        (default: 1).
    fMaximize  can be maximized:     (default: 1).
    fMinimize  can be minimized:     (default: 1).
    fMove      can be moved:         (default: 1).
    fResize    can be resized:       (default: 1).
    fRollup    can be shaded:        (default: 1).
</pre> <h3>DECOR OPTION ARGUMENTS</h3>
<p>Specifies which decorations are disabled or enabled (0/1) for windows with <i>CLASS</i><b>.</b><i>INSTANCE</i>. All decor options have a default value of enabled (1) unless overridden by the application. The Motif-like decorations are as follows:</p>

<pre>    dBorder    has border:           (default: 1).
    dClose     has close button:     (default: 1).
    dDepth     has depth button:     (default: 1).
    dHide      has hide button:      (default: 1).
    dMaximize  has maximize button:  (default: 1).
    dMinimize  has minimize button:  (default: 1).
    dResize    has resize grips:     (default: 1).
    dRollup    has shade button:     (default: 1).
    dSysMenu   has window menu:      (default: 1).
    dTitleBar  has title bar:        (default: 1).
</pre> <h3>FEATURE OPTION ARGUMENTS</h3>
<p>Specifies which advanced features to be enabled/disabled (1/0) for windows with <i>CLASS</i><b>.</b><i>INSTANCE</i>. All advanced features have a default value of disabled (0) unless overridden by the application. The advanced features are as follows:</p>

<pre>    allWorkspaces             on all workspaces.
    appTakesFocus             let application take focus.
    doNotCover                limits workspace if sticky.
    doNotFocus                do not focus.
    doNotManage               do not manage.
    forcedClose               no close dialog.
    fullKeys                  provided more keys.
    ignoreNoFocusHint         focus even no-input.
    ignorePagerPreview        do not show in pager preview.
    ignorePositionHint        place automatically.
    ignoreQuickSwitch         not on quick switch.
    ignoreTaskBar             not on task bar.
    ignoreUrgentHint          ignore urgent hints.
    ignoreWinList             not on window list.
    ignoreActivationMessages  only user can focus window.
    ignoreOverrideRedirect    ignore the override redirect flag.
    ignoreUserTime:           ignore wm_user_time and startup_id.
    noFocusOnAppRaise         no focus on raise.
    noFocusOnMap              do not focus when mapped.
    noIgnoreTaskBar           on task bar.
    startClose                close the window immediately.
    startFullscreen           start full screen.
    startMaximized            start maximized.
    startMaximizedHorz        start maximized horizontal.
    startMaximizedVert        start maximized vertical.
    startMinimized            start minimized.
</pre> <h3>EXAMPLE</h3>
<pre>    # Here is how to preload an invisible background process of chromium
    # on the fourth workspace which is only visible on the Window List.
    icewmhint Chromium-browser startMinimized 1 \
              Chromium-browser workspace 3 \
              Chromium-browser ignorePagerPreview 1 \
              Chromium-browser ignorePositionHint 1 \
              Chromium-browser ignoreTaskBar 1 \
              Chromium-browser ignoreQuickSwitch 1 \
              Chromium-browser ignoreUrgentHint 1 \
              Chromium-browser noFocusOnAppRaise 1
    chromium
</pre> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
