---
title: "fvwm3(1)"
name: "fvwm3"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3/"
description: "fvwm3 – F? Virtual Window Manager for X11"
---

<p>fvwm3 – F? Virtual Window Manager for X11</p> <h2>SYNOPSIS</h2>
<pre><code>fvwm3 [-c config-command] [-d displayname] [-f config-file] [-o logfile] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>Fvwm is a window manager for X11 optimised for speed.</p>
<p>Fvwm is intended to have a small memory footprint and is extremely customizable and extendible. A large <i>virtual desktop</i> and <i>multiple disjoint desktops</i> can be used separately or together. The virtual desktop pretends that the video screen is really quite large, and you can scroll around within the desktop. The multiple disjoint desktops pretend there are really several screens to work at, but each screen is completely unrelated to the others.</p>
<p>Fvwm provides <i>keyboard accelerators</i> that allow one to perform practically all window manager functions, including moving and resizing windows and operating the menus, using keyboard shortcuts.</p>
<p>Fvwm does not distinguish between configuration and action commands. Configuration commands typically set fonts, colors, menu contents, and key and mouse function bindings, while action commands do things like raising and lowering windows. Fvwm makes no such distinction and allows anything to be changed at any time.</p> <h2>OPTIONS</h2>
<p>These are the command line options that are recognized by fvwm:</p>
<p><b>-i</b> | <b>--clientid</b> <i>id</i></p>
<p>This option is used when fvwm is started by a session manager. Should not be used by a user.</p>
<p><b>-c</b> | <b>--cmd</b> <i>config-command</i></p>
<p>Causes fvwm to use <i>config-command</i> instead of '<b>Read</b> <i>config</i>' (or '<b>Read</b> <i>.fvwm2rc</i>') as its initialization command. (Note that up to 10 <b>-f</b> and <b>-c</b> parameters can be given, and they are executed in the order specified.)</p><p>Any module started by command line arguments is assumed to be a module that sends back config commands. All command line modules have to quit before fvwm proceeds on to the StartFunction and setting border decorations and styles. There is a potential deadlock if you start a module other than <b>FvwmPerl</b> but there is a timeout so fvwm eventually gets going.</p>
<p>As an example, starting the pager this way hangs fvwm until the timeout, but the following should work well:</p>  <pre>fvwm -c &quot;AddToFunc StartFunction I Module FvwmPager&quot;</pre> <p><b>-d</b> | <b>--display</b> <i>displayname</i></p>
<p>Manage the display called <i>displayname</i> instead of the name obtained from the environment variable <i>$DISPLAY</i>.</p>
<p><b>-f</b> <i>config-file</i></p>
<p>Causes fvwm to read <i>config-file</i> instead of <i>~/.fvwm/config</i> as its initialization file. <i>$FVWM_USERDIR</i> can also be used to change location of default user directory <i>~/.fvwm</i>.</p>
<p><b>-o</b> <i>logfile</i></p>
<p>Write log messages to <i>logfile</i>. If <i>logfile</i> is '-', log to the console. (Does not turn on logging, see the <b>-v</b> option.)</p>
<p><b>-h</b> | <b>--help</b></p>
<p>A short usage description is printed.</p>
<p><b>-r</b> | <b>--replace</b></p>
<p>Try to take over from a previously running wm. This does not work unless the other wm is ICCCM2 2.0 compliant.</p>
<p><b>-F</b> | <b>--restore</b> <i>state-file</i></p>
<p>This option is used when fvwm is started by a session manager. Should not be used by a user.</p>
<p><b>-V</b> | <b>--version</b></p>
<p>Prints the version of fvwm to <i>stderr</i>. Also prints an information about the compiled in features as stated at compiletime.</p>
<p><b>-C</b> | <b>--visual</b> <i>visual-class</i></p>
<p>Causes fvwm to use <i>visual-class</i> for the window borders and menus. <i>visual-class</i> can be &quot;StaticGray&quot;, &quot;GrayScale&quot;, &quot;StaticColor&quot;, &quot;PseudoColor&quot;, &quot;TrueColor&quot; or &quot;DirectColor&quot;.</p>
<p><b>-I</b> | <b>--visualid</b> <i>id</i></p>
<p>Causes fvwm to use <i>id</i> as the visual id for the window borders and menus. <i>id</i> can be specified as N for decimal or 0xN for hexadecimal. See man page of xdpyinfo for a list of supported visuals.</p>
<p><b>-l</b> | <b>--color-limit</b> <i>limit</i></p>
<p>Specifies a <i>limit</i> on the colors used in image, gradient and possibly simple colors used by fvwm. In fact, fvwm (and all the modules) uses a palette with at most <i>limit</i> colors. This option is only useful with screens that display 256 colors (or less) with a dynamic visual (PseudoColor, GrayScale or DirectColor). The default depends on your X server and how you run fvwm. In most case this default is reasonable. The <b>-l</b> option should be used only if you encounter problems with colors. By default, fvwm tries to detect large pre-allocated palettes. If such a palette is detected fvwm uses it and a priori the <b>-l</b> must not be used. Moreover, in this case the <b>-A</b> and <b>-S</b> options are forced. Note that XFree-4.2 pre-allocates 244 colors (if you use a driver with Render support) leaving only a few free colors. This may lead to some color problems (and nothing can be done). XFree-4.3 or better pre-allocate only 85 colors. If no pre-allocated palette is auto detected the defaults are as follow:</p><p>Display depth 8 (256 colors)</p>
 <pre>PseudoColor: 68 (4x4x4 color cube + 4 grey)
GrayScale: 64 regular grey
DirectColor: 32 (3x3x3 color cube + 5 grey)</pre> <p>Display depth 4 (16 colors)</p>
 <pre>PseudoColor: 10 (2x2x2 color cube + 2 grey)
GrayScale: 8 regular grey
DirectColor: 10 (2x2x2 color cube + 2 grey)</pre> <p>Note that if you use a private color map (i.e., fvwm is started with the <b>-C</b> or the <b>-I</b> options), then other defaults are used.</p>
<p>Now what to do if you encounter problems with colors? The first thing to do is to check if you really cannot run your X server with depth 15, 16 or better. Check your X server documentation. Note that some hardware can support two different depths on the same screen (typically depth 8 and depth 24). If depth 8 is the default, you can force fvwm to use the best depth by using the <b>-C</b> option with <i>TrueColor</i> as argument. So now we assume that you are forced to run in depth 8 with a dynamic visual because your hardware/driver cannot do better or because you need to use an application which needs to run under this mode (e.g., because this application needs read-write colors). What it should be understand is that you have only 256 colors and that all the applications which use the default color map must share these colors. The main problem is that there are applications which use a lot or even all the colors. If you use such application you may have no more free colors and some applications (which used only a few colors) may fail to start or are unusable. There are three things that can be done (and fvwm does not really play a particular role, all applications are concerned). The first is to run the applications which waste your (default) color map with a private color map. For example, run netscape with the -install option, run KDE or QT applications with the --cmap option, use the <b>-C</b> option for fvwm. The disadvantage of this method is that it is visually disturbing (see the <b>ColormapFocus</b> command for a better control of the color maps switching). The second method is to limit the number of colors that the applications use. Again, some applications have options to specify a given color limit. With fvwm you may try various values, 61 (a special &quot;visual&quot; palette), 56 (a 4x4x3 color cube plus 6 grey), 29 (a 3x3x3 color cube plus 2 grey), 10 or 9. Also, you may use the <b>-L</b> option. However, limiting the number of colors is not the definitive solution. The definitive solution is to try cause applications which use a lot of colors use the same colors. This is a difficult task as there are no formal standards for this goal. However, some toolkits as QT and GTK use color cubes as palettes. So, the idea is to configure your applications/toolkits to all use the same color cube. Moreover, you can use the colors in this color cube in your X resources configuration files and/or as arguments to colors options. Fvwm can use any color cube of the form RxGxB with 2 &lt;= R &lt;= 6, R = G, R-1 =&lt; B &lt;= R and B &gt;= 2. To get an RxGxB color cube give an argument to <b>-l</b> an integer c &gt;= R*G*B and &lt; (R+1)<b>(G+1)*B if B=R and &lt; R*G</b>(B+1) if B &lt; R (and different from 61). If c &gt; R*G*B, then some grey may be added to the color cube. You can use the <b>PrintInfo</b> <i>Colors</i> [<i>1</i>] command to get information on your fvwm colors setting. In particular, this command prints the palette used by fvwm in rgb format (the last integer gives the number of times fvwm has allocated the colors).</p> <p><b>-L</b> | <b>--strict-color-limit</b></p>
<p>If the screen displays 256 colors (or less) and has a dynamic visual, causes fvwm to use its palette for all the colors. By default, the palette is used only for images and gradients.</p>
<p><b>-P</b> | <b>--visual-palette</b></p>
<p>If the screen displays 256 colors (or less) and has a dynamic visual, this option causes fvwm to use a palette designed for limiting the &quot;visual&quot; color distance between the points of the palette. Moreover, for better color sharing, if possible colors with a name in the X rgb data base are used for defining the colors (with the hope that applications and images prefer to use named colors). If the <b>-l</b> option is not used this palette has 61 colors. This palette is also automatically selected if 61 or 9 is used as argument to the <b>-l</b> option.</p>
<p><b>-A</b> | <b>--allocate-palette</b></p>
<p>If the screen displays 256 colors (or less) and has a dynamic visual this option causes fvwm to allocate all the colors of its palette at start up for reserving these colors for future use. This option forces the <b>-static-palette</b> option. By default, fvwm allocates (reserves) a color in its palette only if it needs this color.</p>
<p><b>-S</b> | <b>--static-palette</b></p>
<p>If the screen displays 256 colors (or less) and has a dynamic visual this option causes fvwm to never free the colors in its palette. By default, when fvwm does not need a color any more it frees this color so that a new color can be used. This option may speed up image loading and save a few bits of memory.</p>
<p><b>--debug-stack-ring</b></p>
<p>Enables stack ring debugging. This option is only intended for internal debugging and should only be used by developers.</p>
<p><b>-v</b> | <b>--verbose</b></p>
<p>Enables debug logging. Writes in append mode to fvwm log file, which is ~/.fvwm/fvwm3-output.log by default. See ENVIRONMENT section on how to override this location on fvwm3 startup using <i>$FVWM_USERDIR</i> or <i>$FVWM3_LOGFILE</i> .</p><p>Logging can also be dynamically toggled on and off using signals:</p>
 <pre>SIGUSR1 : used as a signal to restart Fvwm
