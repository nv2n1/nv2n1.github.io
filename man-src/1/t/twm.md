---

title: "twm(1)"
name: "twm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twm/"
description: "twm – Tab Window Manager for the X Window System"
---

<p>twm – Tab Window Manager for the X Window System</p> <h2>SYNTAX</h2>
<p><b>twm </b>[ <b>-display</b> <i>dpy</i> ] [ <b>-s</b> ] [ <b>-f</b> <i>initfile</i> ] [ <b>-v</b> ]</p> <h2>DESCRIPTION</h2>
<p><i>Twm</i> is a window manager for the X Window System. It provides titlebars, shaped windows, several forms of icon management, user-defined macro functions, click-to-type and pointer-driven keyboard focus, and user-specified key and pointer button bindings.</p>
<p>This program is usually started by the user's session manager or startup script. When used from <i><a href="/docs/linux/man/1-xdm/">xdm</a>(1)</i> or <i><a href="/docs/linux/man/1-xinit/">xinit</a>(1)</i> without a session manager, <i>twm</i> is frequently executed in the foreground as the last client. When run this way, exiting <i>twm</i> causes the session to be terminated (i.e., logged out).</p>
<p>By default, application windows are surrounded by a ``frame'' with a titlebar at the top and a special border around the window. The titlebar contains the window's name, a rectangle that is lit when the window is receiving keyboard input, and function boxes known as ``titlebuttons'' at the left and right edges of the titlebar.</p>
<p>Pressing pointer Button1 (usually the left-most button unless it has been changed with <i>xmodmap</i>) on a titlebutton will invoke the function associated with the button. In the default interface, windows are iconified by clicking (pressing and then immediately releasing) the left titlebutton (which looks like a Dot). Conversely, windows are deiconified by clicking in the associated icon or entry in the icon manager (see description of the variable <b>ShowIconManager</b> and of the function <b>f.showiconmgr</b>).</p>
<p>Windows are resized by pressing the right titlebutton (which resembles a group of nested squares), dragging the pointer over edge that is to be moved, and releasing the pointer when the outline of the window is the desired size. Similarly, windows are moved by pressing in the title or highlight region, dragging a window outline to the new location, and then releasing when the outline is in the desired position. Just clicking in the title or highlight region raises the window without moving it.</p>
<p>When new windows are created, <i>twm</i> will honor any size and location information requested by the user (usually through <i>-geometry</i> command line argument or resources for the individual applications). Otherwise, an outline of the window's default size, its titlebar, and lines dividing the window into a 3x3 grid that track the pointer are displayed. Clicking pointer Button1 will position the window at the current position and give it the default size. Pressing pointer Button2 (usually the middle pointer button) and dragging the outline will give the window its current position but allow the sides to be resized as described above. Clicking pointer Button3 (usually the right pointer button) will give the window its current position but attempt to make it long enough to touch the bottom the screen.</p> <h2>OPTIONS</h2>
<p><i>Twm</i> accepts the following command line options:</p>
<dl> 
<dt><b>-display <i>dpy</i></b></dt> 
<dd>This option specifies the X server to use.</dd> 
<dt><b>-s</b></dt> 
<dd>This option indicates that only the default screen (as specified by <b>-display</b> or by the <b>DISPLAY</b> environment variable) should be managed. By default, <i>twm</i> will attempt to manage all screens on the display.</dd> 
<dt><b>-f <i>filename</i></b></dt> 
<dd>This option specifies the name of the startup file to use. By default, <i>twm</i> will look in the user's home directory for files named <i>.twmrc.num</i> (where <i>num</i> is a screen number) or <i>.twmrc</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>This option indicates that <i>twm</i> should print error messages whenever an unexpected X Error event is received. This can be useful when debugging applications but can be distracting in regular use.</dd>
</dl> <h2>CUSTOMIZATION</h2>
<p>Much of <i>twm</i>'s appearance and behavior can be controlled by providing a startup file in one of the following locations (searched in order for each screen being managed when <i>twm</i> begins):</p>
<dl> 
<dt><b>$HOME/.twmrc.<i>screennumber</i></b></dt> 
<dd>The <i>screennumber</i> is a small positive number (e.g. 0, 1, etc.) representing the screen number (e.g. the last number in the DISPLAY environment variable <i>host:displaynum.screennum</i>) that would be used to contact that screen of the display. This is intended for displays with multiple screens of differing visual types.</dd> 
<dt><b>$HOME/.twmrc</b></dt> 
<dd>This is the usual name for an individual user's startup file.</dd> 
<dt><b>/usr/share/X11/twm/system.twmrc</b></dt> 
<dd>If neither of the preceding files are found, <i>twm</i> will look in this file for a default configuration. This is often tailored by the site administrator to provide convenient menus or familiar bindings for novice users.</dd>
</dl>
<p>If no startup files are found, <i>twm</i> will use the built-in defaults described above. The only resource used by <i>twm</i> is <i>bitmapFilePath</i> for a colon-separated list of directories to search when looking for bitmap files (for more information, see the <i>Athena</i> <i>Widgets</i> manual and <i><a href="/docs/linux/man/1-xrdb/">xrdb</a>(1)</i>).</p>
<p><i>Twm</i> startup files are logically broken up into three types of specifications: <i>Variables</i>, <i>Bindings</i>, <i>Menus</i>. The <i>Variables</i> section must come first and is used to describe the fonts, colors, cursors, border widths, icon and window placement, highlighting, autoraising, layout of titles, warping, use of the icon manager. The <i>Bindings</i> section usually comes second and is used to specify the functions that should be to be invoked when keyboard and pointer buttons are pressed in windows, icons, titles, and frames. The <i>Menus</i> section gives any user-defined menus (containing functions to be invoked or commands to be executed).</p>
<p>Variable names and keywords are case-insensitive. Strings must be surrounded by double quote characters (e.g. &quot;blue&quot;) and are case-sensitive. A pound sign (#) outside of a string causes the remainder of the line in which the character appears to be treated as a comment.</p> <h2>VARIABLES</h2>
<p>Many of the aspects of <i>twm</i>'s user interface are controlled by variables that may be set in the user's startup file. Some of the options are enabled or disabled simply by the presence of a particular keyword. Other options require keywords, numbers, strings, or lists of all of these.</p>
<p>Lists are surrounded by braces and are usually separated by whitespace or a newline. For example:</p>
<pre>0
<b>AutoRaise</b> { &quot;emacs&quot; &quot;XTerm&quot; &quot;Xmh&quot; }
</pre><p>or</p><pre>0
<b>AutoRaise</b>
{
        &quot;emacs&quot;
        &quot;XTerm&quot;
        &quot;Xmh&quot;
}
</pre><p>When a variable containing a list of strings representing windows is searched (e.g. to determine whether or not to enable autoraise as shown above), a string must be an exact, case-sensitive match to the window's name (given by the WM_NAME window property), resource name or class name (both given by the WM_CLASS window property). The preceding example would enable autoraise on windows named ``emacs'' as well as any <i>xterm</i> (since they are of class ``XTerm'') or xmh windows (which are of class ``Xmh'').</p><p>String arguments that are interpreted as filenames (see the <b>Pixmaps</b>, <b>Cursors</b>, and <b>IconDirectory</b> below) will prepend the user's directory (specified by the <b>HOME</b> environment variable) if the first character is a tilde (~). If, instead, the first character is a colon (:), the name is assumed to refer to one of the internal bitmaps that are used to create the default titlebars symbols: <b>:xlogo</b> or <b>:delete</b> (both refer to the X logo), <b>:dot</b> or <b>:iconify</b> (both refer to the dot), <b>:resize</b> (the nested squares used by the resize button), <b>:menu</b> (a page with lines), and <b>:question</b> (the question mark used for non-existent bitmap files).</p>
<p>The following variables may be specified at the top of a <i>twm</i> startup file. Lists of Window name prefix strings are indicated by <i>win-list</i>. Optional arguments are shown in square brackets:</p>
<dl> 
<dt><b>AutoRaise</b> { <i>win-list</i> }</dt> 
<dd>This variable specifies a list of windows that should automatically be raised whenever the pointer enters the window. This action can be interactively enabled or disabled on individual windows using the function <b>f.autoraise</b>.</dd> 
<dt><b>AutoRelativeResize</b></dt> 
<dd>This variable indicates that dragging out a window size (either when initially sizing the window with pointer Button2 or when resizing it) should not wait until the pointer has crossed the window edges. Instead, moving the pointer automatically causes the nearest edge or edges to move by the same amount. This allows the resizing of windows that extend off the edge of the screen. If the pointer is in the center of the window, or if the resize is begun by pressing a titlebutton, <i>twm</i> will still wait for the pointer to cross a window edge (to prevent accidents). This option is particularly useful for people who like the press-drag-release method of sweeping out window sizes.</dd> 
<dt><b>BorderColor</b> <i>string</i> [{ <i>wincolorlist</i> }]</dt> 
<dd>This variable specifies the default color of the border to be placed around all non-iconified windows, and may only be given within a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>wincolorlist</i> specifies a list of window and color name pairs for specifying particular border colors for different types of windows. For example: <pre>0
<b>BorderColor</b> &quot;gray50&quot;
{
        &quot;XTerm&quot; &quot;red&quot;
        &quot;xmh&quot;   &quot;green&quot;
}
    </pre> The default is &quot;black&quot;.</dd> 
<dt><b>BorderTileBackground</b> <i>string</i> [{ <i>wincolorlist</i> }]</dt> 
<dd>This variable specifies the default background color in the gray pattern used in unhighlighted borders (only if <b>NoHighlight</b> hasn't been set), and may only be given within a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>wincolorlist</i> allows per-window colors to be specified. The default is &quot;white&quot;.</dd> 
<dt><b>BorderTileForeground</b> <i>string</i> [{ <i>wincolorlist</i> }]</dt> 
<dd>This variable specifies the default foreground color in the gray pattern used in unhighlighted borders (only if <b>NoHighlight</b> hasn't been set), and may only be given within a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>wincolorlist</i> allows per-window colors to be specified. The default is &quot;black&quot;.</dd> 
<dt><b>BorderWidth</b> <i>pixels</i></dt> 
<dd>This variable specifies the width in pixels of the border surrounding all client window frames if <b>ClientBorderWidth</b> has not been specified. This value is also used to set the border size of windows created by <i>twm</i> (such as the icon manager). The default is 2.</dd> 
<dt><b>ButtonIndent</b> <i>pixels</i></dt> 
<dd>This variable specifies the amount by which titlebuttons should be indented on all sides. Positive values cause the buttons to be smaller than the window text and highlight area so that they stand out. Setting this and the <b>TitleButtonBorderWidth</b> variables to 0 makes titlebuttons be as tall and wide as possible. The default is 1.</dd> 
<dt><b>ClientBorderWidth</b></dt> 
<dd>This variable indicates that border width of a window's frame should be set to the initial border width of the window, rather than to the value of <b>BorderWidth</b>.</dd> 
<dt><b>Color</b> { <i>colors-list</i> }</dt> 
<dd>This variable specifies a list of color assignments to be made if the default display is capable of displaying more than simple black and white. The <i>colors-list</i> is made up of the following color variables and their values: <b>DefaultBackground</b>, <b>DefaultForeground</b>, <b>MenuBackground</b>, <b>MenuForeground</b>, <b>MenuTitleBackground</b>, <b>MenuTitleForeground</b>, <b>MenuShadowColor</b>, <b>MenuBorderColor</b>, <b>PointerForeground</b>, and <b>PointerBackground</b>. The following color variables may also be given a list of window and color name pairs to allow per-window colors to be specified (see <b>BorderColor</b> for details): <b>BorderColor</b>, <b>IconManagerHighlight</b>, <b>BorderTitleBackground</b>, <b>BorderTitleForeground</b>, <b>TitleBackground</b>, <b>TitleForeground</b>, <b>IconBackground</b>, <b>IconForeground</b>, <b>IconBorderColor</b>, <b>IconManagerBackground</b>, and <b>IconManagerForeground</b>. For example: <pre>0
<b>Color</b>
{
        MenuBackground          &quot;gray50&quot;
        MenuForeground          &quot;blue&quot;
        BorderColor                     &quot;red&quot; { &quot;XTerm&quot; &quot;yellow&quot; }
        TitleForeground         &quot;yellow&quot;
        TitleBackground         &quot;blue&quot;
}
    </pre> All of these color variables may also be specified for the <b>Monochrome</b> variable, allowing the same initialization file to be used on both color and monochrome displays.</dd> 
<dt><b>ConstrainedMoveTime</b> <i>milliseconds</i></dt> 
<dd>This variable specifies the length of time between button clicks needed to begin a constrained move operation. Double clicking within this amount of time when invoking <b>f.move</b> will cause the window to be moved only in a horizontal or vertical direction. Setting this value to 0 will disable constrained moves. The default is 400 milliseconds.</dd> 
<dt><b>Cursors</b> { <i>cursor-list</i> }</dt> 
<dd>This variable specifies the glyphs that <i>twm</i> should use for various pointer cursors. Each cursor may be defined either from the <b>cursor</b> font or from two bitmap files. Shapes from the <b>cursor</b> font may be specified directly as: <pre>0
        <i>cursorname</i>        &quot;<i>string</i>&quot;
    </pre> where <i>cursorname</i> is one of the cursor names listed below, and <i>string</i> is the name of a glyph as found in the file <i>/usr/include/X11/cursorfont.h</i> (without the ``XC_'' prefix). If the cursor is to be defined from bitmap files, the following syntax is used instead: <pre>0
        <i>cursorname</i>        &quot;<i>image</i>&quot;   &quot;<i>mask</i>&quot;
    </pre> The <i>image</i> and <i>mask</i> strings specify the names of files containing the glyph image and mask in <i><a href="/docs/linux/man/1-bitmap/">bitmap</a>(1)</i> form. The bitmap files are located in the same manner as icon bitmap files. The following example shows the default cursor definitions: <pre>0
<b>Cursors</b>
{
        Frame           &quot;top_left_arrow&quot;
        Title           &quot;top_left_arrow&quot;
        Icon            &quot;top_left_arrow&quot;
        IconMgr &quot;top_left_arrow&quot;
        Move            &quot;fleur&quot;
        Resize          &quot;fleur&quot;
        Menu            &quot;sb_left_arrow&quot;
        Button          &quot;hand2&quot;
        Wait            &quot;watch&quot;
        Select          &quot;dot&quot;
        Destroy &quot;pirate&quot;
}
    </pre> </dd> 
<dt><b>DecorateTransients</b></dt> 
<dd>This variable indicates that transient windows (those containing a WM_TRANSIENT_FOR property) should have titlebars. By default, transients are not reparented.</dd> 
<dt><b>DefaultBackground</b> <i>string</i></dt> 
<dd>This variable specifies the background color to be used for sizing and information windows. The default is &quot;white&quot;.</dd> 
<dt><b>DefaultForeground</b> <i>string</i></dt> 
<dd>This variable specifies the foreground color to be used for sizing and information windows. The default is &quot;black&quot;.</dd> 
<dt><b>DontIconifyByUnmapping</b> { <i>win-list</i> }</dt> 
<dd>This variable specifies a list of windows that should not be iconified by simply unmapping the window (as would be the case if <b>IconifyByUnmapping</b> had been set). This is frequently used to force some windows to be treated as icons while other windows are handled by the icon manager.</dd> 
<dt><b>DontMoveOff</b></dt> 
<dd>This variable indicates that windows should not be allowed to be moved off the screen. It can be overridden by the <b>f.forcemove</b> function.</dd> 
<dt><b>DontSqueezeTitle</b> [{ <i>win-list</i> }] </dt> 
<dd>This variable indicates that titlebars should not be squeezed to their minimum size as described under <b>SqueezeTitle</b> below. If the optional window list is supplied, only those windows will be prevented from being squeezed.</dd> 
<dt><b>ForceIcons</b></dt> 
<dd>This variable indicates that icon pixmaps specified in the <b>Icons</b> variable should override any client-supplied pixmaps.</dd> 
<dt><b>FramePadding</b> <i>pixels</i></dt> 
<dd>This variable specifies the distance between the titlebar decorations (the button and text) and the window frame. The default is 2 pixels.</dd> 
<dt><b>Grayscale</b> { <i>colors</i> }</dt> 
<dd>This variable specifies a list of color assignments that should be made if the screen has a GrayScale default visual. See the description of <b>Colors</b>.</dd> 
<dt><b>IconBackground</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the background color of icons, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. See the <b>BorderColor</b> variable for a complete description of the <i>win-list</i>. The default is &quot;white&quot;.</dd> 
<dt><b>IconBorderColor</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the color of the border used for icon windows, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. See the <b>BorderColor</b> variable for a complete description of the <i>win-list</i>. The default is &quot;black&quot;.</dd> 
<dt><b>IconBorderWidth</b> <i>pixels</i></dt> 
<dd>This variable specifies the width in pixels of the border surrounding icon windows. The default is 2.</dd> 
<dt><b>IconDirectory</b> <i>string</i></dt> 
<dd>This variable specifies the directory that should be searched if if a bitmap file cannot be found in any of the directories in the <b>bitmapFilePath</b> resource.</dd> 
<dt><b>IconFont</b> <i>string</i></dt> 
<dd>This variable specifies the font to be used to display icon names within icons. The default is &quot;variable&quot;.</dd> 
<dt><b>IconForeground</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the foreground color to be used when displaying icons, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. See the <b>BorderColor</b> variable for a complete description of the <i>win-list</i>. The default is &quot;black&quot;.</dd> 
<dt><b>IconifyByUnmapping [{ </b><i>win-list</i><b> }]</b><i></i></dt> 
<dd>This variable indicates that windows should be iconified by being unmapped without trying to map any icons. This assumes that the user will remap the window through the icon manager, the <b>f.warpto</b> function, or the <i>TwmWindows</i> menu. If the optional <i>win-list</i> is provided, only those windows will be iconified by simply unmapping. Windows that have both this and the <b>IconManagerDontShow</b> options set may not be accessible if no binding to the <i>TwmWindows</i> menu is set in the user's startup file.</dd> 
<dt><b>IconManagerBackground</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the background color to use for icon manager entries, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. See the <b>BorderColor</b> variable for a complete description of the <i>win-list</i>. The default is &quot;white&quot;.</dd> 
<dt><b>IconManagerDontShow</b> [{ <i>win-list</i> }]</dt> 
<dd>This variable indicates that the icon manager should not display any windows. If the optional <i>win-list</i> is given, only those windows will not be displayed. This variable is used to prevent windows that are rarely iconified (such as <i>xclock</i> or <i>xload</i>) from taking up space in the icon manager.</dd> 
<dt><b>IconManagerFont</b> <i>string</i></dt> 
<dd>This variable specifies the font to be used when displaying icon manager entries. The default is &quot;variable&quot;.</dd> 
<dt><b>IconManagerForeground</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the foreground color to be used when displaying icon manager entries, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. See the <b>BorderColor</b> variable for a complete description of the <i>win-list</i>. The default is &quot;black&quot;.</dd> 
<dt><b>IconManagerGeometry</b> <i>string</i> [ <i>columns</i> ]</dt> 
<dd>This variable specifies the geometry of the icon manager window. The <i>string</i> argument is standard geometry specification that indicates the initial full size of the icon manager. The icon manager window is then broken into <i>columns</i> pieces and scaled according to the number of entries in the icon manager. Extra entries are wrapped to form additional rows. The default number of columns is 1.</dd> 
<dt><b>IconManagerHighlight</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the border color to be used when highlighting the icon manager entry that currently has the focus, and can only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. See the <b>BorderColor</b> variable for a complete description of the <i>win-list</i>. The default is &quot;black&quot;.</dd> 
<dt><b>IconManagers</b> { <i>iconmgr-list</i> }</dt> 
<dd>This variable specifies a list of icon managers to create. Each item in the <i>iconmgr-list</i> has the following format: <pre>0
        &quot;<i>winname</i>&quot; [&quot;<i>iconname</i>&quot;]      &quot;<i>geometry</i>&quot; <i>columns</i>
    </pre> where <i>winname</i> is the name of the windows that should be put into this icon manager, <i>iconname</i> is the name of that icon manager window's icon, <i>geometry</i> is a standard geometry specification, and <i>columns</i> is the number of columns in this icon manager as described in <b>IconManagerGeometry</b>. For example: <pre>0
<b>IconManagers</b>
{
        &quot;XTerm&quot; &quot;=300x5+800+5&quot;  5
        &quot;myhost&quot;        &quot;=400x5+100+5&quot;  2
}
    </pre> Clients whose name or class is ``XTerm'' will have an entry created in the ``XTerm'' icon manager. Clients whose name was ``myhost'' would be put into the ``myhost'' icon manager.</dd> 
<dt><b>IconManagerShow</b> { <i>win-list</i> }</dt> 
<dd>This variable specifies a list of windows that should appear in the icon manager. When used in conjunction with the <b>IconManagerDontShow</b> variable, only the windows in this list will be shown in the icon manager.</dd> 
<dt><b>IconRegion</b> <i>geomstring</i> <i>vgrav hgrav gridwidth gridheight</i></dt> 
<dd>This variable specifies an area on the root window in which icons are placed if no specific icon location is provided by the client. The <i>geomstring</i> is a quoted string containing a standard geometry specification. If more than one <b>IconRegion</b> lines are given, icons will be put into the succeeding icon regions when the first is full. The <i>vgrav</i> argument should be either <b>North</b> or <b>South</b> and control and is used to control whether icons are first filled in from the top or bottom of the icon region. Similarly, the <i>hgrav</i> argument should be either <b>East</b> or <b>West</b> and is used to control whether icons should be filled in from left from the right. Icons are laid out within the region in a grid with cells <i>gridwidth</i> pixels wide and <i>gridheight</i> pixels high.</dd> 
<dt><b>Icons</b> { <i>win-list</i> }</dt> 
<dd>This variable specifies a list of window names and the bitmap filenames that should be used as their icons. For example: <pre>0
<b>Icons</b>
{
        &quot;XTerm&quot; &quot;xterm.icon&quot;
        &quot;xfd&quot;           &quot;xfd_icon&quot;
}
    </pre> Windows that match ``XTerm'' and would not be iconified by unmapping, and would try to use the icon bitmap in the file ``xterm.icon''. If <b>ForceIcons</b> is specified, this bitmap will be used even if the client has requested its own icon pixmap.</dd> 
<dt><b>InterpolateMenuColors</b></dt> 
<dd>This variable indicates that menu entry colors should be interpolated between entry specified colors. In the example below: <pre>0
<b>Menu</b> &quot;mymenu&quot;
{
        &quot;Title&quot;         (&quot;black&quot;:&quot;red&quot;)         f.title
        &quot;entry1&quot;                                f.nop
        &quot;entry2&quot;                                f.nop
        &quot;entry3&quot;        (&quot;white&quot;:&quot;green&quot;)       f.nop
        &quot;entry4&quot;                                f.nop
        &quot;entry5&quot;        (&quot;red&quot;:&quot;white&quot;)         f.nop
}
    </pre> the foreground colors for ``entry1'' and ``entry2'' will be interpolated between black and white, and the background colors between red and green. Similarly, the foreground for ``entry4'' will be half-way between white and red, and the background will be half-way between green and white.</dd> 
<dt><b>MakeTitle</b> { <i>win-list</i> }</dt> 
<dd>This variable specifies a list of windows on which a titlebar should be placed and is used to request titles on specific windows when <b>NoTitle</b> has been set.</dd> 
<dt><b>MaxWindowSize</b> <i>string</i></dt> 
<dd>This variable specifies a geometry in which the width and height give the maximum size for a given window. This is typically used to restrict windows to the size of the screen. The default width is 32767 - screen width. The default height is 32767 - screen height.</dd> 
<dt><b>MenuBackground</b> <i>string</i></dt> 
<dd>This variable specifies the background color used for menus, and can only be specified inside of a <b>Color</b> or <b>Monochrome</b> list. The default is &quot;white&quot;.</dd> 
<dt><b>MenuBorderColor</b> <i>string</i></dt> 
<dd>This variable specifies the color of the menu border and can only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The default is &quot;black&quot;.</dd> 
<dt><b>MenuBorderWidth</b> <i>pixels</i></dt> 
<dd>This variable specifies the width in pixels of the border surrounding menu windows. The default is 2.</dd> 
<dt><b>MenuFont</b> <i>string</i></dt> 
<dd>This variable specifies the font to use when displaying menus. The default is &quot;variable&quot;.</dd> 
<dt><b>MenuForeground</b> <i>string</i></dt> 
<dd>This variable specifies the foreground color used for menus, and can only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The default is &quot;black&quot;.</dd> 
<dt><b>MenuShadowColor</b> <i>string</i></dt> 
<dd>This variable specifies the color of the shadow behind pull-down menus and can only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The default is &quot;black&quot;.</dd> 
<dt><b>MenuTitleBackground</b> <i>string</i></dt> 
<dd>This variable specifies the background color for <b>f.title</b> entries in menus, and can only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The default is &quot;white&quot;.</dd> 
<dt><b>MenuTitleForeground</b> <i>string</i></dt> 
<dd>This variable specifies the foreground color for <b>f.title</b> entries in menus and can only be specified inside of a <b>Color</b> or <b>Monochrome</b> list. The default is &quot;black&quot;.</dd> 
<dt><b>Monochrome</b> { <i>colors</i> }</dt> 
<dd>This variable specifies a list of color assignments that should be made if the screen has a depth of 1. See the description of <b>Colors</b>.</dd> 
<dt><b>MoveDelta</b> <i>pixels</i></dt> 
<dd>This variable specifies the number of pixels the pointer must move before the <b>f.move</b> function starts working. Also see the <b>f.deltastop</b> function. The default is zero pixels.</dd> 
<dt><b>NoBackingStore</b></dt> 
<dd>This variable indicates that <i>twm</i>'s menus should not request backing store to minimize repainting of menus. This is typically used with servers that can repaint faster than they can handle backing store.</dd> 
<dt><b>NoCaseSensitive</b></dt> 
<dd>This variable indicates that case should be ignored when sorting icon names in an icon manager. This option is typically used with applications that capitalize the first letter of their icon name.</dd> 
<dt><b>NoDefaults</b></dt> 
<dd>This variable indicates that <i>twm</i> should not supply the default titlebuttons and bindings. This option should only be used if the startup file contains a completely new set of bindings and definitions.</dd> 
<dt><b>NoGrabServer</b></dt> 
<dd>This variable indicates that <i>twm</i> should not grab the server when popping up menus and moving opaque windows.</dd> 
<dt><b>NoHighlight</b> [{ <i>win-list</i> }]</dt> 
<dd>This variable indicates that borders should not be highlighted to track the location of the pointer. If the optional <i>win-list</i> is given, highlighting will only be disabled for those windows. When the border is highlighted, it will be drawn in the current <b>BorderColor</b>. When the border is not highlighted, it will be stippled with a gray pattern using the current <b>BorderTileForeground</b> and <b>BorderTileBackground</b> colors.</dd> 
<dt><b>NoIconManagers</b></dt> 
<dd>This variable indicates that no icon manager should be created.</dd> 
<dt><b>NoMenuShadows</b></dt> 
<dd>This variable indicates that menus should not have drop shadows drawn behind them. This is typically used with slower servers since it speeds up menu drawing at the expense of making the menu slightly harder to read.</dd> 
<dt><b>NoRaiseOnDeiconify</b></dt> 
<dd>This variable indicates that windows that are deiconified should not be raised.</dd> 
<dt><b>NoRaiseOnMove</b></dt> 
<dd>This variable indicates that windows should not be raised when moved. This is typically used to allow windows to slide underneath each other.</dd> 
<dt><b>NoRaiseOnResize</b></dt> 
<dd>This variable indicates that windows should not be raised when resized. This is typically used to allow windows to be resized underneath each other.</dd> 
<dt><b>NoRaiseOnWarp</b></dt> 
<dd>This variable indicates that windows should not be raised when the pointer is warped into them with the <b>f.warpto</b> function. If this option is set, warping to an occluded window may result in the pointer ending up in the occluding window instead the desired window (which causes unexpected behavior with <b>f.warpring</b>).</dd> 
<dt><b>NoSaveUnders</b></dt> 
<dd>This variable indicates that menus should not request save-unders to minimize window repainting following menu selection. It is typically used with displays that can repaint faster than they can handle save-unders.</dd> 
<dt><b>NoStackMode</b> [{ <i>win-list</i> }]</dt> 
<dd>This variable indicates that client window requests to change stacking order should be ignored. If the optional <i>win-list</i> is given, only requests on those windows will be ignored. This is typically used to prevent applications from relentlessly popping themselves to the front of the window stack.</dd> 
<dt><b>NoTitle</b> [{ <i>win-list</i> }] </dt> 
<dd>This variable indicates that windows should not have titlebars. If the optional <i>win-list</i> is given, only those windows will not have titlebars. <b>MakeTitle</b> may be used with this option to force titlebars to be put on specific windows.</dd> 
<dt><b>NoTitleFocus</b></dt> 
<dd>This variable indicates that <i>twm</i> should not set keyboard input focus to each window as it is entered. Normally, <i>twm</i> sets the focus so that focus and key events from the titlebar and icon managers are delivered to the application. If the pointer is moved quickly and <i>twm</i> is slow to respond, input can be directed to the old window instead of the new. This option is typically used to prevent this ``input lag'' and to work around bugs in older applications that have problems with focus events.</dd> 
<dt><b>NoTitleHighlight</b> [{ <i>win-list</i> }]</dt> 
<dd>This variable indicates that the highlight area of the titlebar, which is used to indicate the window that currently has the input focus, should not be displayed. If the optional <i>win-list</i> is given, only those windows will not have highlight areas. This and the <b>SqueezeTitle</b> options can be set to substantially reduce the amount of screen space required by titlebars.</dd> 
<dt><b>OpaqueMove</b></dt> 
<dd>This variable indicates that the <b>f.move</b> function should actually move the window instead of just an outline so that the user can immediately see what the window will look like in the new position. This option is typically used on fast displays (particularly if <b>NoGrabServer</b> is set).</dd> 
<dt><b>Pixmaps</b> { <i>pixmaps</i> }</dt> 
<dd>This variable specifies a list of pixmaps that define the appearance of various images. Each entry is a keyword indicating the pixmap to set, followed by a string giving the name of the bitmap file. The following pixmaps may be specified: <pre>0
<b>Pixmaps</b>
{
        TitleHighlight  &quot;gray1&quot;
}
    </pre> The default for <i>TitleHighlight</i> is to use an even stipple pattern.</dd> 
<dt><b>Priority</b> <i>priority</i></dt> 
<dd>This variable sets <i>twm</i>'s priority. <i>priority</i> should be an unquoted, signed number (e.g. 999). This variable has an effect only if the server supports the SYNC extension.</dd> 
<dt><b>RandomPlacement</b></dt> 
<dd>This variable indicates that windows with no specified geometry should be placed in a pseudo-random location instead of having the user drag out an outline.</dd> 
<dt><b>ResizeFont</b> <i>string</i></dt> 
<dd>This variable specifies the font to be used for in the dimensions window when resizing windows. The default is &quot;fixed&quot;.</dd> 
<dt><b>RestartPreviousState</b></dt> 
<dd>This variable indicates that <i>twm</i> should attempt to use the WM_STATE property on client windows to tell which windows should be iconified and which should be left visible. This is typically used to try to regenerate the state that the screen was in before the previous window manager was shutdown.</dd> 
<dt><b>SaveColor</b> { <i>colors-list</i> }</dt> 
<dd>This variable indicates a list of color assignments to be stored as pixel values in the root window property _MIT_PRIORITY_COLORS. Clients may elect to preserve these values when installing their own colormap. Note that use of this mechanism is a way an for application to avoid the &quot;technicolor&quot; problem, whereby useful screen objects such as window borders and titlebars disappear when a programs custom colors are installed by the window manager. For example: <pre>0
<b>SaveColor</b>
{
        BorderColor
        TitleBackground
        TitleForeground
        &quot;red&quot;
        &quot;green&quot;
        &quot;blue&quot;
}
    </pre> This would place on the root window 3 pixel values for borders and titlebars, as well as the three color strings, all taken from the default colormap.</dd> 
<dt><b>ShowIconManager</b></dt> 
<dd>This variable indicates that the icon manager window should be displayed when <i>twm</i> is started. It can always be brought up using the <b>f.showiconmgr</b> function.</dd> 
<dt><b>SortIconManager</b></dt> 
<dd>This variable indicates that entries in the icon manager should be sorted alphabetically rather than by simply appending new windows to the end.</dd> 
<dt><b>SqueezeTitle</b> [{ <i>squeeze-list</i> }] </dt> 
<dd>This variable indicates that <i>twm</i> should attempt to use the SHAPE extension to make titlebars occupy only as much screen space as they need, rather than extending all the way across the top of the window. The optional <i>squeeze-list</i> may be used to control the location of the squeezed titlebar along the top of the window. It contains entries of the form: <pre>0
        &quot;<i>name</i>&quot;            <i>justification</i>     <i>num</i>       <i>denom</i>
    </pre> where <i>name</i> is a window name, <i>justification</i> is either <b>left</b>, <b>center</b>, or <b>right</b>, and <i>num</i> and <i>denom</i> are numbers specifying a ratio giving the relative position about which the titlebar is justified. The ratio is measured from left to right if the numerator is positive, and right to left if negative. A denominator of 0 indicates that the numerator should be measured in pixels. For convenience, the ratio 0/0 is the same as 1/2 for <b>center</b> and -1/1 for <b>right</b>. For example: <pre>0
<b>SqueezeTitle</b>
{
        &quot;XTerm&quot; left            0       0
        &quot;xterm1&quot;        left            1       3
        &quot;xterm2&quot;        left            2       3
        &quot;oclock&quot;        center          0       0
        &quot;emacs&quot; right           0       0
}
    </pre> The <b>DontSqueezeTitle</b> list can be used to turn off squeezing on certain titles.</dd> 
<dt><b>StartIconified</b> [{ <i>win-list</i> }] </dt> 
<dd>This variable indicates that client windows should initially be left as icons until explicitly deiconified by the user. If the optional <i>win-list</i> is given, only those windows will be started iconic. This is useful for programs that do not support an <i>-iconic</i> command line option or resource.</dd> 
<dt><b>TitleBackground</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the background color used in titlebars, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. The default is &quot;white&quot;.</dd> 
<dt><b>TitleButtonBorderWidth</b> <i>pixels</i></dt> 
<dd>This variable specifies the width in pixels of the border surrounding titlebuttons. This is typically set to 0 to allow titlebuttons to take up as much space as possible and to not have a border. The default is 1.</dd> 
<dt><b>TitleFont</b> <i>string</i></dt> 
<dd>This variable specifies the font to be used for displaying window names in titlebars. The default is &quot;variable&quot;.</dd> 
<dt><b>TitleForeground</b> <i>string</i> [{ <i>win-list</i> }]</dt> 
<dd>This variable specifies the foreground color used in titlebars, and may only be specified inside of a <b>Color</b>, <b>Grayscale</b> or <b>Monochrome</b> list. The optional <i>win-list</i> is a list of window names and colors so that per-window colors may be specified. The default is &quot;black&quot;.</dd> 
<dt><b>TitlePadding</b> <i>pixels</i></dt> 
<dd>This variable specifies the distance between the various buttons, text, and highlight areas in the titlebar. The default is 8 pixels.</dd> 
<dt><b>UnknownIcon</b> <i>string</i></dt> 
<dd>This variable specifies the filename of a bitmap file to be used as the default icon. This bitmap will be used as the icon of all clients which do not provide an icon bitmap and are not listed in the <b>Icons</b> list.</dd> 
<dt><b>UsePPosition</b> <i>string</i></dt> 
<dd>This variable specifies whether or not <i>twm</i> should honor program-requested locations (given by the <b>PPosition</b> flag in the WM_NORMAL_HINTS property) in the absence of a user-specified position. The argument <i>string</i> may have one of three values: <b>&quot;off&quot;</b> (the default) indicating that <i>twm</i> should ignore the program-supplied position, <b>&quot;on&quot;</b> indicating that the position should be used, and <b>&quot;non-zero&quot;</b> indicating that the position should used if it is other than (0,0). The latter option is for working around a bug in older toolkits.</dd> 
<dt><b>WarpCursor</b> [{ <i>win-list</i> }]</dt> 
<dd>This variable indicates that the pointer should be warped into windows when they are deiconified. If the optional <i>win-list</i> is given, the pointer will only be warped when those windows are deiconified.</dd> 
<dt><b>WindowRing</b> { <i>win-list</i> }</dt> 
<dd>This variable specifies a list of windows along which the <b>f.warpring</b> function cycles.</dd> 
<dt><b>WarpUnmapped</b></dt> 
<dd>This variable indicates that the <b>f.warpto</b> function should deiconify any iconified windows it encounters. This is typically used to make a key binding that will pop a particular window (such as <i>xmh</i>), no matter where it is. The default is for <b>f.warpto</b> to ignore iconified windows.</dd> 
<dt><b>XorValue</b> <i>number</i></dt> 
<dd>This variable specifies the value to use when drawing window outlines for moving and resizing. This should be set to a value that will result in a variety of of distinguishable colors when exclusive-or'ed with the contents of the user's typical screen. Setting this variable to 1 often gives nice results if adjacent colors in the default colormap are distinct. By default, <i>twm</i> will attempt to cause temporary lines to appear at the opposite end of the colormap from the graphics.</dd> 
<dt><b>Zoom</b> [ <i>count</i> ]</dt> 
<dd>This variable indicates that outlines suggesting movement of a window to and from its iconified state should be displayed whenever a window is iconified or deiconified. The optional <i>count</i> argument specifies the number of outlines to be drawn. The default count is 8.</dd>
</dl>
<p>The following variables must be set after the fonts have been assigned, so it is usually best to put them at the end of the variables or beginning of the bindings sections:</p>
<dl> 
<dt><b>DefaultFunction</b> <i>function</i></dt> 
<dd>This variable specifies the function to be executed when a key or button event is received for which no binding is provided. This is typically bound to <b>f.nop</b>, <b>f.beep</b>, or a menu containing window operations.</dd> 
<dt><b>WindowFunction</b> <i>function</i></dt> 
<dd>This variable specifies the function to execute when a window is selected from the <b>TwmWindows</b> menu. If this variable is not set, the window will be deiconified and raised.</dd>
</dl> <h2>BINDINGS</h2>
<p>After the desired variables have been set, functions may be attached titlebuttons and key and pointer buttons. Titlebuttons may be added from the left or right side and appear in the titlebar from left-to-right according to the order in which they are specified. Key and pointer button bindings may be given in any order.</p>
<p>Titlebuttons specifications must include the name of the pixmap to use in the button box and the function to be invoked when a pointer button is pressed within them:</p>
<pre>0
<b>LeftTitleButton</b> &quot;<i>bitmapname</i>&quot;        = <i>function</i>
</pre><p>or</p><pre>0
<b>RightTitleButton</b> &quot;<i>bitmapname</i>&quot;       = <i>function</i>
</pre><p>The <i>bitmapname</i> may refer to one of the built-in bitmaps (which are scaled to match <b>TitleFont</b>) by using the appropriate colon-prefixed name described above.</p><p>Key and pointer button specifications must give the modifiers that must be pressed, over which parts of the screen the pointer must be, and what function is to be invoked. Keys are given as strings containing the appropriate keysym name; buttons are given as the keywords <b>Button1</b>-<b>Button5</b>:</p>
<pre>0
&quot;FP1&quot;           = <i>modlist</i> : <i>context</i> : <i>function</i>
<b>Button1</b>   = <i>modlist</i> : <i>context</i> : <i>function</i>
</pre><p>The <i>modlist</i> is any combination of the modifier names <b>shift</b>, <b>control</b>, <b>lock</b>, <b>meta</b>, <b>mod1</b>, <b>mod2</b>, <b>mod3</b>, <b>mod4</b>, or <b>mod5</b> (which may be abbreviated as <b>s</b>, <b>c</b>, <b>l</b>, <b>m</b>, <b>m1</b>, <b>m2</b>, <b>m3</b>, <b>m4</b>, <b>m5</b>, respectively) separated by a vertical bar (|). Similarly, the <i>context</i> is any combination of <b>window</b>, <b>title</b>, <b>icon</b>, <b>root</b>, <b>frame</b>, <b>iconmgr</b>, their first letters (<b>iconmgr</b> abbreviation is <b>m</b>), or <b>all</b>, separated by a vertical bar. The <i>function</i> is any of the <b>f.</b> keywords described below. For example, the default startup file contains the following bindings:</p><pre>0
Button1 =       : root          : f.menu &quot;TwmWindows&quot;
Button1 = m     : window | icon : f.function &quot;move-or-lower&quot;
Button2 = m     : window | icon : f.iconify
Button3 = m     : window | icon : f.function &quot;move-or-raise&quot;
Button1 =       : title         : f.function &quot;move-or-raise&quot;
Button2 =       : title         : f.raiselower
Button1 =       : icon          : f.function &quot;move-or-iconify&quot;
Button2 =       : icon          : f.iconify
Button1 =       : iconmgr       : f.iconify
Button2 =       : iconmgr       : f.iconify
</pre><p>A user who wanted to be able to manipulate windows from the keyboard could use the following bindings:</p><pre>0
&quot;F1&quot;    =       : all           : f.iconify
&quot;F2&quot;    =       : all           : f.raiselower
&quot;F3&quot;    =       : all           : f.warpring &quot;next&quot;
&quot;F4&quot;    =       : all           : f.warpto &quot;xmh&quot;
&quot;F5&quot;    =       : all           : f.warpto &quot;emacs&quot;
&quot;F6&quot;    =       : all           : f.colormap &quot;next&quot;
&quot;F7&quot;    =       : all           : f.colormap &quot;default&quot;
&quot;F20&quot;   =       : all           : f.warptoscreen &quot;next&quot;
&quot;Left&quot;  = m     : all           : f.backiconmgr
&quot;Right&quot; = m | s : all           : f.forwiconmgr
&quot;Up&quot;    = m     : all           : f.upiconmgr
&quot;Down&quot;  = m | s : all           : f.downiconmgr
</pre><p><i>Twm</i> provides many more window manipulation primitives than can be conveniently stored in a titlebar, menu, or set of key bindings. Although a small set of defaults are supplied (unless the <b>NoDefaults</b> is specified), most users will want to have their most common operations bound to key and button strokes. To do this, <i>twm</i> associates names with each of the primitives and provides <i>user-defined functions</i> for building higher level primitives and <i>menus</i> for interactively selecting among groups of functions.</p><p>User-defined functions contain the name by which they are referenced in calls to <b>f.function</b> and a list of other functions to execute. For example:</p>
<pre>0
Function &quot;move-or-lower&quot;        { f.move f.deltastop f.lower }
Function &quot;move-or-raise&quot;        { f.move f.deltastop f.raise }
Function &quot;move-or-iconify&quot;      { f.move f.deltastop f.iconify }
Function &quot;restore-colormap&quot;     { f.colormap &quot;default&quot; f.lower }
</pre><p>The function name must be used in <b>f.function</b> exactly as it appears in the function specification.</p><p>In the descriptions below, if the function is said to operate on the selected window, but is invoked from a root menu, the cursor will be changed to the <b>Select</b> cursor and the next window to receive a button press will be chosen:</p>
<dl> 
<dt><b>!</b> <i>string</i></dt> 
<dd>This is an abbreviation for <b>f.exec</b> <i>string</i>.</dd> 
<dt><b>f.autoraise</b></dt> 
<dd>This function toggles whether or not the selected window is raised whenever entered by the pointer. See the description of the variable <b>AutoRaise</b>.</dd> 
<dt><b>f.backiconmgr</b><i></i></dt> 
<dd>This function warps the pointer to the previous column in the current icon manager, wrapping back to the previous row if necessary.</dd> 
<dt><b>f.beep</b></dt> 
<dd>This function sounds the keyboard bell.</dd> 
<dt><b>f.bottomzoom</b></dt> 
<dd>This function is similar to the <b>f.fullzoom</b> function, but resizes the window to fill only the bottom half of the screen.</dd> 
<dt><b>f.circledown</b></dt> 
<dd>This function lowers the top-most window that occludes another window.</dd> 
<dt><b>f.circleup</b></dt> 
<dd>This function raises the bottom-most window that is occluded by another window.</dd> 
<dt><b>f.colormap</b> <i>string</i></dt> 
<dd>This function rotates the colormaps (obtained from the WM_COLORMAP_WINDOWS property on the window) that <i>twm</i> will display when the pointer is in this window. The argument <i>string</i> may have one of the following values: <b>&quot;next&quot;</b>, <b>&quot;prev&quot;</b>, and <b>&quot;default&quot;</b>. It should be noted here that in general, the installed colormap is determined by keyboard focus. A pointer driven keyboard focus will install a private colormap upon entry of the window owning the colormap. Using the click to type model, private colormaps will not be installed until the user presses a mouse button on the target window.</dd> 
<dt><b>f.deiconify</b></dt> 
<dd>This function deiconifies the selected window. If the window is not an icon, this function does nothing.</dd> 
<dt><b>f.delete</b></dt> 
<dd>This function sends the WM_DELETE_WINDOW message to the selected window if the client application has requested it through the WM_PROTOCOLS window property. The application is supposed to respond to the message by removing the indicated window. If the window has not requested WM_DELETE_WINDOW messages, the keyboard bell will be rung indicating that the user should choose an alternative method. Note this is very different from f.destroy. The intent here is to delete a single window, not necessarily the entire application.</dd> 
<dt><b>f.deltastop</b></dt> 
<dd>This function allows a user-defined function to be aborted if the pointer has been moved more than <i>MoveDelta</i> pixels. See the example definition given for <b>Function &quot;move-or-raise&quot;</b> at the beginning of the section.</dd> 
<dt><b>f.destroy</b></dt> 
<dd>This function instructs the X server to close the display connection of the client that created the selected window. This should only be used as a last resort for shutting down runaway clients. See also f.delete.</dd> 
<dt><b>f.downiconmgr</b><i></i></dt> 
<dd>This function warps the pointer to the next row in the current icon manger, wrapping to the beginning of the next column if necessary.</dd> 
<dt><b>f.exec</b> <i>string</i></dt> 
<dd>This function passes the argument <i>string</i> to /bin/sh for execution. In multiscreen mode, if <i>string</i> starts a new X client without giving a display argument, the client will appear on the screen from which this function was invoked.</dd> 
<dt><b>f.focus</b></dt> 
<dd>This function toggles the keyboard focus of the server to the selected window, changing the focus rule from pointer-driven if necessary. If the selected window already was focused, this function executes an <b>f.unfocus</b>.</dd> 
<dt><b>f.forcemove</b></dt> 
<dd>This function is like <b>f.move</b> except that it ignores the <b>DontMoveOff</b> variable.</dd> 
<dt><b>f.forwiconmgr</b><i></i></dt> 
<dd>This function warps the pointer to the next column in the current icon manager, wrapping to the beginning of the next row if necessary.</dd> 
<dt><b>f.fullzoom</b></dt> 
<dd>This function resizes the selected window to the full size of the display or else restores the original size if the window was already zoomed.</dd> 
<dt><b>f.function</b> <i>string</i></dt> 
<dd>This function executes the user-defined function whose name is specified by the argument <i>string</i>.</dd> 
<dt><b>f.hbzoom</b></dt> 
<dd>This function is a synonym for <b>f.bottomzoom</b>.</dd> 
<dt><b>f.hideiconmgr</b></dt> 
<dd>This function unmaps the current icon manager.</dd> 
<dt><b>f.horizoom</b></dt> 
<dd>This variable is similar to the <b>f.zoom</b> function except that the selected window is resized to the full width of the display.</dd> 
<dt><b>f.htzoom</b></dt> 
<dd>This function is a synonym for <b>f.topzoom</b>.</dd> 
<dt><b>f.hzoom</b></dt> 
<dd>This function is a synonym for <b>f.horizoom</b>.</dd> 
<dt><b>f.iconify</b></dt> 
<dd>This function iconifies or deiconifies the selected window or icon, respectively.</dd> 
<dt><b>f.identify</b></dt> 
<dd>This function displays a summary of the name and geometry of the selected window. If the server supports the SYNC extension, the priority of the client owning the window is also displayed. Clicking the pointer or pressing a key in the window will dismiss it.</dd> 
<dt><b>f.lefticonmgr</b><i></i></dt> 
<dd>This function similar to <b>f.backiconmgr</b> except that wrapping does not change rows.</dd> 
<dt><b>f.leftzoom</b></dt> 
<dd>This variable is similar to the <b>f.bottomzoom</b> function but causes the selected window is only resized to the left half of the display.</dd> 
<dt><b>f.lower</b></dt> 
<dd>This function lowers the selected window.</dd> 
<dt><b>f.menu</b> <i>string</i></dt> 
<dd>This function invokes the menu specified by the argument <i>string</i>. Cascaded menus may be built by nesting calls to <b>f.menu</b>.</dd> 
<dt><b>f.move</b></dt> 
<dd>This function drags an outline of the selected window (or the window itself if the <b>OpaqueMove</b> variable is set) until the invoking pointer button is released. Double clicking within the number of milliseconds given by <b>ConstrainedMoveTime</b> warps the pointer to the center of the window and constrains the move to be either horizontal or vertical depending on which grid line is crossed. To abort a move, press another button before releasing the first button.</dd> 
<dt><b>f.nexticonmgr</b><i></i></dt> 
<dd>This function warps the pointer to the next icon manager containing any windows on the current or any succeeding screen.</dd> 
<dt><b>f.nop</b></dt> 
<dd>This function does nothing and is typically used with the <b>DefaultFunction</b> or <b>WindowFunction</b> variables or to introduce blank lines in menus.</dd> 
<dt><b>f.previconmgr</b><i></i></dt> 
<dd>This function warps the pointer to the previous icon manager containing any windows on the current or preceding screens.</dd> 
<dt><b>f.priority</b> <i>string</i></dt> 
<dd>This function sets the priority of the client owning the selected window to the numeric value of the argument <i>string</i>, which should be a signed integer in double quotes (e.g. &quot;999&quot; ). This function has an effect only if the server supports the SYNC extension.</dd> 
<dt><b>f.quit</b></dt> 
<dd>This function causes <i>twm</i> to restore the window's borders and exit. If <i>twm</i> is the first client invoked from <i>xdm</i>, this will result in a server reset.</dd> 
<dt><b>f.raise</b></dt> 
<dd>This function raises the selected window.</dd> 
<dt><b>f.raiselower</b></dt> 
<dd>This function raises the selected window to the top of the stacking order if it is occluded by any windows, otherwise the window will be lowered.</dd> 
<dt><b>f.refresh</b></dt> 
<dd>This function causes all windows to be refreshed.</dd> 
<dt><b>f.resize</b></dt> 
<dd>This function displays an outline of the selected window. Crossing a border (or setting <b>AutoRelativeResize</b>) will cause the outline to begin to rubber band until the invoking button is released. To abort a resize, press another button before releasing the first button.</dd> 
<dt><b>f.restart</b></dt> 
<dd>This function kills and restarts <i>twm</i>.</dd> 
<dt><b>f.startwm</b> <i>string</i></dt> 
<dd>This function kills <i>twm</i> and starts another window manager, as specified by <i>string</i>.</dd> 
<dt><b>f.righticonmgr</b><i></i></dt> 
<dd>This function is similar to <b>f.nexticonmgr</b> except that wrapping does not change rows.</dd> 
<dt><b>f.rightzoom</b></dt> 
<dd>This variable is similar to the <b>f.bottomzoom</b> function except that the selected window is only resized to the right half of the display.</dd> 
<dt><b>f.saveyourself</b></dt> 
<dd>This function sends a WM_SAVEYOURSELF message to the selected window if it has requested the message in its WM_PROTOCOLS window property. Clients that accept this message are supposed to checkpoint all state associated with the window and update the WM_COMMAND property as specified in the ICCCM. If the selected window has not selected for this message, the keyboard bell will be rung.</dd> 
<dt><b>f.showiconmgr</b></dt> 
<dd>This function maps the current icon manager.</dd> 
<dt><b>f.sorticonmgr</b></dt> 
<dd>This function sorts the entries in the current icon manager alphabetically. See the variable <b>SortIconManager</b>.</dd> 
<dt><b>f.title</b></dt> 
<dd>This function provides a centered, unselectable item in a menu definition. It should not be used in any other context.</dd> 
<dt><b>f.topzoom</b></dt> 
<dd>This variable is similar to the <b>f.bottomzoom</b> function except that the selected window is only resized to the top half of the display.</dd> 
<dt><b>f.unfocus</b></dt> 
<dd>This function resets the focus back to pointer-driven. This should be used when a focused window is no longer desired.</dd> 
<dt><b>f.upiconmgr</b><i></i></dt> 
<dd>This function warps the pointer to the previous row in the current icon manager, wrapping to the last row in the same column if necessary.</dd> 
<dt><b>f.vlzoom</b></dt> 
<dd>This function is a synonym for <b>f.leftzoom</b>.</dd> 
<dt><b>f.vrzoom</b></dt> 
<dd>This function is a synonym for <b>f.rightzoom</b>.</dd> 
<dt><b>f.warpring</b> <i>string</i></dt> 
<dd>This function warps the pointer to the next or previous window (as indicated by the argument <i>string</i>, which may be <b>&quot;next&quot;</b> or <b>&quot;prev&quot;</b>) specified in the <b>WindowRing</b> variable.</dd> 
<dt><b>f.warpto</b> <i>string</i></dt> 
<dd>This function warps the pointer to the window which has a name or class that matches <i>string</i>. If the window is iconified, it will be deiconified if the variable <b>WarpUnmapped</b> is set or else ignored.</dd> 
<dt><b>f.warptoiconmgr</b> <i>string</i></dt> 
<dd>This function warps the pointer to the icon manager entry associated with the window containing the pointer in the icon manager specified by the argument <i>string</i>. If <i>string</i> is empty (i.e. &quot;&quot;), the current icon manager is chosen.</dd> 
<dt><b>f.warptoscreen</b> <i>string</i></dt> 
<dd>This function warps the pointer to the screen specified by the argument <i>string</i>. <i>String</i> may be a number (e.g. <b>&quot;0&quot;</b> or <b>&quot;1&quot;</b>), the word <b>&quot;next&quot;</b> (indicating the current screen plus 1, skipping over any unmanaged screens), the word <b>&quot;back&quot;</b> (indicating the current screen minus 1, skipping over any unmanaged screens), or the word <b>&quot;prev&quot;</b> (indicating the last screen visited.</dd> 
<dt><b>f.winrefresh</b></dt> 
<dd>This function is similar to the <b>f.refresh</b> function except that only the selected window is refreshed.</dd> 
<dt><b>f.zoom</b></dt> 
<dd>This function is similar to the <b>f.fullzoom</b> function, except that the only the height of the selected window is changed.</dd>
</dl> <h2>MENUS</h2>
<p>Functions may be grouped and interactively selected using pop-up (when bound to a pointer button) or pull-down (when associated with a titlebutton) menus. Each menu specification contains the name of the menu as it will be referred to by <b>f.menu</b>, optional default foreground and background colors, the list of item names and the functions they should invoke, and optional foreground and background colors for individual items:</p>
<pre>0
<b>Menu</b> &quot;<i>menuname</i>&quot; [ (&quot;<i>deffore</i>&quot;:&quot;<i>defback</i>&quot;) ]
{
        <i>string1</i>   [ (&quot;<i>fore1</i>&quot;:&quot;<i>backn</i>&quot;)]        <i>function1</i>
        <i>string2</i>   [ (&quot;<i>fore2</i>&quot;:&quot;<i>backn</i>&quot;)]        <i>function2</i>
                .
                .
                .
        <i>stringN</i>   [ (&quot;<i>foreN</i>&quot;:&quot;<i>backN</i>&quot;)]        <i>functionN</i>
}
</pre>
<p>The <i>menuname</i> is case-sensitive. The optional <i>deffore</i> and <i>defback</i> arguments specify the foreground and background colors used on a color display to highlight menu entries. The <i>string</i> portion of each menu entry will be the text which will appear in the menu. The optional <i>fore</i> and <i>back</i> arguments specify the foreground and background colors of the menu entry when the pointer is not in the entry. These colors will only be used on a color display. The default is to use the colors specified by the <b>MenuForeground</b> and <b>MenuBackground</b> variables. The <i>function</i> portion of the menu entry is one of the functions, including any user-defined functions, or additional menus.</p>
<p>There is a special menu named <b>TwmWindows</b> which contains the names of all of the client and <i>twm</i>-supplied windows. Selecting an entry will cause the <b>WindowFunction</b> to be executed on that window. If <b>WindowFunction</b> hasn't been set, the window will be deiconified and raised.</p> <h2>ICONS</h2>
<p><i>Twm</i> supports several different ways of manipulating iconified windows. The common pixmap-and-text style may be laid out by hand or automatically arranged as described by the <b>IconRegion</b> variable. In addition, a terse grid of icon names, called an icon manager, provides a more efficient use of screen space as well as the ability to navigate among windows from the keyboard.</p>
<p>An icon manager is a window that contains names of selected or all windows currently on the display. In addition to the window name, a small button using the default iconify symbol will be displayed to the left of the name when the window is iconified. By default, clicking on an entry in the icon manager performs <b>f.iconify</b>. To change the actions taken in the icon manager, use the the <b>iconmgr</b> context when specifying button and keyboard bindings.</p>
<p>Moving the pointer into the icon manager also directs keyboard focus to the indicated window (setting the focus explicitly or else sending synthetic events <b>NoTitleFocus</b> is set). Using the <b>f.upiconmgr</b>, <b>f.downiconmgr</b> <b>f.lefticonmgr</b>, and <b>f.righticonmgr</b> functions, the input focus can be changed between windows directly from the keyboard.</p> <h2>BUGS</h2>
<p>The resource manager should have been used instead of all of the window lists.</p>
<p>The <b>IconRegion</b> variable should take a list.</p>
<p>Double clicking very fast to get the constrained move function will sometimes cause the window to move, even though the pointer is not moved.</p>
<p>If <b>IconifyByUnmapping</b> is on and windows are listed in <b>IconManagerDontShow</b> but not in <b>DontIconifyByUnmapping</b>, they may be lost if they are iconified and no bindings to <b>f.menu &quot;TwmWindows&quot;</b> or <b>f.warpto</b> are setup.</p> <h2>FILES</h2>
<pre><i>$HOME/.twmrc.&lt;screen number&gt;</i>
<i>$HOME/.twmrc</i>
<i>/usr/lib/X11/twm/system.twmrc</i></pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>DISPLAY</dt> 
<dd>This variable is used to determine which X server to use. It is also set during <b>f.exec</b> so that programs come up on the proper screen.</dd> 
<dt>HOME</dt> 
<dd>This variable is used as the prefix for files that begin with a tilde and for locating the <i>twm</i> startup file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/1-xdm/">xdm</a>(1), <a href="/docs/linux/man/1-xrdb/">xrdb</a>(1)</p> <h2>AUTHORS</h2>
<p>Tom LaStrange, Solbourne Computer; Jim Fulton, MIT X Consortium; Steve Pitschke, Stardent Computer; Keith Packard, MIT X Consortium; Dave Sternlicht, MIT X Consortium; Dave Payne, Apple Computer.</p>
