---

title: "xfce4-terminal(1)"
name: "xfce4-terminal"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfce4-terminal/"
description: "xfce4-terminal – A Terminal emulator for X"
---

<p>xfce4-terminal – A Terminal emulator for X</p> <h2>SYNOPSIS</h2>
<pre><code>xfce4-terminal [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>xfce4-terminal is what is known as an X terminal emulator, often referred to as terminal or shell. It provides an equivalent to the old-fashioned text screen on your desktop, but one which can easily share the screen with other graphical applications. Windows users may already be familiar with the MS-DOS Prompt utility, which has the analogous function of offering a DOS command-line under Windows, though one should note that the UNIX CLI offer far more power and ease of use than does DOS.</p>
<p>xfce4-terminal emulates the xterm application developed by the X Consortium. In turn, the xterm application emulates the DEC VT102 terminal and also supports the DEC VT220 escape sequences. An escape sequence is a series of characters that start with the Esc character. xfce4-terminal accepts all of the escape sequences that the VT102 and VT220 terminals use for functions such as to position the cursor and to clear the screen.</p> <h2>OPTIONS</h2> <h3>Option Summary</h3>
<p>Here is a summary of all the options, grouped by type. Explanations are in the following sections.</p>
<p>General Options</p>
<p><b>-h</b>, <b>--help</b>; <b>-V</b>, <b>--version</b>; <b>--disable-server</b>; <b>--color-table</b>; <b>--preferences</b>; <b>--default-display=</b><b></b><i>display</i>; <b>--default-working-directory=</b><b></b><i>directory</i></p>
<p>Window or Tab Separators</p>
<p><b>--tab</b>; <b>--window</b></p>
<p>Tab Options</p>
<p><b>-x</b>, <b>--execute</b>; <b>-e</b>, <b>--command=</b><b></b><i>command</i>; <b>-T</b>, <b>--title=</b><b></b><i>title</i>; <b>--dynamic-title-mode=</b><b></b><i>mode</i>; <b>--initial-title=</b><b></b><i>title</i>; <b>--working-directory=</b><b></b><i>directory</i>; <b>-H</b>, <b>--hold</b>; <b>--active-tab</b>; <b>--color-text=</b><b></b><i>color</i>; <b>--color-bg=</b><b></b><i>color</i></p>
<p>Window Options</p>
<p><b>--display=</b><b></b><i>display</i>; <b>--drop-down</b>; <b>--geometry=</b><b></b><i>geometry</i>; <b>--role=</b><b></b><i>role</i>; <b>--startup-id=</b><b></b><i>string</i>; <b>-I, --icon=</b><b></b><i>icon</i>; <b>--fullscreen</b>; <b>--maximize</b>; <b>--minimize</b>; <b>--show-menubar</b>, <b>--hide-menubar</b>; <b>--show-borders</b>, <b>--hide-borders</b>; <b>--show-toolbar</b>, <b>--hide-toolbar</b>; <b>--show-scrollbar</b>, <b>--hide-scrollbar</b>; <b>--font=</b><b></b><i>font</i>; <b>--zoom=</b><b></b><i>zoom</i>; <b>--class=</b><b></b><i>class</i></p> <h3>General Options</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>List the various command line options supported by xfce4-terminal and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information and exit.</p>
<p><b>--disable-server</b></p>
<p>Do not register with the D-BUS session message bus. Run this terminal in its own process.</p>
<p><b>--color-table</b></p>
<p>Echo the color codes.</p>
<p><b>--preferences</b></p>
<p>Open the xfce4-terminal preferences window.</p>
<p><b>--default-display=</b><b></b><i>display</i></p>
<p>Default X display to use.</p>
<p><b>--default-working-directory=</b><b></b><i>directory</i></p>
<p>Set <i>directory</i> as the default working directory for the terminal.</p> <h3>Window or Tab Separators</h3>
<p><b>--tab</b></p>
<p>Open a new tab in the last specified window. More than one of these options can be provided, each opening an additional tab.</p>
<p><b>--window</b></p>
<p>Open a new window containing one tab. More than one of these options can be provided.</p>
<p>If there is an active window, the last specified window is that window until a --window option is encountered at which point that new window is the last specified window.</p>
<p>If there is no active window, the last specified window is the window created by xfce4-terminal until a --window option is encountered at which point that new window is the last specified window.</p>
<p>These options can be combined with --drop-down.</p> <h3>Tab Options</h3>
<p><b>-x</b>, <b>--execute</b></p>
<p>Execute the remainder of the command line inside the terminal.</p>
<p><b>-e</b>, <b>--command=</b><b></b><i>command</i></p>
<p>Execute <i>command</i> inside the terminal.</p>
<p><b>-T</b>, <b>--title=</b><b></b><i>title</i></p>
<p>Set <i>title</i> as the window title for the terminal (ignores dynamically-set title).</p>
<p><b>--dynamic-title-mode=</b><b></b><i>mode</i></p>
<p>Set <i>mode</i> as the dynamically-set title mode for the terminal, one of: 'replace', 'before', 'after', 'none'.</p>
<p><b>--initial-title=</b><b></b><i>title</i></p>
<p>Set <i>title</i> as the initial window title for the terminal (respects dynamically-set title).</p>
<p><b>--working-directory=</b><b></b><i>directory</i></p>
<p>Set <i>directory</i> as the working directory for the terminal.</p>
<p><b>-H</b>, <b>--hold</b></p>
<p>Causes the terminal to be kept around after the child command has terminated.</p>
<p><b>--active-tab</b></p>
<p>Makes the terminal active: useful when a terminal window contains multiple tabs.</p>
<p><b>--color-text=</b><b></b><i>color</i></p>
<p>Set <i>color</i> as the text color for the terminal per the following specification: https://docs.gtk.org/gdk3/method.RGBA.parse.html</p>
<p><b>--color-bg=</b><b></b><i>color</i></p>
<p>Set <i>color</i> as the background color for the terminal per the following specification: https://docs.gtk.org/gdk3/method.RGBA.parse.html</p> <h3>Window Options</h3>
<p><b>--display=</b><b></b><i>display</i></p>
<p>X display to use for the last- specified window.</p>
<p><b>--drop-down</b></p>
<p>Will start the window in drop-down mode (also called a Quake-style terminal). This will only apply to the first window started with this option. It is advised to bind this to a shortcut in the keyboard preferences.</p>
<p><b>--geometry=</b><b></b><i>geometry</i></p>
<p>Sets the geometry of the last-specified window to <i>geometry</i>. Read <b><a href="/docs/linux/man/7-x/">X</a></b>(7) for more information on how to specify window geometries.</p>
<p><b>--role=</b><b></b><i>role</i></p>
<p>Sets the window role of the last-specified window to <i>role</i>. Applies to only one window and can be specified once for each window you create from the command line. The <i>role</i> is a unique identifier for the window to be used when restoring a session.</p>
<p><b>--startup-id=</b><b></b><i>string</i></p>
<p>Specifies the startup notification id for the last-specified window. Used internally to forward the startup notification id when using the D-BUS service.</p>
<p><b>-I, --icon=</b><b></b><i>icon</i></p>
<p>Set the terminal's icon as an icon name or filename.</p>
<p><b>--fullscreen</b></p>
<p>Set the last-specified window into fullscreen mode; applies to only one window; can be specified once for each window you create from the command line.</p>
<p><b>--maximize</b></p>
<p>Set the last-specified window into maximized mode; applies to only one window; can be specified once for each window you create from the command line.</p>
<p><b>--minimize</b></p>
<p>Set the last-specified window into minimized mode; applies to only one window; can be specified once for each window you create from the command line.</p>
<p><b>--show-menubar</b></p>
<p>Turn on the menubar for the last-specified window. Can be specified once for each window you create from the command line.</p>
<p><b>--hide-menubar</b></p>
<p>Turn off the menubar for the last-specified window. Can be specified once for each window you create from the command line.</p>
<p><b>--show-borders</b></p>
<p>Turn on the window decorations for the last-specified window. Applies to only one window. Can be specified once for each window you create from the command line.</p>
<p><b>--hide-borders</b></p>
<p>Turn off the window decorations for the last-specified window. Applies to only one window. Can be specified once for each window you create from the command line.</p>
<p><b>--show-toolbar</b></p>
<p>Turn on the toolbar for the last-specified window. Applies to only one window. Can be specified once for each window you create from the command line.</p>
<p><b>--hide-toolbar</b></p>
<p>Turn off the toolbar for the last-specified window. Applies to only one window. Can be specified once for each window you create from the command line.</p>
<p><b>--show-scrollbar</b></p>
<p>Turn on the scrollbar for the last-specified window. Scrollbar position is taken from the settings; if position is None, the default position is Right side. Applies to only one window. Can be specified once for each window you create from the command line.</p>
<p><b>--hide-scrollbar</b></p>
<p>Turn off the scrollbar for the last-specified window. Applies to only one window. Can be specified once for each window you create from the command line.</p>
<p><b>--font=</b><b></b><i>font</i></p>
<p>Set the terminal font.</p>
<p><b>--zoom=</b><b></b><i>zoom</i></p>
<p>Set the zoom level: the font size will be multiplied by this level. The range is from -7 to 7, default is 0. Each step multiplies the size by 1.2, i.e. level 7 is 3.5831808 (1.2^7) times larger than the default size.</p>
<p><b>--class=</b><b></b><i>class</i></p>
<p>Set the window manager class of all terminal windows. Controls window grouping in the panel. If a terminal instance is already open, requires <b>--disable-server</b> to be set.</p> <h2>EXAMPLES</h2>
<p>xfce4-terminal --geometry 80x40 --command mutt --tab --command mc</p>
<p>Opens a new terminal window with a geometry of 80 columns and 40 rows and two tabs in it, where the first tab runs <b>mutt</b> and the second tab runs <b>mc</b>.</p> <h2>ENVIRONMENT</h2>
<p>xfce4-terminal uses the Basedir Specification as defined on <b>Freedesktop.org</b>[1] to locate its data and configuration files. This means that file locations will be specified as a path relative to the directories described in the specification.</p>
<p><i>${XDG_CONFIG_HOME}</i></p>
<p>The first base directory to look for configuration files. By default this is set to ~/.config/.</p>
<p><i>${XDG_CONFIG_DIRS}</i></p>
<p>A colon separated list of base directories that contain configuration data. By default the application will look in ${sysconfdir}/xdg/. The value of <i>${sysconfdir}</i> depends on how the program was build and will often be /etc/ for binary packages.</p>
<p><i>${XDG_DATA_HOME}</i></p>
<p>The root for all user-specific data files. By default this is set to ~/.local/share/.</p>
<p><i>${XDG_DATA_DIRS}</i></p>
<p>A set of preference ordered base directories relative to which data files should be searched in addition to the <i>${XDG_DATA_HOME}</i> base directory. The directories should be separated with a colon.</p> <h2>FILES</h2>
<p>${XDG_CONFIG_HOME}/xfce4/terminal/accels.scm</p>
<p>This is the location of the keyboard shortcuts configuration file for xfce4-terminal. Editing this file allows one to modify or disable shortcuts for the supported actions.</p> <h2>BUGS</h2>
<p>Please report any bugs to https://gitlab.xfce.org/apps/xfce4-terminal/-/issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>Sergios - Anestis Kefalidis</b> &lt;sergioskefalidis@gmail.com&gt;</p>
<p>Developer</p>
<p><b>Igor Zakharov</b> &lt;f2404@yandex.ru&gt;</p>
<p>Developer</p>
<p><b>Nick Schermer</b> &lt;nick@xfce.org&gt;</p>
<p>Developer</p>
<p><b>Benedikt Meurer</b> &lt;benny@xfce.org&gt; <br/> Software developer, os-cillation, System development,</p>
<p>Developer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Freedesktop.org</dd>
</dl>
<p>http://freedesktop.org/</p>