SIGUSR2 : used as a signal to toggle opening/closing debug log file</pre> <h2>ANATOMY OF A WINDOW</h2>
<p>Fvwm puts a decorative border around most windows. This border consists of a bar on each side and a small L-shaped section on each corner. There is an additional top bar called the title-bar which is used to display the name of the window. In addition, there are up to 10 title-bar buttons. The top, side, and bottom bars are collectively known as the side-bars. The corner pieces are called the frame.</p>
<p>With the built-in minimal configuration, dragging mouse button 1 in the frame or side-bars begins a resize operation on the window. Dragging mouse button 2 in the frame or side-bars begins a move operation. There are raise/lower operations bound to a single clicking on borders. Similarly for the window title.</p>
<p>Up to ten title-bar buttons may exist. Their use is completely user definable. One popular configuration uses one button on the left that is used to bring up a list of window options and two buttons on the right used to iconify and maximize the window. Another popular configuration adds a close button to the right. The number of title-bar buttons used depends on which ones have mouse actions bound to them. See the <b>Mouse</b> command.</p> <h2>THE VIRTUAL DESKTOP</h2>
<p>Fvwm provides multiple virtual desktops for users who wish to use them. The screen is a viewport onto a <i>desktop</i> which may be larger than the screen. Several distinct desktops can be accessed (concept: one desktop for each project, or one desktop for each application, when view applications are distinct). Since each desktop can be larger than the physical screen, divided into m by n <i>pages</i> which are each the size of the physical screen, windows which are larger than the screen or large groups of related windows can easily be viewed.</p>
<p>The (m by n) size (i.e. number of pages) of the virtual desktops can be changed any time, by using the <b>DesktopSize</b> command. All virtual desktops must be (are) the same size. The total number of distinct desktops does not need to be specified, but is limited to approximately 4 billion total. All windows on a range of desktops can be viewed in the <b>FvwmPager</b>, a miniature view of the desktops. The pager is an accessory program, called a module, which is not essential for the window manager to operate. Windows may also be listed using the <b>WindowList</b> command or the <b>FvwmIconMan</b> module.</p>
<p>Fvwm keeps the windows on the desktop in a layered stacking order; a window in a lower layer never obscures a window in a higher layer. The layer of a window can be changed by using the <b>Layer</b> command. The concept of layers is a generalization of the <i>StaysOnTop</i> flag of older fvwm versions. The <i>StaysOnTop</i> and <i>StaysPut</i> <b>Style</b> options are now implemented by putting the windows in suitable layers and the previously missing <i>StaysOnBottom</i> <b>Style</b> option has been added.</p>
<p><i>Sticky</i> windows are windows which transcend the virtual desktop by &quot;Sticking to the screen’s glass&quot;. They always stay put on the screen. This is convenient for things like clocks and xbiffs, so you only need to run one such gadget and it always stays with you. Icons can also be made to stick to the glass, if desired.</p>
<p>Window geometries are specified relative to the current viewport. That is:</p>
 <pre>xterm -geometry +0+0</pre> <p>creates a window in the upper left hand corner of the visible portion of the screen. It is permissible to specify geometries which place windows on the virtual desktop, but off the screen. For example, if the visible screen is 1000 by 1000 pixels, and the desktop size is 3x3, and the current viewport is at the upper left hand corner of the desktop, invoking:</p>
 <pre>xterm -geometry +1000+1000</pre> <p>places a window just off of the lower right hand corner of the screen. It can be found by moving the mouse to the lower right hand corner of the screen and waiting for it to scroll into view. A geometry specified as something like:</p>
 <pre>xterm -geometry -5-5</pre> <p>places the window’s lower right hand corner 5 pixels from the lower right corner of the visible portion of the screen. Not all applications support window geometries with negative offsets. Some applications place the window’s upper right hand corner 5 pixels above and to the left of the upper left hand corner of the screen; others may do just plain bizarre things.</p>
<p>There is a fvwm-specific extension to geometry strings which can also enforce the geometry is relative to the given screen. For example:</p>
 <pre>xterm -geometry +0+0@n</pre> <p>Where 'n' can be one of a RandR monitor name, or an assigned monitor number. For more details, see the RANDR SUPPORT section.</p>
<p>There are several ways to cause a window to map onto a desktop or page other than the currently active one. The geometry technique mentioned above (specifying x,y coordinates larger than the physical screen size), however, suffers from the limitation of being interpreted relative to the current viewport: the window may not consistently appear on a specific page, unless you always invoke the application from the same page.</p>
<p>A better way to place windows on a different page, screen or desk from the currently mapped viewport is to use the <i>StartsOnPage</i> or <i>StartsOnScreen</i> style specification (the successors to the older <i>StartsOnDesk</i> style) in your <i>config</i> file. The placement is consistent: it does not depend on your current location on the virtual desktop.</p>
<p>Some applications that understand standard Xt command line arguments and X resources, like xterm and xfontsel, allow the user to specify the start-up desk or page on the command line:</p>
 <pre>xterm -xrm &quot;*Desk:1&quot;</pre> <p>starts an xterm on desk number 1;</p>
 <pre>xterm -xrm &quot;*Page:3 2 1&quot;</pre> <p>starts an xterm two pages to the right and one down from the upper left hand page of desk number 3. Not all applications understand the use of these options, however. You could achieve the same results with the following lines in your <i>.Xdefaults</i> file:</p>
 <pre>XTerm*Desk: 1</pre> <p>or</p>
 <pre>XTerm*Page: 3 2 1</pre> <h2>RANDR MULTI-SCREEN SUPPORT</h2>
<p>Fvwm best supports multiple screens using the RandR X11 protocol. If fvwm isn’t built with the RandR protocol then the multi screen support is very limited, and it is suggested to rebuild with RandR. It is also recommended to use 'EdgeScroll 0 0' on multi-screen displays to avoid changing pages when moving the mouse between screens.</p>
<p>If Fvwm has been compiled with RandR support then it tracks the outputs (displays) which it finds. These outputs are stored by name, which can be found by running using the <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1) command.</p>
<p>When Fvwm detects monitors, it adds them to a tree with a defined order, and each monitor is assigned a number. That order is top-down, left-to-right, so for example, the following diagram illustrates a monitor layout and their assigned number.</p>
 <pre>A (0)
B (1)   C (2)    D (3)</pre> <p>Hence it is possible to then refer to the 2nd monitor and print its name via expansion variables as:</p>
 <pre>$[monitor.1.name]</pre> <p>Which would print the name, <b>B</b>.</p>
<p>In doing so, Fvwm tracks events from RandR, such as when a given output changes size, or has been added or removed.</p>
<p>These are controlled by <b>FvwmEvent</b>.</p> <h2>DESKTOP BEHAVIOUR</h2>
<p>Because Fvwm has the capability to track outputs, Fvwm can be told how to handle those. This is controlled via the <b>DesktopConfiguration</b> command. By default, Fvwm treats all outputs it finds as one large screen, although Fvwm can be told to treat screens independently of each other.</p> <h2>INITIALIZATION</h2>
<p>During initialization, fvwm searches for a configuration file which describes key and button bindings, and many other things. The format of these files is described later. Fvwm first searches for configuration files using the command</p>
 <pre>Read config</pre> <p>This looks for file <i>config</i> in <i>$FVWM_USERDIR</i> and <i>$FVWM_DATADIR</i> directories, as described in <b>Read</b>. If this fails more files are queried for backward compatibility. Here is the complete list of all file locations queried in the default installation (only the first found file is used):</p>
 <pre>$HOME/.fvwm/config
