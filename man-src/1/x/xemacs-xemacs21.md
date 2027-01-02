---
title: "xemacs.xemacs21(1)"
name: "xemacs-xemacs21"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xemacs-xemacs21/"
description: "xemacs – Emacs: The Next Generation"
---

<p>xemacs – Emacs: The Next Generation</p> <h2>SYNOPSIS</h2>
<pre><code>xemacs [ command-line switches ] [ files ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>XEmacs</i> is a version of <i>Emacs</i>, compatible with and containing many improvements over <i>GNU</i> <i>Emacs</i>, written by Richard Stallman of the Free Software Foundation. It was originally based on an early release of <i>GNU Emacs Version</i> <i>19</i>, and has tracked subsequent releases of <i>GNU Emacs</i> as they have become available.</p>
<p>The primary documentation of <i>XEmacs</i> is in the <i>XEmacs Reference</i> <i>Manual</i>, which you can read on-line using Info, a subsystem of <i>XEmacs</i>. Please look there for complete and up-to-date documentation. Complete documentation on using Emacs Lisp is available on-line through the <i>XEmacs Lisp Programmer's</i> <i>Manual</i>. Both manuals also can be printed out nicely using the <i>TeX</i> formatting package.</p>
<p>The user functionality of <i>XEmacs</i> encompasses everything other <i>Emacs</i> editors do, and it is easily extensible since its editing commands are written in Lisp.</p>
<p><i>XEmacs</i> has an extensive interactive help facility, but the facility assumes that you know how to manipulate <i>XEmacs</i> windows and buffers. CTRL-h enters the Help facility. Help Tutorial (CTRL-h t) requests an interactive tutorial which can teach beginners the fundamentals of <i>XEmacs</i> in a few minutes. Help Apropos (CTRL-h a) helps you find a command given its functionality, Help Key Binding (CTRL-h k) describes a given key sequence's effect, and Help Function (CTRL-h f) describes a given Lisp function specified by name. You can also look up key sequences in the <i>XEmacs Reference Manual</i> using Lookup Key Binding (CTRL-h CTRL-k), and look up Lisp functions in the <i>XEmacs Lisp Programmer's Manual</i> using Lookup Function (CTRL-h CTRL-f). All of these help functions, and more, are available on the Help menu if you are using a window system.</p>
<p><i>XEmacs</i> has extensive GUI (graphical user interface) support when running under a window system such as <i>X</i>, including multiple frames (top-level windows), a menubar, a toolbar, horizontal and vertical scrollbars, dialog boxes, and extensive mouse support.</p>
<p><i>XEmacs</i> has full support for multiple fonts and colors, variable-width fonts, and variable-height lines, and allows for pixmaps to be inserted into a buffer. (This is used in the W3 web-browsing package and in some of the debugger and outlining interfaces, among other things.)</p>
<p><i>XEmacs</i>'s Undo can undo several steps of modification to your buffers, so it is easy to recover from editing mistakes.</p>
<p><i>XEmacs</i>'s many special packages handle mail reading (VM, MH-E and RMail) and sending (Mail), Usenet news reading and posting (GNUS), World Wide Web browsing (W3), specialized modes for editing source code in all common programming languages, syntax highlighting for many languages (Font-Lock), compiling (Compile), running subshells within <i>XEmacs</i> windows (Shell), outline editing (Outline), running a Lisp read-eval-print loop (Lisp-Interaction-Mode), and automated psychotherapy (Doctor).</p>
<p>There is an extensive reference manual, but users of other Emacsen should have little trouble adapting even without a copy. Users new to Emacs will be able to use basic features fairly rapidly by studying the tutorial and using the self-documentation features.</p>
<p><small>XEmacs Options</small></p>
<p>XEmacs accepts all standard X Toolkit command line options when run in an X Windows environment. In addition, the following options are accepted (when options imply a sequence of actions to perform, they are performed in the order encountered):</p>
<dl> 
<dt><b>-t</b><i> file</i></dt> 
<dd>Use specified <i>file</i> as the terminal instead of using stdin/stdout. This implies <b>-nw</b>.</dd> 
<dt><b>-batch</b></dt> 
<dd>Edit in batch mode. The editor will send messages to stdout. You must use the <b>-l</b>, <b>-f</b>, and <b>-eval</b> options to specify files to execute and functions to call.</dd> 
<dt><b>-nw</b></dt> 
<dd>Inhibit the use of any window-system-specific display code: use the current TTY.</dd> 
<dt><b>-debug-init</b></dt> 
<dd>Enter the debugger if an error occurs loading the init file.</dd> 
<dt><b>-unmapped</b></dt> 
<dd>Do not map the initial frame.</dd> 
<dt><b>-no-site-file</b></dt> 
<dd>Do not load the site-specific init file (site-start.el).</dd> 
<dt><b>-q, -no-init-file</b></dt> 
<dd>Do not load an init file.</dd> 
<dt><b>-no-early-packages</b></dt> 
<dd>Do not process the early packages.</dd> 
<dt><b>-vanilla</b></dt> 
<dd>Load no extra files at startup. Equivalent to the combination of <b>-q</b> , <b>-no-site-file</b> , and <b>-no-early-packages</b></dd> 
<dt><b>-u</b><i> user, </i><b>-user</b><i> user</i></dt> 
<dd>Load <i>user</i>'s init file.</dd> 
<dt><i>file</i></dt> 
<dd>Edit <i>file</i>.</dd> 
<dt><b>+</b><i>number</i></dt> 
<dd>Go to the line specified by <i>number</i> (do not insert a space between the &quot;+&quot; sign and the number).</dd> 
<dt><b>-help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-V, -version,</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-f</b><i> function, </i><b>-funcall</b><i> function</i></dt> 
<dd>Execute the lisp function <i>function</i>.</dd> 
<dt><b>-l</b><i> file, </i><b>-load</b><i> file</i></dt> 
<dd>Load the Lisp code in the file <i>file</i>.</dd> 
<dt><b>-eval</b><i> form</i></dt> 
<dd>Evaluate the Lisp form <i>form</i>.</dd> 
<dt><b>-i</b><i> file, </i><b>-insert</b><i> file</i></dt> 
<dd>Insert <i>file</i> into the current buffer.</dd> 
<dt><b>-kill</b></dt> 
<dd>Exit <i>XEmacs</i> (useful with <b>-batch</b>).</dd>
</dl>
<p><small>Using XEmacs with X Windows</small></p>
<p><i>XEmacs</i> has been tailored to work well with the X window system. If you run <i>XEmacs</i> from under X windows, it will create its own X window to display in.</p>
<p><i>XEmacs</i> can be started with the following standard X options:</p>
<dl> 
<dt><b>-visual</b><i> &lt;visualname&gt;&lt;bitdepth&gt;</i></dt> 
<dd>Select the visual that XEmacs will attempt to use. <i>&lt;visualname&gt;</i> should be one of the strings &quot;StaticColor&quot;, &quot;TrueColor&quot;, &quot;GrayScale&quot;, &quot;PseudoColor&quot; or &quot;DirectColor&quot;, and <i>&lt;bitdepth&gt;</i> should be the number of bits per pixel (example, &quot;-visual TrueColor24&quot; for a 24bit TrueColor visual) See <i>X</i>(1) for more information.</dd> 
<dt><b>-privateColormap</b></dt> 
<dd>Require XEmacs to create and use a private colormap for display. This will keep XEmacs from taking colors from the default colormap and keeping them from other clients, at the cost of causing annoying flicker when the focus changes. Use this option only if your X server does not support 24 bit visuals.</dd> 
<dt><b>-geometry</b><i> ##x##+##+##</i></dt> 
<dd>Specify the geometry of the initial window. The ##'s represent a number; the four numbers are width (characters), height (characters), X offset (pixels), and Y offset (pixels), respectively. Partial specifications of the form <i>##x##</i> or <i>+##+##</i> are also allowed. (The geometry specification is in the standard X format; see <i>X</i>(1) for more information.)</dd> 
<dt><b>-iconic</b></dt> 
<dd>Specifies that the initial window should initially appear iconified.</dd> 
<dt><b>-name</b><i> name</i></dt> 
<dd>Specifies the program name which should be used when looking up defaults in the user's X resources.</dd> 
<dt><b>-title</b><i> title, </i><b>-T</b><i> title, </i><b>-wn</b><i> title</i></dt> 
<dd>Specifies the title which should be assigned to the <i>XEmacs</i> window.</dd> 
<dt><b>-d</b><i> displayname, </i><b>-display</b><i> displayname</i></dt> 
<dd>Create the <i>XEmacs</i> window on the display specified by <i>displayname</i>. Must be the first option specified in the command line.</dd> 
<dt><b>-font</b><i> font, </i><b>-fn</b><i> font</i></dt> 
<dd>Set the <i>XEmacs</i> window's font to that specified by <i>font</i>. You will find the various <i>X</i> fonts in the <i>/usr/lib/X11/fonts</i> directory. <i>XEmacs</i> works with either fixed- or variable-width fonts, but will probably look better with a fixed-width font.</dd> 
<dt><b>-scrollbar-width</b><i> pixels</i></dt> 
<dd>Specify the width of the vertical scrollbars.</dd> 
<dt><b>-scrollbar-height</b><i> pixels</i></dt> 
<dd>Specify the height of the horizontal scrollbars.</dd> 
<dt><b>-bw</b><i> pixels, </i><b>-borderwidth</b><i> pixels</i></dt> 
<dd>Set the <i>XEmacs</i> window's border width to the number of pixels specified by <i>pixels</i>. Defaults to one pixel on each side of the window.</dd> 
<dt><b>-ib</b><i> pixels, </i><b>-internal-border-width</b><i> pixels</i></dt> 
<dd>Specify the width between a frame's border and its text, in pixels. Defaults to one pixel on each side of the window.</dd> 
<dt><b>-fg</b><i> color, </i><b>-foreground</b><i> color</i></dt> 
<dd>Sets the color of the text. <p>See the file <i>/usr/lib/X11/rgb.txt</i> for a list of valid color names.</p> </dd> 
<dt><b>-bg</b><i> color, </i><b>-background</b><i> color</i></dt> 
<dd>Sets the color of the window's background.</dd> 
<dt><b>-bd</b><i> color, </i><b>-bordercolor</b><i> color</i></dt> 
<dd>Sets the color of the window's border.</dd> 
<dt><b>-mc</b><i> color</i></dt> 
<dd>Sets the color of the mouse pointer.</dd> 
<dt><b>-cr</b><i> color</i></dt> 
<dd>Sets the color of the text cursor.</dd> 
<dt><b>-rv, -reverse</b></dt> 
<dd>Reverses the foreground and background colors (reverse video). Consider explicitly setting the foreground and background colors instead of using this option.</dd> 
<dt><b>-xrm</b><i> argument</i></dt> 
<dd>This allows you to set an arbitrary resource on the command line. <i>argument</i> should be a resource specification, as might be found in your <i>.Xresources</i> or <i>.Xdefaults</i> file.</dd>
</dl>
<p>You can also set resources, i.e. <i>X</i> default values, for your <i>XEmacs</i> windows in your <i>.Xresources</i> or <i>.Xdefaults</i> file (see <i><a href="/docs/linux/man/1-xrdb/">xrdb</a></i>(1)). Use the following format:</p>
<dl> 
 
<dd>Emacs.keyword:value</dd>
</dl>
<p>or</p>
<dl> 
 
<dd>Emacs*EmacsFrame.keyword:value</dd>
</dl>
<p>where <i>value</i> specifies the default value of <i>keyword</i>. (Some resources need the former format; some the latter.)</p>
<p>You can also set resources for a particular frame by using the format</p>
<dl> 
 
<dd>Emacs*framename.keyword:value</dd>
</dl>
<p>where <i>framename</i> is the resource name assigned to that particular frame. (Certain packages, such as VM, give their frames unique resource names, in this case &quot;VM&quot;.)</p>
<p><i>XEmacs</i> lets you set default values for the following keywords:</p>
<dl> 
<dt><b>default.attributeFont (class<b> Face.AttributeFont)</b></b></dt> 
<dd>Sets the window's text font.</dd> 
<dt><b>default.attributeForeground (<b>class</b><b> Face.AttributeForeground)</b></b></dt> 
<dd>Sets the window's text color.</dd> 
<dt><b>default.attributeBackground (<b>class</b><b> Face.AttributeBackground)</b></b></dt> 
<dd>Sets the window's background color.</dd> 
<dt><b><i>face</i><b>.attributeFont (</b><i>class</i><b> Face.AttributeFont)</b></b></dt> 
<dd>Sets the font for <i>face</i>, which should be the name of a face. Common face names are</dd>
</dl>
<p> <br/> FACE		PURPOSE <br/> default	Normal text. <br/> bold	Bold text. <br/> italic	Italicized text. <br/> bold-italic	Bold and italicized text. <br/> modeline	Modeline text. <br/> zmacs-region	Text selected with the mouse. <br/> highlight	Text highlighted when the mouse passes over. <br/> left-margin	Text in the left margin. <br/> right-margin	Text in the right margin. <br/> isearch	Text highlighted during incremental search. <br/> info-node	Text of Info menu items. <br/> info-xref	Text of Info cross references.</p>
<dl> 
<dt><b><i>face</i><b>.attributeForeground (</b><i>class</i><b> Face.AttributeForeground)</b></b></dt> 
<dd>Sets the foreground color for <i>face</i>.</dd> 
<dt><b><i>face</i><b>.attributeBackground (</b><i>class</i><b> Face.AttributeBackground)</b></b></dt> 
<dd>Sets the background color for <i>face</i>.</dd> 
<dt><b><i>face</i><b>.attributeBackgroundPixmap (</b><i>class</i><b> Face.AttributeBackgroundPixmap)</b></b></dt> 
<dd>Sets the background pixmap (stipple) for <i>face</i>.</dd> 
<dt><b><i>face</i><b>.attributeUnderline (</b><i>class</i><b> Face.AttributeUnderline)</b></b></dt> 
<dd>Whether <i>face</i> should be underlined.</dd> 
<dt><b>reverseVideo (<b>class</b><b> ReverseVideo)</b></b></dt> 
<dd>If set to <i>on</i>, the window will be displayed in reverse video. Consider explicitly setting the foreground and background colors instead of using this resource.</dd> 
<dt><b>borderWidth (<b>class</b><b> BorderWidth)</b></b></dt> 
<dd>Sets the window's border width in pixels.</dd> 
<dt><b>internalBorderWidth (<b>class</b><b> InternalBorderWidth)</b></b></dt> 
<dd>Sets the window's internal border width in pixels.</dd> 
<dt><b>borderColor (<b>class</b><b> BorderColor)</b></b></dt> 
<dd>Sets the color of the window's border.</dd> 
<dt><b>cursorColor (<b>class</b><b> Foreground)</b></b></dt> 
<dd>Sets the color of the window's text cursor.</dd> 
<dt><b>pointerColor (<b>class</b><b> Foreground)</b></b></dt> 
<dd>Sets the color of the window's mouse cursor.</dd> 
<dt><b>emacsVisual (<b>class</b><b> EmacsVisual)</b></b></dt> 
<dd>Sets the default visual <i>XEmacs</i> will try to use (as described above).</dd> 
<dt><b>privateColormap (<b>class</b><b> PrivateColormap)</b></b></dt> 
<dd>If set, <i>XEmacs</i> will default to using a private colormap.</dd> 
<dt><b>geometry (<b>class</b><b> Geometry)</b></b></dt> 
<dd>Sets the geometry of the <i>XEmacs</i> window (as described above).</dd> 
<dt><b>iconic (<b>class</b><b> Iconic)</b></b></dt> 
<dd>If set to on, the <i>XEmacs</i> window will initially appear as an icon.</dd> 
<dt><b>menubar (<b>class</b><b> Menubar)</b></b></dt> 
<dd>Whether the <i>XEmacs</i> window will have a menubar. Defaults to true.</dd> 
<dt><b>initiallyUnmapped (<b>class</b><b> InitiallyUnmapped)</b></b></dt> 
<dd>Whether <i>XEmacs</i> will leave the initial frame unmapped when it starts up.</dd> 
<dt><b>barCursor (<b>class</b><b> BarCursor)</b></b></dt> 
<dd>Whether the cursor should be a bar instead of the traditional box.</dd> 
<dt><b>title (<b>class</b><b> Title)</b></b></dt> 
<dd>Sets the title of the <i>XEmacs</i> window.</dd> 
<dt><b>iconName (<b>class</b><b> Title)</b></b></dt> 
<dd>Sets the icon name for the <i>XEmacs</i> window icon.</dd> 
<dt><b>scrollBarWidth (<b>class</b><b> ScrollBarWidth)</b></b></dt> 
<dd>Sets the width of the vertical scrollbars, in pixels. A width of 0 means no vertical scrollbars.</dd> 
<dt><b>scrollBarHeight (<b>class</b><b> ScrollBarHeight)</b></b></dt> 
<dd>Sets the height of the horizontal scrollbars, in pixels. A height of 0 means no horizontal scrollbars.</dd> 
<dt><b>scrollBarPlacement (<b>class</b><b> ScrollBarPlacement)</b></b></dt> 
<dd>Sets the position of vertical and horizontal scrollbars. Should be one of the strings &quot;top-left&quot;, &quot;bottom-left&quot;, &quot;top-right&quot;, or &quot;bottom-right&quot;. The default is &quot;bottom-right&quot; for the Motif and Lucid scrollbars and &quot;bottom-left&quot; for the Athena scrollbars.</dd> 
<dt><b>topToolBarHeight (<b>class</b><b> TopToolBarHeight)</b></b></dt> 
<dd>Sets the height of the top toolbar, in pixels. 0 means no top toolbar.</dd> 
<dt><b>bottomToolBarHeight (<b>class</b><b> BottomToolBarHeight)</b></b></dt> 
<dd>Sets the height of the bottom toolbar, in pixels. 0 means no bottom toolbar.</dd> 
<dt><b>leftToolBarWidth (<b>class</b><b> LeftToolBarWidth)</b></b></dt> 
<dd>Sets the width of the left toolbar, in pixels. 0 means no left toolbar.</dd> 
<dt><b>rightToolBarWidth (<b>class</b><b> RightToolBarWidth)</b></b></dt> 
<dd>Sets the width of the right toolbar, in pixels. 0 means no right toolbar.</dd> 
<dt><b>topToolBarShadowColor (<b>class</b><b> TopToolBarShadowColor)</b></b></dt> 
<dd>Sets the color of the top shadows for the toolbars. (For all toolbars, <b>not</b> just the toolbar at the top of the frame.)</dd> 
<dt><b>bottomToolBarShadowColor (<b>class</b><b> BottomToolBarShadowColor)</b></b></dt> 
<dd>Sets the color of the bottom shadows for the toolbars. (For all toolbars, <b>not</b> just the toolbar at the bottom of the frame.)</dd> 
<dt><b>topToolBarShadowPixmap (<b>class</b><b> TopToolBarShadowPixmap)</b></b></dt> 
<dd>Sets the pixmap of the top shadows for the toolbars. (For all toolbars, <b>not</b> just the toolbar at the top of the frame.) If set, this resource overrides the corresponding color resource.</dd> 
<dt><b>bottomToolBarShadowPixmap (<b>class</b><b> BottomToolBarShadowPixmap)</b></b></dt> 
<dd>Sets the pixmap of the bottom shadows for the toolbars. (For all toolbars, <b>not</b> just the toolbar at the bottom of the frame.) If set, this resource overrides the corresponding color resource.</dd> 
<dt><b>toolBarShadowThickness (<b>class</b><b> ToolBarShadowThickness)</b></b></dt> 
<dd>Thickness of the shadows around the toolbars, in pixels.</dd> 
<dt><b>visualBell (<b>class</b><b> VisualBell)</b></b></dt> 
<dd>Whether XEmacs should flash the screen rather than making an audible beep.</dd> 
<dt><b>bellVolume (<b>class</b><b> BellVolume)</b></b></dt> 
<dd>Volume of the audible beep. Range is 0 through 100.</dd> 
<dt><b>useBackingStore (<b>class</b><b> UseBackingStore)</b></b></dt> 
<dd>Whether <i>XEmacs</i> should set the backing-store attribute of the <i>X</i> windows it creates. This increases the memory usage of the <i>X</i> server but decreases the amount of <i>X</i> traffic necessary to update the screen, and is useful when the connection to the <i>X</i> server goes over a low-bandwidth line such as a modem connection.</dd> 
<dt><b>textPointer (<b>class</b><b> Cursor)</b></b></dt> 
<dd>The cursor to use when the mouse is over text.</dd> 
<dt><b>selectionPointer (<b>class</b><b> Cursor)</b></b></dt> 
<dd>The cursor to use when the mouse is over a mouse-highlighted text region.</dd> 
<dt><b>spacePointer (<b>class</b><b> Cursor)</b></b></dt> 
<dd>The cursor to use when the mouse is over a blank space in a buffer (that is, after the end of a line or after the end-of-file).</dd> 
<dt><b>modeLinePointer (<b>class</b><b> Cursor)</b></b></dt> 
<dd>The cursor to use when the mouse is over a mode line.</dd> 
<dt><b>gcPointer (<b>class</b><b> Cursor)</b></b></dt> 
<dd>The cursor to display when a garbage-collection is in progress.</dd> 
<dt><b>scrollbarPointer (<b>class</b><b> Cursor)</b></b></dt> 
<dd>The cursor to use when the mouse is over the scrollbar.</dd> 
<dt><b>pointerColor (<b>class</b><b> Foreground)</b></b></dt> 
<dd>The foreground color of the mouse cursor.</dd> 
<dt><b>pointerBackground (<b>class</b><b> Background)</b></b></dt> 
<dd>The background color of the mouse cursor.</dd>
</dl>
<p><small>Using the Mouse</small></p>
<p>The following lists the mouse button bindings for the <i>XEmacs</i> window under X11.</p>
<p> <br/> MOUSE BUTTON	FUNCTION <br/> left	Set point or make a text selection. <br/> middle	Paste text. <br/> right	Pop up a menu of options. <br/> SHIFT-left	Extend a selection. <br/> CTRL-left	Make a selection and insert it at point. <br/> CTRL-middle	Set point and move selected text there. <br/> CTRL-SHIFT-left	Make a selection, delete it, and insert it at point. <br/> META-left	Make a rectangular selection.</p> <h2>FILES</h2>
<p>Lisp code is read at startup from the user's init file, <b>$HOME/.emacs</b>.</p>
<p>/usr/local/info - files for the Info documentation browser (a subsystem of <i>XEmacs</i>) to refer to. The complete text of the <i>XEmacs Reference Manual</i> and the <i>XEmacs Lisp Programmer's Manual</i> is included in a convenient tree structured form.</p>
<p>/usr/local/lib/xemacs-$VERSION/info - the Info files may be here instead.</p>
<p>/usr/local/lib/xemacs-$VERSION/lisp/* - Lisp source files and compiled files that define most editing commands. The files are contained in subdirectories, categorized by function or individual package. Some are preloaded; others are autoloaded from these directories when used.</p>
<p>/usr/local/lib/xemacs-$VERSION/etc - some files of information, pixmap files, other data files used by certain packages, etc.</p>
<p>/usr/local/lib/xemacs-$VERSION/$CONFIGURATION - various programs that are used with XEmacs.</p>
<p>/usr/local/lib/xemacs-$VERSION/$CONFIGURATION/DOC - contains the documentation strings for the Lisp primitives and preloaded Lisp functions of <i>XEmacs</i>. They are stored here to reduce the size of <i>XEmacs</i> proper.</p>
<p>/usr/local/lib/xemacs/site-lisp - locally-provided Lisp files.</p> <h2>BUGS AND HELP</h2>
<p>There is a newsgroup, comp.emacs.xemacs, for reporting <i>XEmacs</i> bugs and fixes and requesting help. But before reporting something as a bug, please try to be sure that it really is a bug, not a misunderstanding or a deliberate feature. We ask you to read the section ``Reporting XEmacs Bugs'' near the end of the reference manual (or Info system) for hints on how and when to report bugs. Also, include the version number of the <i>XEmacs</i> you are running and the system you are running it on in <i>every</i> bug report that you send in. Finally, the more you can isolate the cause of a bug and the conditions it happens under, the more likely it is to be fixed, so please take the time to do so.</p>
<p>The newsgroup is bidirectionally gatewayed to and from the mailing list xemacs@xemacs.org. You can read the list instead of the newsgroup if you do not have convenient Usenet news access. To request to be added to the mailing list, send mail to xemacs-request@xemacs.org. (Do not send mail to the list itself.)</p>
<p>The <i>XEmacs</i> maintainers read the newsgroup regularly and will attempt to fix bugs reported in a timely fashion. However, not every message will get a response from one of the maintainers. Note that there are many people other than the maintainers who read the newsgroup, and will usually be of assistance in helping with any problems encountered.</p>
<p>If you need more personal assistance than can be provided by the newsgroup, look in the SERVICE file (see above) for a list of people who offer it.</p>
<p>For more information about XEmacs mailing lists, see the file /usr/local/lib/xemacs-$VERSION/etc/MAILINGLISTS.</p> <h2>UNRESTRICTIONS</h2>
<p><i>XEmacs</i> is free; anyone may redistribute copies of <i>XEmacs</i> to anyone under the terms stated in the <i>XEmacs</i> General Public License, a copy of which accompanies each copy of <i>XEmacs</i> and which also appears in the reference manual.</p>
<p>Copies of <i>XEmacs</i> may sometimes be received packaged with distributions of Unix systems, but it is never included in the scope of any license covering those systems. Such inclusion violates the terms on which distribution is permitted. In fact, the primary purpose of the General Public License is to prohibit anyone from attaching any other restrictions to redistribution of <i>XEmacs</i>.</p> <h2>SEE ALSO</h2>
<p>X(1), <a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a>(1), <a href="/docs/linux/man/1-xterm/">xterm</a>(1), <a href="/docs/linux/man/1-xrdb/">xrdb</a>(1), <a href="/docs/linux/man/1-emacs/">emacs</a>(1), <a href="/docs/linux/man/1-vi/">vi</a>(1)</p> <h2>AUTHORS</h2>
<p><i>XEmacs</i> was written by Steve Baur &lt;steve@xemacs.org&gt;, Martin Buchholz &lt;martin@xemacs.org&gt;, Richard Mlynarik &lt;mly@adoc.xerox.com&gt;, Hrvoje Niksic &lt;hniksic@xemacs.org&gt;, Chuck Thompson &lt;cthomp@xemacs.org&gt;, Ben Wing &lt;ben@xemacs.org&gt;, Jamie Zawinski &lt;jwz@jwz.org&gt;, and many others. It was based on an early version of <i>GNU Emacs Version</i> <i>19</i>, written by Richard Stallman &lt;rms@gnu.org&gt; of the Free Software Foundation, and has tracked subsequent releases of <i>GNU Emacs</i> as they have become available. It was originally written by Lucid, Inc. (now defunct) and was called <i>Lucid</i> <i>Emacs</i>.</p>
<p>Chuck Thompson wrote the <i>XEmacs</i> redisplay engine, maintains the <i>XEmacs</i> FTP and WWW sites, and has put out all releases of <i>XEmacs</i> since 19.11 (the first release called <i>XEmacs</i>). Ben Wing wrote the Asian-language support, the on-line documentation (including this man page and much of the FAQ), the external widget code, and retooled or rewrote most of the basic, low-level <i>XEmacs</i> subsystems. Jamie Zawinski put out all releases of <i>Lucid</i> <i>Emacs</i>, from the first (19.0) through the last (19.10), and was the primary code contributor for all of these releases. Richard Mlynarik rewrote the <i>XEmacs</i> Lisp-object allocation system, improved the keymap and minibuffer code, and did the initial synching of <i>XEmacs</i> with <i>GNU Emacs Version</i> <i>19</i>.</p>
<p>Many others have also contributed significantly. For more detailed information, including a long history of <i>XEmacs</i> from multiple viewpoints and pretty pictures and bios of the major <i>XEmacs</i> contributors, see the <i>XEmacs About Page</i> (the About XEmacs option on the Help menu).</p> <h2>MORE INFORMATION</h2>
<p>For more information about <i>XEmacs</i>, see the <i>XEmacs About Page</i> (mentioned above), look in the file /usr/local/lib/xemacs-$VERSION/etc/NEWS, or point your Web browser at</p>
<p>http://www.xemacs.org/</p>
<p>for up-to-the-minute information about <i>XEmacs</i>.</p>
<p>The <i>XEmacs</i> FAQ (Frequently Asked Questions) can be found at the Web site just listed. A possibly out-of-date version is also accessible through the Info system inside of <i>XEmacs</i>.</p>
<p>The latest version of <i>XEmacs</i> can be downloaded using anonymous FTP from</p>
<p>ftp://ftp.xemacs.org/pub/xemacs/</p>
<p>or from a mirror site near you. Mirror sites are listed in the file etc/FTP in the XEmacs distribution or see the Web site for an up-to-date list of mirror sites.</p>