/usr/local/share/fvwm/config
$HOME/.fvwm/.fvwm2rc
$HOME/.fvwm2rc
/usr/local/share/fvwm/.fvwm2rc
/usr/local/share/fvwm/system.fvwm2rc
/etc/system.fvwm2rc</pre> <p>Please note, the last 5 locations are not guaranteed to be supported in the future.</p>
<p>If a configuration file is not found, the left mouse button, or</p>
<p>or</p>
<p>keys on the root window bring up menus and forms that can create a starting configuration file.</p>
<p>Fvwm sets two environment variables which are inherited by its children. These are <i>$DISPLAY</i> which describes the display on which fvwm is running. <i>$DISPLAY</i> may be <i>unix:0.0</i> or <i>:0.0</i>, which doesn’t work too well when passed through ssh to another machine, so <i>$HOSTDISPLAY</i> is set to a network-ready description of the display. <i>$HOSTDISPLAY</i> always uses the TCP/IP transport protocol (even for a local connection) so <i>$DISPLAY</i> should be used for local connections, as it may use Unix-domain sockets, which are faster.</p>
<p>If you want to start some applications or modules with fvwm, you can simply put</p>
 <pre>Exec app</pre> <p>or</p>
 <pre>Module FvwmXxx</pre> <p>into your <i>config</i>, but it is not recommended; do this only if you know what you are doing. It is usually important to start applications or modules after the entire config is read, because it contains styles or module configurations which can affect window appearance and functionality.</p>
<p>The standard way to start applications or modules on fvwm’s start up is to add them to an initialization function (usually <b>StartFunction</b> or <b>InitFunction</b>). This way they are only started after fvwm finishes to read and execute <i>config</i> file.</p>
<p>Fvwm has three special functions for initialization: <b>StartFunction</b>, which is executed on startups and restarts; <b>InitFunction</b> and <b>RestartFunction</b>, which are executed during initialization and restarts (respectively) just after StartFunction. These functions may be customized in a user’s <i>config</i> file using the <b>AddToFunc</b> command (described later) to start up modules, xterms, or whatever you’d like to have started by fvwm.</p>
<p>Fvwm has also a special exit function: <b>ExitFunction</b>, executed when exiting or restarting before actually quitting. It could be used to explicitly kill modules, etc.</p>
<p>If fvwm is run under a session manager, functions <b>SessionInitFunction</b> and <b>SessionRestartFunction</b> are executed instead of InitFunction and RestartFunction. This helps to define the user’s <i>config</i> file to be good for both running under a session manager and without it. Generally it is a bad idea to start xterms or other applications in &quot;Session*&quot; functions. Also someone can decide to start different modules while running under a session manager or not. For the similar purposes <b>SessionExitFunction</b> is used instead of ExitFunction.</p>
 <pre>DestroyFunc StartFunction
AddToFunc StartFunction
 + I Module FvwmPager * *
 + I Module FvwmButtons
DestroyFunc InitFunction
AddToFunc InitFunction
 + I Module FvwmBanner
 + I Module FvwmIconMan
 + I Exec xsetroot -solid cyan
 + I Exec xterm
 + I Exec netscape
DestroyFunc RestartFunction
AddToFunc RestartFunction
 + I Module FvwmIconMan
DestroyFunc SessionInitFunction
AddToFunc SessionInitFunction
 + I Module FvwmBanner
DestroyFunc SessionRestartFunction
AddToFunc SessionRestartFunction
 + I Nop</pre> <p>You do not need to define all special functions if some are empty. Also note, all these special functions may be emulated now using <b>StartFunction</b> and <b>ExitFunction,</b> like this:</p>
 <pre>DestroyFunc StartFunction
AddToFunc StartFunction
+ I Test (Init) Module FvwmBanner
+ I Module FvwmPager * *
+ I Test (Restart) Beep
DestroyFunc ExitFunction
AddToFunc ExitFunction
+ I Test (Quit) Echo Bye-bye
+ I KillModule MyBuggyModule
+ I Test (ToRestart) Beep</pre> <h2>COMPILATION OPTIONS</h2>
<p>Fvwm has a number of compile-time options. If you have trouble using a certain command or feature, check to see if support for it was included at compile time. Optional features are described in the <i>config.h</i> file that is generated during compilation.</p> <h2>ICONS AND IMAGES</h2>
<p>Fvwm can load <b>.xbm,</b> <b>.xpm,</b> <b>.png</b> and <b>.svg</b> images. <b>XBM</b> images are monochrome. Fvwm can always display <b>XBM</b> files. <b>XPM</b> and <b>PNG</b> formats are color images. SVG is a vector graphics image format. Compile-time options determine whether fvwm can display <b>XPM</b>, <b>PNG</b> or <b>SVG</b> icons and images. See the <i>INSTALL.fvwm</i> file for more information.</p>
<p>The related <b>SHAPE</b> compile-time option can make fvwm display spiffy shaped icons.</p> <h3>SVG rendering options</h3>
<p>SVG images are generated from (XML) text files. A really simple SVG file might look something like this:</p>
 <pre>&lt;svg width=&quot;120&quot; height=&quot;80&quot;&gt;
&lt;rect fill=&quot;red&quot;     width=&quot;40&quot; height=&quot;40&quot;  x=&quot;0&quot;   y=&quot;0&quot;  /&gt;
&lt;rect fill=&quot;lime&quot;    width=&quot;40&quot; height=&quot;40&quot;  x=&quot;40&quot;  y=&quot;0&quot;  /&gt;
&lt;rect fill=&quot;blue&quot;    width=&quot;40&quot; height=&quot;40&quot;  x=&quot;80&quot;  y=&quot;0&quot;  /&gt;
&lt;rect fill=&quot;cyan&quot;    width=&quot;40&quot; height=&quot;40&quot;  x=&quot;0&quot;   y=&quot;40&quot; /&gt;
&lt;rect fill=&quot;magenta&quot; width=&quot;40&quot; height=&quot;40&quot;  x=&quot;40&quot;  y=&quot;40&quot; /&gt;
&lt;rect fill=&quot;yellow&quot;  width=&quot;40&quot; height=&quot;40&quot;  x=&quot;80&quot;  y=&quot;40&quot; /&gt;
&lt;/svg&gt;</pre> <p>By default, SVG images are rendered as the image creator intended them to. But since SVG is a vector graphics format, the images can be rendered at any chosen size and rotation, e.g. making it possible to use the same icon file rendered at different sizes for the <i>Icon</i> and <i>MiniIcon</i> styles.</p>
<p>The rendering options are specified as a string appended to the SVG filename as follows:</p>
 <pre>_image.svg_:[!] [(1) _size_] [(2) _position_] [(3) _rotation_] [(4)
_scale_] ...
{empty}(1) [-]_width_{x}[-]_height_
{empty}(2) {- | +}_xpos_{- | +}_ypos_
{empty}(3) @[-]_angle_
{empty}(4) {* | }[-]_factor_[x | y]</pre> <p>The option string always starts with a colon (':') to separate it from the filename. An empty option string can skip this colon, but it might still be a good idea to include it to prevent ambiguity if the filename contains any colon.</p>
 <pre>filename_without_colon.svg
filename:with:colon.svg:</pre> <p>An exclamation point ('!') transposes the entire final image (including the rendering area), i.e. all the horizontal and all the vertical coordinates are swapped with each other.</p>
 <pre>image.svg:!</pre> <p><i>width</i> and <i>height</i> specifies the dimensions of the rendering area in pixels, i.e. the dimensions of the resulting image. The actual image is fitted to fill the entire rendering area.</p>
 <pre>image.svg:60x60</pre> <p>Use a <i>width</i> or <i>height</i> value of 0 to keep the aspect ratio.</p>
 <pre>image.svg:0x60
image.svg:60x0</pre> <p>A '-' before <i>width</i> mirrors the rendering area horizontally.</p>
 <pre>image.svg:-0x0</pre> <p>A '-' before <i>height</i> mirrors the rendering area vertically.</p>
 <pre>image.svg:0x-0</pre> <p><i>xpos</i> and <i>ypos</i> specifies a translation of the image in pixels. A positive <i>xpos</i> value moves the image to the right. A positive <i>ypos</i> value moves it down. Moving it partially outside of the rendering area results in a cropped image.</p>
 <pre>image.svg:-30-0
image.svg:-0+10
image.svg:-30+10</pre> <p><i>angle</i> specifies a rotation around the actual image center in degrees. This might result in a cropped image. A positive value rotates the image clockwise. Floating point values are recognized.</p>
 <pre>image.svg:@180
image.svg:@-90
image.svg:@30
image.svg:@57.3</pre> <p><i>factor</i> specifes a scaling of the actual image (not the rendering area). Scaling it up results in a cropped image. Floating point values are recognized. Division by zero is ignored. If <i>factor</i> is directly followed by a 'x' or a 'y', the scaling is horizontal or vertical respectively. Otherwise the scaling is uniform.</p>
 <pre>image.svg:*2
image.svg:/2
image.svg:/3x
image.svg:/2y</pre> <p>Scaling down a translated or rotated image can prevent cropping.</p>
 <pre>image.svg:@30*0.6</pre> <p>Repeated usage of translation, rotation, and scaling is allowed. Translation and rotation are additive. Scaling is multiplicative.</p>
 <pre>image.svg:*2/3
image.svg:/3x/2y</pre> <p>When combining affine transformations, the scaling is always done first, then the rotation, and finally the translation.</p>
 <pre>image.svg:-30+10@30/3x/2y</pre> <p>Use a negative scale <i>factor</i> to mirror the actual image.</p>
 <pre>image.svg:-30+10@30/-3x/2y</pre> <p>Mirroring of the rendering area is done after any scaling, rotation or translation of the image.</p>
 <pre>image.svg:-0x0-30+10@30/3x/2y</pre> <p>Transposing is done last of all, after everything else.</p>
 <pre>image.svg:!-0x0-30+10@30/3x/2y</pre> <h2>MODULES</h2>
<p>A module is a separate program which runs as a separate Unix process but transmits commands to fvwm to execute. Users can write their own modules to do any weird or bizarre manipulations without bloating or affecting the integrity of fvwm itself.</p>
<p>Modules must be spawned by fvwm so that it can set up two pipes for fvwm and the module to communicate with. The pipes are already open for the module when it starts and the file descriptors for the pipes are provided as command line arguments.</p>
<p>Modules can be spawned by fvwm at any time during the X session by use of the <b>Module</b> command. Modules can exist for the duration of the X session, or can perform a single task and exit. If the module is still active when fvwm is told to quit, then fvwm closes the communication pipes and waits to receive a SIGCHLD from the module, indicating that it has detected the pipe closure and has exited. If modules fail to detect the pipe closure fvwm exits after approximately 30 seconds anyway. The number of simultaneously executing modules is limited by the operating system’s maximum number of simultaneously open files, usually between 60 and 256.</p>
<p>Modules simply transmit commands to the fvwm command engine. Commands are formatted just as in the case of a mouse binding in the <i>config</i> setup file. Certain auxiliary information is also transmitted, as in the sample module <b>FvwmButtons</b>.</p>
<p>Please refer to the <b>Module Commands</b> section for details.</p> <h2>ICCCM COMPLIANCE</h2>
<p>Fvwm attempts to be ICCCM 2.0 compliant. Check <i></i> &lt;http://tronche.com/gui/x/icccm/&gt; for more info. In addition, ICCCM states that it should be possible for applications to receive any keystroke, which is not consistent with the keyboard shortcut approach used in fvwm and most other window managers. In particular you cannot have the same keyboard shortcuts working with your fvwm and another fvwm running within Xnest (a nested X server running in a window). The same problem exists with mouse bindings.</p>
<p>The ICCCM states that windows possessing the property</p>
 <pre>WM_HINTS(WM_HINTS):
Client accepts input or input focus: False</pre> <p>should not be given the keyboard input focus by the window manager. These windows can take the input focus by themselves, however. A number of applications set this property, and yet expect the window manager to give them the keyboard focus anyway, so fvwm provides a window style, <i>Lenience</i>, which allows fvwm to overlook this ICCCM rule. Even with this window style it is not guaranteed that the application accepts focus.</p>
<p>The differences between ICCCM 1.1 and 2.0 include the ability to take over from a running ICCCM 2.0 compliant window manager; thus</p>
 <pre>fvwm; vi ~/.fvwm/config; fvwm -replace</pre> <p>resembles the <b>Restart</b> command. It is not exactly the same, since killing the previously running wm may terminate your X session, if the wm was started as the last client in your <i>.Xclients</i> or <i>.Xsession</i> file.</p>
<p>Further additions are support for client-side colormap installation (see the ICCCM for details) and the urgency hint. Clients can set this hint in the WM_HINTS property of their window and expect the window manager to attract the user’s attention to the window. Fvwm has two re-definable functions for this purpose, &quot;UrgencyFunc&quot; and &quot;UrgencyDoneFunc&quot;, which are executed when the flag is set/cleared. Their default definitions are:</p>
 <pre>AddToFunc UrgencyFunc
 + I Iconify off
 + I FlipFocus
 + I Raise
 + I WarpToWindow !raise 5p 5p
AddToFunc UrgencyDoneFunc
 + I Nop</pre> <h2>EXTENDED WINDOW MANAGER HINTS</h2>
<p>Fvwm attempts to respect the extended window manager hints (ewmh or EWMH for short) specification: <i></i> &lt;https://specifications.freedesktop.org/wm-spec/wm-spec-1.3.html&gt; and some extensions of this specification.</p>
<p>This support is configurable with styles and commands. These styles and commands have EWMH as the prefix (so you can find them easily in this man page).</p>
<p>There is a new Context 'D' for the <b>Key</b>, <b>PointerKey</b>, <b>Mouse</b> commands. This context is for desktop applications (such as kdesktop and Nautilus desktop).</p>
<p>When a compliant taskbar asks fvwm to activate a window (typically when you click on a button which represents a window in such a taskbar), then fvwm calls the complex function <b>EWMHActivateWindowFunc</b> which by default is Iconify Off, Focus and Raise. You can redefine this function. For example:</p>
 <pre>DestroyFunc EWMHActivateWindowFunc
AddToFunc EWMHActivateWindowFunc I Iconify Off
+ I Focus
+ I Raise
+ I WarpToWindow 50 50</pre> <p>additionally warps the pointer to the center of the window.</p>
<p>The EWMH specification introduces the notion of Working Area. Without ewmh support the Working Area is the full visible screen (or all your screens if you have a multi head setup with RandR). However, compliant applications (such as a panel) can ask to reserve space at the edge of the screen. If this is the case, the Working Area is your full visible screen minus these reserved spaces. If a panel can be hidden by clicking on a button the Working Area does not change (as you can unhide the panel at any time), but the Dynamic Working Area is updated: the space reserved by the panel is removed (and added again if you pop up the panel). The Dynamic Working Area may be used when fvwm places or maximizes a window. To know if an application reserves space you can type &quot;xprop | grep _NET_WM_STRUT&quot; in a terminal and select the application. If four numbers appear then these numbers define the reserved space as explained in the <b>EwmhBaseStruts</b> command.</p> <h2>CONFIGURATION</h2> <h3>Configuration Files</h3>
<p>The configuration file is used to describe mouse and button bindings, colors, the virtual display size, and related items. The initialization configuration file is typically called <i>config</i> (or <i>.fvwm2rc</i>). By using the <b>Read</b> command, it is easy to read in new configuration files as you go.</p>
<p>Lines beginning with '#' are ignored by fvwm. Lines starting with '*' are expected to contain module configuration commands (rather than configuration commands for fvwm itself). Like in shell scripts embedded newlines in a configuration file line can be quoted by preceding them with a backslash. All lines linked in this fashion are treated as a single line. The newline itself is ignored.</p>
<p>Fvwm makes no distinction between configuration commands and action commands, so anything mentioned in the fvwm commands section can be placed on a line by itself for fvwm to execute as it reads the configuration file, or it can be placed as an executable command in a menu or bound to a mouse button or a keyboard key. It is left as an exercise for the user to decide which function make sense for initialization and which ones make sense for run-time.</p> <h3>Supplied Configuration</h3>
<p>A sample configuration file, is supplied with the fvwm distribution. It is well commented and can be used as a source of examples for fvwm configuration. It may be copied from <i>/usr/local/share/fvwm/config</i> file.</p>
<p>Alternatively, the built-in menu (accessible when no configuration file is found) has options to create an initial config file for the user.</p> <h2>FONTS</h2> <h3>Font names and font loading</h3>
<p>The fonts used for the text of a window title, icon titles, menus and geometry window can be specified by using the Font and IconFont <b>Style</b>, the Font <b>MenuStyle</b> and the <b>DefaultFont</b> commands. Also, all the Modules which use text have configuration command(s) to specify font(s). All these styles and commands take a font name as an argument. This section explains what is a font name for fvwm and which fonts fvwm loads.</p>
<p>First, you can use what we can call a usual font name, for example,</p>
 <pre>-adobe-courier-bold-r-normal--10-100-75-75-m-60-ISO8859-1
-adobe-courier-bold-r-normal--10-*
-*-fixed-medium-o-normal--14-*-ISO8859-15</pre> <p>That is, you can use an X Logical Font Description (XLFD for short). Then the &quot;first&quot; font which matches the description is loaded and used. This &quot;first&quot; font depends of your font path and also of your locale. Fonts which match the locale charset are loaded in priority order. For example with</p>
 <pre>-adobe-courier-bold-r-normal--10-*</pre> <p>if the locale charset is ISO8859-1, then fvwm tries to load a font which matches</p>
 <pre>-adobe-courier-bold-r-normal--10-*-ISO8859-1</pre> <p>with the locale charset ISO8859-15 fvwm tries to load</p>
 <pre>-adobe-courier-bold-r-normal--10-*-ISO8859-15.</pre> <p>A font name can be given as an extended XLFD. This is a comma separated list of (simple) XLFD font names, for example:</p>
 <pre>-adobe-courier-bold-r-normal--14-*,-*-courier-medium-r-normal--14-*</pre> <p>Each simple font name is tried until a matching font with the locale charset is found and if this fails each simple font name is tried without constraint on the charset.</p>
<p>More details on the XLFD can be found in the X manual page, the X Logical Font Description Conventions document (called xlfd) and the XLoadFont and XCreateFontSet manual pages. Some useful font utilities are: xlsfonts, xfontsel, xfd and xset.</p>
<p>If you have Xft support you can specify an Xft font name (description) of a true type (or Type1) font prefixed by &quot;xft:&quot;, for example:</p>
 <pre>&quot;xft:Luxi Mono&quot;
&quot;xft:Luxi Mono:Medium:Roman:size=14:encoding=iso8859-1&quot;</pre> <p>The &quot;first&quot; font which matches the description is loaded. This first font depends on the XftConfig configuration file with Xft1 and on the /etc/fonts/fonts.conf file with Xft2. One may read the Xft manual page and the fontconfig man page with Xft2. The first string which follows &quot;xft:&quot; is always considered as the family. With the second example Luxi Mono is the Family (Other XFree TTF families: &quot;Luxi Serif&quot;, &quot;Luxi Sans&quot;), Medium is the Weight (other possible weights: Light, DemiBold, Bold, Black), Roman is the slant or the style (other possibilities: Regular, Oblique, Italic) size specifies the point size (for a pixel size use pixelsize=), encoding allows for enforce a charset (iso8859-1 or iso10646-1 only; if no encoding is given the locale charset is assumed). An important parameter is &quot;minspace=bool&quot; where bool is True or False. If bool is False (the default?) Xft gives a greater font height to fvwm than if bool is True. This may modify text placement, icon and window title height, line spacing in menus and <b>FvwmIdent</b>, button height in some fvwm modules ...etc. With a LCD monitor you may try to add &quot;rgba=mode&quot; where mode is either rgb, bgr, vrgb or vbgr to enable subpixel rendering. The best mode depends on the way your LCD cells are arranged. You can pass other specifications in between &quot;:&quot;, as &quot;foundry=foundry_name&quot;, &quot;spacing=type&quot; where type can be monospace, proportional or charcell, &quot;charwidth=integer&quot;, &quot;charheight=integer&quot; or &quot;antialias=bool&quot; where bool is True or False. It seems that these parameters are not always taken in account.</p>
<p>To determine which Xft fonts are really loaded you can export XFT_DEBUG=1 before starting fvwm and take a look to the error log. With Xft2 you may use fc-list to list the available fonts. Anyway, Xft support is experimental (from the X and the fvwm point of view) and the quality of the rendering depends on number of parameters (the XFree and the freetype versions and your video card(s)).</p>
<p>After an Xft font name you can add after a &quot;;&quot; an XLFD font name (simple or extended) as:</p>
 <pre>xft:Verdana:pixelsize=14;-adobe-courier-bold-r-normal--14-*</pre> <p>then, if either loading the Xft font fails or fvwm has no Xft support, fvwm loads the font &quot;-adobe-courier-bold-r-normal—14-*&quot;. This allows for writing portable configuration files.</p> <h3>Font and string encoding</h3>
<p>Once a font is loaded, fvwm finds its encoding (or charset) using its name (the last two fields of the name). fvwm assumes that the strings which are displayed with this font use this encoding (an exception is that if an iso10646-1 font is loaded, then UTF-8 is assumed for string encoding). In a normal situation, (i) a font is loaded by giving a font name without specifying the encoding, (ii) the encoding of the loaded font is the locale encoding, and then (iii) the strings in the fvwm configuration files should use the locale encoding as well as the window and icon name. With Xft the situation is bit different as Xft supports only iso10646-1 and iso8859-1. If you do not specify one of these encodings in the Xft font name, then fvwm does strings conversion using (iii). Note that with multibyte fonts (and in particular with &quot;CJK&quot; fonts) for good text rendering, the locale encoding should be the charset of the font.</p>
<p>To override the previous rules, it is possible to specify the string encoding in the beginning of a font description as follow:</p>
 <pre>StringEncoding=enc:_full_font_name_</pre> <p>where <i>enc</i> is an encoding supported by fvwm (usually font name charset plus some unicode encodings: UTF-8, USC-2, USC-4 and UTF-16).</p>
<p>For example, you may use an iso8859-1 locale charset and have an <b>FvwmForm</b> in Russian using koi8-r encoding. In this case, you just have to ask <b>FvwmForm</b> to load a koi8-r font by specifying the encoding in the font name. With a multibyte language, (as multibyte font works well only if the locale encoding is the charset of the font), you should use an iso10646-1 font:</p>
 <pre>StringEncoding=jisx0208.1983-0:-*-fixed-medium-r-*-ja-*-iso10646-1</pre> <p>or</p>
 <pre>&quot;StringEncoding=jisx0208.1983-0:xft:Bitstream Cyberbit&quot;</pre> <p>if your <b>FvwmForm</b> configuration uses jisx0208.1983-0 encoding. Another possibility is to use UTF-8 encoding for your <b>FvwmForm</b> configuration and use an iso10646-1 font:</p>
 <pre>-*-fixed-medium-r-*-ja-*-iso10646-1</pre> <p>or</p>
 <pre>&quot;StringEncoding=UTF-8:xft:Bitstream Cyberbit&quot;</pre> <p>or equivalently</p>
 <pre>&quot;xft:Bitstream Cyberbit:encoding=iso10646-1&quot;</pre> <p>In general iso10646-1 fonts together with UTF-8 string encoding allows the display of any characters in a given menu, <b>FvwmForm</b> etc.</p>
<p>More and more, unicode is used and text files use UTF-8 encoding. However, in practice the characters used range over your locale charset. For saving memory (an iso10646-1 font may have a very large number of characters) or because you have a pretty font without an iso10646-1 charset, you can specify the string encoding to be UTF-8 and use a font in the locale charset:</p>
 <pre>StringEncoding=UTF-8:-*-pretty_font-*-12-*</pre> <p>In most cases, fvwm correctly determines the encoding of the font. However, some fonts do not end with valid encoding names. When the font name isn’t normal, for example:</p>
 <pre>-misc-fixed-*--20-*-my_utf8-36</pre> <p>you need to add the encoding after the font name using a slash as a delimiter. For example:</p>
 <pre>MenuStyle * Font -misc-fixed-*--20-*-my_utf8-36/iso10646-1</pre> <p>If fvwm finds an encoding, fvwm uses the iconv system functions to do conversion between encodings. Unfortunately, there are no standards. For conversion between iso8859-1 and UTF-8: a GNU system uses &quot;ISO-8859-1&quot; and other systems use &quot;iso881&quot; to define the converters (these two names are supported by fvwm). Moreover, in some cases it may be necessary to use machine specific converters. So, if you experience problems you can try to get information on your iconv implementation (&quot;man iconv&quot; may help) and put the name which defines the converter between the font encoding and UTF-8 at the end of the font name after the encoding hint and a / (another possible solution is to use GNU libiconv). For example use:</p>
 <pre>Style * Font -misc-fixed-*--14-*-iso8859-1/*/latin1</pre> <p>to use latin1 for defining the converter for the iso8859-1 encoding. The &quot;*&quot; in between the &quot;/&quot; says to fvwm to determine the encoding from the end of the font name. Use:</p>
 <pre>Style * Font \
-misc-fixed-*--14-*-local8859-6/iso8859-6/local_iso8859_6_iconv</pre> <p>to force fvwm to use the font with iso8859-6 as the encoding (this is useful for bi-directionality) and to use local_iso8859_6_iconv for defining the converters.</p> <h3>Font Shadow Effects</h3>
<p>Fonts can be given 3d effects. At the beginning of the font name (or just after a possible StringEncoding specification) add</p>
 <pre>Shadow=size [offset] [directions]]:</pre> <p><i>size</i> is a positive integer which specifies the number of pixels of shadow. <i>offset</i> is an optional positive integer which defines the number of pixels to offset the shadow from the edge of the character. The default offset is zero. <i>directions</i> is an optional set of directions the shadow emanates from the character. The <i>directions</i> are a space separated list of fvwm directions:</p>
<p><i>N</i>, <i>North</i>, <i>Top</i>, <i>t</i>, <i>Up</i>, <i>u</i>, <i>-</i></p>
<p><i>E</i>, <i>East</i>, <i>Right</i>, <i>r</i>, <i>Right</i>, <i>r</i>, <i>]</i></p>
<p><i>S</i>, <i>South</i>, <i>Bottom</i>, <i>b</i>, <i>Down</i>, <i>d</i>, <i>_</i></p>
<p><i>W</i>, <i>West</i>, <i>Left</i>, <i>l</i>, <i>Left</i>, <i>l</i>, <i>[</i></p>
<p><i>NE</i>, <i>NorthEast</i>, <i>TopRight</i>, <i>tr</i>, <i>UpRight</i>, <i>ur</i>, <i>^</i></p>
<p><i>SE</i>, <i>SouthEast</i>, <i>BottomRight</i>, <i>br</i>, <i>DownRight</i>, <i>dr</i>, <i>&gt;</i></p>
<p><i>SW</i>, <i>SouthWest</i>, <i>BottomLeft</i>, <i>bl</i>, <i>DownLeft</i>, <i>dl</i>, <i>v</i></p>
<p><i>NW</i>, <i>NorthWest</i>, <i>TopLeft</i>, <i>tl</i>, <i>UpLeft</i>, <i>ul</i>, <i>&lt;</i></p>
<p><i>C</i>, <i>Center</i>, <i>Centre</i>, <i>.</i></p>
<p>A shadow is displayed in each given direction. <i>All</i> is equivalent to all the directions. The default <i>direction</i> is <i>BottomRight</i>. With the <i>Center</i> direction, the shadow surrounds the whole string. Since this is a super set of all other directions, it is a waste of time to specify this along with any other directions.</p>
<p>The shadow effect only works with colorsets. The color of the shadow is defined by using the <i>fgsh</i> option of the <b>Colorset</b> command. Please refer to the <b>Colorsets</b> section for details about colorsets.</p>
<p>Note: It can be difficult to find the font, <i>fg</i>, <i>fgsh</i> and <i>bg</i> colors to make this effect look good, but it can look quite good.</p> <h2>BI-DIRECTIONAL TEXT</h2>
<p>Arabic and Hebrew text require bi-directional text support to be displayed correctly, this means that logical strings should be converted before their visual presentation, so left-to-right and right-to-left sub-strings are determined and reshuffled. In fvwm this is done automatically in window titles, menus, module labels and other places if the fonts used for displaying the text are of one of the charsets that require <i>bidi</i> (bi-directional) support. For example, this includes iso8859-6, iso8859-8 and iso10646-1 (unicode), but not other iso8859-* fonts.</p>
<p>This bi-directional text support is done using the <i>fribidi</i> library compile time option, see <i>INSTALL.fvwm</i>.</p> <h2>KEYBOARD SHORTCUTS</h2>
<p>Almost all window manager operations can be performed from the keyboard so mouse-less operation should be possible. In addition to scrolling around the virtual desktop by binding the <b>Scroll</b> command to appropriate keys, <b>Popup</b>, <b>Move</b>, <b>Resize</b>, and any other command can be bound to keys. Once a command is started the pointer is moved by using the up, down, left, and right arrows, and the action is terminated by pressing return. Holding down the Shift key causes the pointer movement to go in larger steps and holding down the control key causes the pointer movement to go in smaller steps. Standard emacs and vi cursor movement controls can be used instead of the arrow keys.</p> <h2>SESSION MANAGEMENT</h2>
<p>Fvwm supports session management according to the X Session Management Protocol. It saves and restores window position, size, stacking order, desk, stickiness, shadiness, maximizedness, iconifiedness for all windows. Furthermore, some global state is saved.</p>
<p>Fvwm doesn’t save any information regarding styles, decors, functions or menus. If you change any of these resources during a session (e.g. by issuing <b>Style</b> commands or by using various modules), these changes are lost after saving and restarting the session. To become permanent, such changes have to be added to the configuration file.</p> <h2>BOOLEAN ARGUMENTS</h2>
<p>A number of commands take one or several boolean arguments. These take a few equivalent inputs: &quot;yes&quot;, &quot;on&quot;, &quot;true&quot;, &quot;t&quot; and &quot;y&quot; all evaluate to true while &quot;no&quot;, &quot;off&quot;, &quot;false&quot;, &quot;f&quot; and &quot;n&quot; evaluate to false. Some commands allow &quot;toggle&quot; too which means that the feature is disabled if it is currently enabled and vice versa.</p> <h2>BUILTIN KEY AND MOUSE BINDINGS</h2>
<p>The following commands are built-in to fvwm:</p>
 <pre>Key Help R A Popup MenuFvwmRoot
Key F1 R A Popup MenuFvwmRoot
Key Tab A M WindowList Root c c NoDeskSort
Key Escape A MC EscapeFunc
Mouse 1 R A Menu MenuFvwmRoot
Mouse 1 T   A FuncFvwmRaiseLowerX Move
Mouse 1 FS  A FuncFvwmRaiseLowerX Resize
Mouse 2 FST A FuncFvwmRaiseLowerX Move
AddToFunc FuncFvwmRaiseLowerX
+ I Raise
+ M $0
+ D Lower</pre> <p>The Help and F1 keys invoke a built-in menu that fvwm creates. This is primarily for new users that have not created their own configuration file. Either key on the root (background) window pops up an menu to help you get started.</p>
<p>The Tab key pressed anywhere with the Alt key (same as the key on PC keyboards) held down pop-ups a window list.</p>
<p>Mouse button 1 on the title-bar or side frame can move, raise or lower a window.</p>
<p>Mouse button 1 on the window corners can resize, raise or lower a window.</p>
<p>You can override or remove these bindings. To remove the window list binding, use this:</p>
 <pre>Key Tab A M -</pre> <h2>COMMAND EXECUTION</h2> <h3>Module and Function Commands</h3>
<p>If fvwm encounters a command that it doesn’t recognize, it checks to see if the specified command should have been</p>
 <pre>Function (rest of command)</pre> <p>or</p>
 <pre>Module (rest of command)</pre> <p>This allows complex functions or modules to be invoked in a manner which is fairly transparent to the configuration file.</p>
<p>Example: the <i>config</i> file contains the line</p>
 <pre>HelpMe</pre> <p>Fvwm looks for an fvwm command called &quot;HelpMe&quot;, and fails. Next it looks for a user-defined complex function called &quot;HelpMe&quot;. If no such function exists, fvwm tries to execute a module called &quot;HelpMe&quot;.</p> <h3>Delayed Execution of Commands</h3>
<p><b>Note</b>: There are many commands that affect look and feel of specific, some or all windows, like <b>Style</b>, <b>Mouse</b>, <b>Colorset</b>, <b>TitleStyle</b> and many others. For performance reasons such changes are not applied immediately but only when fvwm is idle, i.e. no user interaction or module input is pending. Specifically, new <b>Style</b> options that are set in a function are not applied until after the function has completed. This can sometimes lead to unwanted effects.</p>
<p>To force that all pending changes are applied immediately, use the <b>UpdateStyles</b>, <b>Refresh</b> or <b>RefreshWindow</b> commands.</p> <h2>QUOTING</h2>
<p>Quotes are required only when needed to make fvwm consider two or more words to be a single argument. Unnecessary quoting is allowed. If you want a quote character in your text, you must escape it by using the backslash character. For example, if you have a pop-up menu called &quot;Window-Ops&quot;, then you do not need quotes:</p>
 <pre>Popup Window-Ops</pre> <p>but if you replace the dash with a space, then you need quotes:</p>
 <pre>Popup &quot;Window Ops&quot;</pre> <p>The supported quoting characters are double quotes, single quotes and reverse single quotes. All three kinds of quotes are treated in the same way. Single characters can be quoted with a preceding backslash. Quoting single characters works even inside other kinds of quotes.</p> <h2>COMMAND EXPANSION</h2>
<p>Whenever an fvwm command line is executed, fvwm performs parameter expansion. A parameter is a '$' followed by a word enclosed in brackets ($[...]) or a single special character. If fvwm encounters an unquoted parameter on the command line it expands it to a string indicated by the parameter name. Unknown parameters are left untouched. Parameter expansion is performed before quoting. To get a literal '$' use &quot;$$&quot;.</p>
<p>If a command is prefixed with a '-' parameter expansion isn’t performed. This applies to the command immediately following the '-', in which the expansion normally would have taken place. When uesed together with other prefix commands it must be added before the other prefix.</p>
<p>Example:</p>
 <pre>Pick -Exec exec xmessage '$[w.name]'</pre> <p>opens an xmessage dialog with &quot;$[w.name]&quot; unexpanded.</p>
<p>The longer variables may contain additional variables inside the name, which are expanded before the outer variable.</p>
<p>In earlier versions of fvwm, some single letter variables were supported. It is deprecated now, since they cause a number of problems. You should use the longer substitutes instead.</p>
<p>Example:</p>
 <pre># Print the current desk number, horizontal page number
# and the window's class (unexpanded here, no window).
Echo $[desk.n] $[page.nx] $[w.class]</pre> <p>Note: If the command is called outside a window context, it prints &quot;$[w.class]&quot; instead of the class name. It is usually not enough to have the pointer over a window to have a context window. To force using the window with the focus, the <b>Current</b> command can be used:</p>
 <pre>Current Echo $[desk.n] $[page.nx] $[w.class]</pre> <p>The parameters known by fvwm are:</p>
<p>$$</p>
<p>A literal '$'.</p>
<p>$.</p>
<p>The absolute directory of the currently Read file. Intended for creating relative and relocatable configuration trees. If used outside of any read file, the returned value is '.'.</p>
<p>$0 to $9</p>
<p>The positional parameters given to a complex function (a function that has been defined with the <b>AddToFunc</b> command). &quot;$0&quot; is replaced with the first parameter, &quot;$1&quot; with the second parameter and so on. If the corresponding parameter is undefined, the &quot;$...&quot; is deleted from the command line.</p>
<p>$*</p>
<p>All positional parameters given to a complex function. This includes parameters that follow after &quot;$9&quot;.</p>
<p>$[<i>n</i>]</p>
<p>The <i>n</i>:th positional parameter given to a complex function, counting from 0. If the corresponding parameter is undefined, the &quot;$[<i>n</i>]&quot; is deleted from the command line. The parameter is expanded unquoted.</p>
<p>$[<i>n</i>-<i>m</i>]</p>
<p>The positional parameters given to a complex function, starting with parameter <i>n</i> and ending with parameter <i>m</i>. If all the corresponding parameters are undefined, the &quot;$[...]&quot; is deleted from the command line. If only some of the parameters are defined, all defined parameters are expanded, and the remaining silently ignored. All parameters are expanded unquoted.</p>
<p>$[<i>n</i>-]</p>
<p>All the positional parameters given to a complex function, starting with parameter <i>n</i>. If all the corresponding parameters are undefined, the &quot;$[...]&quot; is deleted from the command line. All parameters are expanded unquoted.</p>
<p>$[*]</p>
<p>All the positional parameters given to a complex function. This is equivalent of $[0-].</p>
<p>$[version.num]</p>
<p>The version number, like &quot;2.6.0&quot;.</p>
<p>$[version.info]</p>
<p>The version info, which contains the SHA of the latest commit (if compiled from git), or &quot;(relesaed)&quot; if a compiled from a release tarball.</p>
<p>$[version.line]</p>
<p>The first line printed by the --version command line option.</p>
<p>$[vp.x] $[vp.y] $[vp.width] $[vp.height]</p>
<p>Either coordinate or the width or height of the current viewport.</p>
<p>$[wa.x] $[wa.y] $[wa.width] $[wa.height]</p>
<p>Either coordinate or the width or height of the EWMH working area.</p>
<p>$[dwa.x] $[dwa.y] $[dwa.width] $[dwa.height]</p>
<p>Either coordinate or the width or height of the dynamic EWMH working area.</p>
<p>$[desk.count]</p>
<p>The number of desktops defined with the <b>DesktopName</b> command.</p>
<p>$[desk.n]</p>
<p>The current desk number.</p>
<p>$[desk.name&lt;n&gt;]</p>
<p>These parameters are replaced with the name of the desktop number &lt;n&gt; that is defined with the <b>DesktopName</b> command. If no name is defined, then the default name is returned.</p>
<p>$[desk.width] $[desk.height]</p>
<p>The width or height of the whole desktop, i.e. the width or height multiplied by the number of pages in x or y direction.</p>
<p>$[desk.pagesx] $[desk.pagesy]</p>
<p>The number of total pages in a desk in x or y direction. This is the same as the values set by <b>DesktopSize</b>.</p>
<p>$[page.nx] $[page.ny]</p>
<p>The current page numbers, by X and Y axes, starting from 0. <i>page</i> is equivalent to <i>area</i> in the GNOME terminology.</p>
<p>$[w.id]</p>
<p>The window-id (expressed in hex, e.g. 0x10023c) of the window the command was called for or &quot;$[w.id]&quot; if no window is associated with the command.</p>
<p>$[w.name] $[w.iconname] $[w.class] $[w.resource] $[w.visiblename] $[w.iconfile] $[w.miniiconfile] $[w.iconfile.svgopts] $[w.miniiconfile.svgopts]</p>
<p>The window’s name, icon name, resource class and resource name, visible name, file name of its icon or mini icon defined with the <i>Icon</i> or <i>MiniIcon</i> style (including the full path if the file was found on disk), and (if fvwm is compiled with SVG support) the icon or mini icon svg rendering options (including the leading colon), or unexpanded &quot;$[w.&lt;attribute&gt;]&quot; string if no window is associated with the command.</p><p>Note, the first 5 variables may include any kind of characters, so these variables are quoted. It means that the value is surrounded by single quote characters and any contained single quote is prefixed with a backslash. This guarantees that commands like:</p>
 <pre>Style $[w.resource] Icon norm/network.png</pre> <p>work correctly, regardless of any special symbols the value may contain, like spaces and different kinds of quotes.</p>
<p>In the case of the window’s visible name, this is the value returned from the literal title of the window shown in the titlebar. Typically this will be the same as $[w.name] once expanded, although in the case of using <i>IndexedWindowName</i> then this is more useful a distinction, and allows for referencing the specific window by its visible name for inclusion in things like <b>Style</b> commands.</p> <p>$[w.x] $[w.y] $[w.width] $[w.height]</p>
<p>Either coordinate or the width or height of the current window if it is not iconified. If no window is associated with the command or the window is iconified, the string is left as is.</p>
<p>$[w.pagex] $[w.pagey]</p>
<p>The X or Y page the window is on.</p>
<p>$[w.desk]</p>
<p>The number of the desk on which the window is shown. If the window is sticky the current desk number is used.</p>
<p>$[w.layer]</p>
<p>The layer of the window.</p>
<p>$[w.screen]</p>
<p>The screen name the window is on.</p>
<p>$[cw.x] $[cw.y] $[cw.width] $[cw.height]</p>
<p>These work like $[w.…] but return the geometry of the client part of the window. In other words: the border and title of the window is not taken into account.</p>
<p>$[i.x], $[it.x], $[ip.x] $[i.y], $[it.y], $[ip.y] $[i.width], $[it.width], $[ip.width] $[i.height], $[it.height], $[ip.height]</p>
<p>These work like $[w.…] but return the geometry of the icon ($[i.…]), the icon title ($[it.…]) or the icon picture ($[ip.…]).</p>
<p>$[pointer.x] $[pointer.y]</p>
<p>These return the position of the pointer on the screen. If the pointer is not on the screen, these variables are not expanded.</p>
<p>$[pointer.wx] $[pointer.wy]</p>
<p>These return the position of the pointer in the selected window. If the pointer is not on the screen, the window is iconified or no window is selected, these variables are not expanded.</p>
<p>$[pointer.cx] $[pointer.cy]</p>
<p>These return the position of the pointer in the client portion of the selected window. If the pointer is not on the screen, the window is shaded or iconified or no window is selected, these variables are not expanded.</p>
<p>$[pointer.screen]</p>
<p>The screen name the pointer is currently on.</p><p>This is deprecated; use $[monitor.current] instead.</p> <p>$[monitor.&lt;n&gt;.x], $[monitor.&lt;n&gt;.y], $[monitor.&lt;n&gt;.width], $[monitor.&lt;n&gt;.height], $[monitor.&lt;n&gt;.desk], $[monitor.&lt;n&gt;.pagex], $[monitor.&lt;n&gt;.pagey] $[monitor.primary], $[monitor.prev_primary], $[monitor.current], $[monitor.prev] $[monitor.output], $[monitor.number] $[monitor.count], $[monitor.&lt;n&gt;.prev_desk], $[monitor.&lt;n&gt;.prev_pagex], $[monitor.&lt;n&gt;.prev_pagey]</p>
<p>Returns information about the selected monitor. These can be nested, for example: $[monitor.$[monitor.primary].width]</p><p>&lt;n&gt; should be a valid <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1) output name.</p>
<p>&quot;x&quot; returns the monitor’s x position; &quot;y&quot; returns the monitor’s y position; &quot;width&quot; returns the monitor’s width (in pixels); &quot;height&quot; returns the monitor’s height (in pixels)</p>
<p>&quot;number&quot; returns the monitor’s position within the tree. See RANDR SUPPORT.</p>
<p>&quot;current&quot; is the same as the deprecated $[screen.pointer] variable; the monitor which has the mouse pointer.</p>
<p>&quot;prev&quot; returns the previously focused monitor, or the empty string if there isn’t one.</p>
<p>&quot;count&quot; returns the number of active monitors.</p>
<p>&quot;desk&quot; returns the current desk displayed on the referenced monitor.</p>
<p>&quot;pagex&quot; returns the X page on the referenced monitor.</p>
<p>&quot;pagey&quot; returns the Y page of the referenced monitor.</p>
<p>&quot;primary&quot; is the name of the output set as primary via <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1).</p>
<p>&quot;prev_primary&quot; is the name of the output which was the previous primary monitor.</p>
<p>&quot;prev_desk&quot; returns the previous desk on the referenced monitor.</p>
<p>&quot;prev_pagex&quot; returns the previous X page on the referenced monitor.</p>
<p>&quot;prev_pagey&quot; returns the previous Y page on the referenced monitor.</p> <p>$[screen]</p>
<p>The screen number fvwm is running on. Useful for setups with multiple screens.</p>
<p>$[screen.count]</p>
<p>The total number of screens detected.</p><p>This is deprecated; use $[monitor.count] instead.</p> <p>$[fg.cs&lt;n&gt;] $[bg.cs&lt;n&gt;] $[hilight.cs&lt;n&gt;] $[shadow.cs&lt;n&gt;] $[fgsh.cs&lt;n&gt;]</p>
<p>These parameters are replaced with the name of the foreground (fg), background (bg), hilight (hilight), shadow (shadow), or the font shadow (fgsh) color that is defined in colorset &lt;n&gt; (replace &lt;n&gt; with zero or a positive integer). For example &quot;$[fg.cs3]&quot; is expanded to the name of the foreground color of colorset 3 (in rgb:rrrr/gggg/bbbb form).</p><p>If .lighten&lt;p&gt; or .darken&lt;p&gt; is appended to the parameters, they are instead replaced with a color that is lighter or darker than the one defined in colorset &lt;n&gt; by a percentage value &lt;p&gt; (between 0 and 100). For example &quot;$[bg.cs3.lighten15]&quot; is expanded to the background color of colorset 3 and then lightened 15% (in rgb:rrrr/gggg/bbbb form).</p>
<p>If .hash is appened to the end the color output will use #rrggbb form (instead of rgb:rrrr/gggg/bbbb). For example, $[bg.cs3.hash] or $[bg.cs3.lighten15.hash].</p>
<p>Please refer to the <b>Colorsets</b> section for details about colorsets.</p> <p>$[math.+.&lt;x&gt;,&lt;y&gt;] $[math.-.&lt;x&gt;,&lt;y&gt;] $[math.*.&lt;x&gt;,&lt;y&gt;] $[math./.&lt;x&gt;,&lt;y&gt;] $[math.%.&lt;x&gt;,&lt;y&gt;] $[math.^.&lt;x&gt;,&lt;y&gt;] $[math.&lt;.&lt;x&gt;,&lt;y&gt;] $[math.&gt;.&lt;x&gt;,&lt;y&gt;]</p>
<p>The math expansion variables can be used to do some basic arithmetic on the integers &lt;x&gt; and &lt;y&gt;. These expressions can be used to add (+), subtract (-), multiply (*), divide (/), modulus (%), and exponentiation (^). Maximum (&gt;) returns the greater of two values, and minimum (&lt;) the lesser. This can be useful when computing the size of panels or locations of windows relative to a monitor, for example $[math.-.$[monitor.$[monitor.primary].height],200] will subtract 200 pixels from the height of the primary monitor. These can also be nested for more complex operations, $[math.+.$[math.*.3,5],$[math.-.4,-2]] is replaced with 21.</p><p>The comma in &quot;&lt;x&gt;,&lt;y&gt;&quot; is to allow for a future possibility of using floats. All operations use C integer mathematics. The result of integer division is the quotient. The modulus can be used to get the remainder of the integer division. Note that the C modulus returns negative remainders for negative values. Finally the exponentiation operation returns 1 if &lt;y&gt; is negative.</p> <p>$[schedule.last]</p>
<p>This is replaced by the id of the last command that was scheduled with the <b>Schedule</b> command, even if this command was already executed.</p>
<p>$[schedule.next]</p>
<p>This is replaced by the id the next command used with <b>Schedule</b> will get (unless a different id is specified explicitly).</p>
<p>$[cond.rc]</p>
<p>The return code of the last conditional command. This variable is only valid inside a function and can not be used in a conditional command. Please refer to the section <b>Conditional Commands</b> in the command list.</p>
<p>$[func.context]</p>
<p>The context character of the running command as used in the <b>Mouse</b>, <b>Key</b> or <b>PointerKey</b> command. This is useful for example with:</p> <pre>Mouse 3 FS N WindowShade $$[func.context]</pre> <p>$[debuglog.state]</p>
<p>Either <i>0</i> (debug log closed) or <i>1</i>. Indicates the current state of debugging and logging facility.</p>
<p>$[gt.<i>str</i>]</p>
<p>return the translation of <i>str</i> by looking in the current locale catalogs. If no translation is found <i>str</i> is returned as is. See the <b>LocalePath</b> command.</p>
<p>$[infostore.<i>key</i>]</p>
<p>Return the value of the item stored in the InfoStore at the given <i>key</i>. If no key is present, the unexpanded string is returned.</p>
<p>$[...]</p>
<p>If the string within the braces is neither of the above, fvwm tries to find an environment variable with this name and replaces its value if one is found (e.g. &quot;$[PAGER]&quot; could be replaced by &quot;more&quot;). Otherwise the string is left as is.</p><p>Some examples can be found in the description of the <b>AddToFunc</b> command.</p> <h2>SCRIPTING AND COMPLEX FUNCTIONS</h2>
<p>To achieve the more complex effects, fvwm has a number of commands that improve its scripting abilities. Scripts can be read from a file with <b>Read</b>, from the output of a command with <b>PipeRead</b> or written as a complex function with the <b>AddToFunc</b> command. For the curious, section 7 of the fvwm FAQ shows some real life applications of scripting. Please refer to the sections <b>User Functions and Shell Commands</b> and <b>Conditional Commands</b> for details. A word of warning: during execution of complex functions, fvwm needs to take all input from the mouse pointer (the pointer is &quot;grabbed&quot; in the slang of X). No other programs can receive any input from the pointer while a function is run. This can confuse some programs. For example, the xwd program refuses to make screen shots when run from a complex function. To achieve the same functionality you can use the <b>Read</b> or <b>PipeRead</b> command instead.</p> <h2>MENU CONCEPTS AND COMMANDS</h2>
<p>Please refer to the fvwm3menus man page.</p> <h2>LIST OF FVWM COMMANDS</h2>
<p>Please refer to the fvwm3commands and fvwm3styles man pages.</p> <h2>ENVIRONMENT</h2>
<p>The environment variables that have an effect on how fvwm operates are the following:</p>
<p><i>DISPLAY</i></p>
<p>Fvwm starts on this display unless the <b>-display</b> option is given.</p>
<p><i>FVWM_USERDIR</i></p>
<p>Used to determine the user’s data directory for reading and writing files. If this variable is not already set, it is set by fvwm to <i>$HOME/.fvwm</i>, which is the default user’s data directory.</p>
<p><i>FVWM3_LOGFILE</i></p>
<p>Used to determine the path and filename to log debug information from fvwm3. By default debug log is written to <i>$FVWM_USERDIR</i>/fvwm3-output.log . If an absolute path is specified (starting with /) then <i>$FVWM_USERDIR</i> is ignored, otherwise the log is written to <i>$FVWM_USERDIR</i>/<i>$FVWM3_LOGFILE</i> .</p>
<p><i>FVWM_DATADIR</i></p>
<p>Set by fvwm to the directory containing fvwm config and module data.</p>
<p><i>FVWM_MODULEDIR</i></p>
<p>Set by fvwm to the directory containing the standard fvwm modules.</p>
<p><i>SESSION_MANAGER</i></p>
<p>Fvwm tries to contact this session manager.</p>
<p><i>SESSION_MANAGER_NAME</i></p>
<p>This is used mainly to determine xsm running to work around its bug. If this variable is set to &quot;xsm&quot;, DiscardCommand is set as xsm expects it and not as XSMP requires. If you run fvwm under xsm, you should set this variable to &quot;xsm&quot;, otherwise old state files are not removed.</p>
<p><i>SM_SAVE_DIR</i></p>
<p>If this is set, fvwm saves its session data in this directory. Otherwise it uses <i>$HOME</i>. Note, the state files are named <i>.fs-??????</i> and normally are removed automatically when not used anymore.</p> <h2>AUTHORS</h2>
<p>Robert Nation with help from many people, based on twm code, which was written by Tom LaStrange. After Robert Nation came Charles Hines, followed by Brady Montz. Currently fvwm is developed by a number of people on the fvwm-workers mailing list.</p> <h2>COPYRIGHT</h2>
<p>Fvwm and all the modules, scripts and other files coming with the distribution are subject to the GNU General Public License (GPL). Please refer to the COPYING file that came with fvwm for details.</p> <h2>BUGS</h2>
<p>Bug reports can be sent to the fvwm-workers mailing list at <i></i> &lt;fvwm-workers@fvwm.org&gt;</p>
<p>The official fvwm homepage is <i></i> &lt;http://fvwm.org/&gt;</p>
