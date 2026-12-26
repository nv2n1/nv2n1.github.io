---
title: "emacs-nox(1)"
name: "emacs-nox"
section: "1"
letter: "e"
url: "/docs/linux/man/1-emacs-nox/"
description: "emacs – GNU project Emacs editor"
---

<p>emacs – GNU project Emacs editor</p> <h2>SYNOPSIS</h2>
<pre><code>emacs [ command-line switches ] [ files ...
  ]</code></pre><h2>DESCRIPTION</h2>
<p><i>GNU Emacs</i> is a version of <i>Emacs</i>, written by the author of the original (PDP-10) <i>Emacs</i>, Richard Stallman. The user functionality of GNU Emacs encompasses everything other editors do, and it is easily extensible since its editing commands are written in Lisp.</p>
<p>The primary documentation of GNU Emacs is in the GNU Emacs Manual, which you can read using Info, either from Emacs or as a standalone program. Please look there for complete and up-to-date documentation. This man page is updated only when someone volunteers to do so.</p>
<p><i>Emacs</i> has an extensive interactive help facility, but the facility assumes that you know how to manipulate <i>Emacs</i> windows and buffers. CTRL-h or F1 enters the Help facility. Help Tutorial (CTRL-h t) starts an interactive tutorial to quickly teach beginners the fundamentals of <i>Emacs.</i> Help Apropos (CTRL-h a) helps you find a command with a name matching a given pattern, Help Key (CTRL-h k) describes a given key sequence, and Help Function (CTRL-h f) describes a given Lisp function.</p>
<p><i>GNU Emacs</i>'s many special packages handle mail reading (RMail) and sending (Mail), outline editing (Outline), compiling (Compile), running subshells within <i>Emacs</i> windows (Shell), running a Lisp read-eval-print loop (Lisp-Interaction-Mode), automated psychotherapy (Doctor), and much more.</p> <h3>Emacs Options</h3>
<p>The following options are of general interest:</p> <dl> 
<dt><i>file</i></dt> 
<dd>Edit <i>file</i>.</dd> 
<dt><b>--file=</b><i>file, </i><b>--find-file=</b><i>file, </i><b>--visit=</b><i>file</i></dt> 
<dd>The same as specifying <i>file</i> directly as an argument.</dd> 
<dt><b>+</b><i>number</i></dt> 
<dd>Go to the line specified by <i>number</i> (do not insert a space between the &quot;+&quot; sign and the number). This applies only to the next file specified.</dd> 
<dt><b>+</b><i>line:column</i></dt> 
<dd>Go to the specified <i>line</i> and <i>column</i>.</dd> 
<dt><b>--chdir=</b><i>directory</i></dt> 
<dd>Change to <i>directory</i>.</dd> 
<dt><b>-q</b>, <b>--no-init-file</b></dt> 
<dd>Do not load an init file.</dd> 
<dt><b>-nl</b>, <b>--no-shared-memory</b></dt> 
<dd>Do not use shared memory.</dd> 
<dt><b>--no-site-file</b></dt> 
<dd>Do not load the site-wide startup file.</dd> 
<dt><b>-nsl</b>, <b>--no-site-lisp</b></dt> 
<dd>Do not add site-lisp directories to load-path.</dd> 
<dt><b>--no-desktop</b></dt> 
<dd>Do not load a saved desktop.</dd> 
<dt><b>-Q</b>, <b>--quick</b></dt> 
<dd>Similar to &quot;-q --no-site-file --no-splash&quot;. Also, avoid processing X resources.</dd> 
<dt><b>--no-splash</b></dt> 
<dd>Do not display a splash screen during start-up.</dd> 
<dt><b>--debug-init</b></dt> 
<dd>Enable <i>Emacs</i> Lisp debugger during the processing of the user init file <b>~/.emacs</b>. This is useful for debugging problems in the init file.</dd> 
<dt><b>-u</b><i> user, </i><b>--user=</b><i>user</i></dt> 
<dd>Load <i>user</i>'s init file instead of your own.</dd> 
<dt><b>--init-directory=</b><i>directory</i></dt> 
<dd>Start emacs with user-emacs-directory set to <i>directory</i>.</dd> 
<dt><b>-t</b><i> file, </i><b>--terminal=</b><i>file</i></dt> 
<dd>Use specified <i>file</i> as the terminal instead of using stdin/stdout. This must be the first argument specified in the command line.</dd> 
<dt><b>--daemon</b><i>[=name], </i><b>--bg-daemon</b><i>[=name]</i></dt> 
<dd>Start Emacs as a daemon, enabling the Emacs server and disconnecting from the terminal. You can then use the emacsclient (see <b><a href="/docs/linux/man/1-emacsclient/">emacsclient</a></b>(1)) command to connect to the server (with optional <i>name</i>).</dd> 
<dt><b>--fg-daemon</b><i>[=name]</i></dt> 
<dd>Like &quot;--bg-daemon&quot;, but don't disconnect from the terminal.</dd> 
<dt><b>--version</b></dt> 
<dd>Display <i>Emacs</i> version information and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl> <p>The following options are Lisp-oriented (these options are processed in the order encountered):</p> <dl> 
<dt><b>-f</b><i> function, </i><b>--funcall=</b><i>function</i></dt> 
<dd>Execute the lisp function <i>function</i>.</dd> 
<dt><b>-l</b><i> file, </i><b>--load=</b><i>file</i></dt> 
<dd>Load the lisp code in the file <i>file</i>.</dd> 
<dt><b>--eval=</b><i>expr, </i><b>--execute=</b><i>expr</i></dt> 
<dd>Evaluate the Lisp expression <i>expr</i>.</dd>
</dl> <p>The following options are useful when running <i>Emacs</i> as a batch editor:</p> <dl> 
<dt><b>--batch</b></dt> 
<dd>Edit in batch mode. The editor will send messages to stderr. You must use -l and -f options to specify files to execute and functions to call.</dd> 
<dt><b>--script</b><i> file</i></dt> 
<dd>Run <i>file</i> as an Emacs Lisp script.</dd> 
<dt><b>--insert=</b><i>file</i></dt> 
<dd>Insert contents of <i>file</i> into the current buffer.</dd> 
<dt><b>--kill</b></dt> 
<dd>Exit <i>Emacs</i> while in batch mode.</dd> 
<dt><b>-L</b><i> dir, </i><b>--directory=</b><i>dir</i></dt> 
<dd>Add <i>dir</i> to the list of directories <i>Emacs</i> searches for Lisp files.</dd>
</dl> <h3>Using Emacs with X</h3>
<p><i>Emacs</i> has been tailored to work well with the X Window System. If you run <i>Emacs</i> from under X windows, it will create its own X window to display in. You will probably want to start the editor as a background process so that you can continue using your original window.</p>
<p><i>Emacs</i> can be started with the following X switches:</p> <dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Specify the name which should be assigned to the initial <i>Emacs</i> window. This controls looking up X resources as well as the window title.</dd> 
<dt><b>--no-x-resources</b></dt> 
<dd>Do not load X resources.</dd> 
<dt><b>-T</b><i> name, </i><b>--title=</b><i>name</i></dt> 
<dd>Specify the title for the initial X window.</dd> 
<dt><b>-r</b>, <b>-rv</b>, <b>--reverse-video</b></dt> 
<dd>Display the <i>Emacs</i> window in reverse video.</dd> 
<dt><b>-fn</b><i> font, </i><b>--font=</b><i>font</i></dt> 
<dd>Set the <i>Emacs</i> window's font to that specified by <i>font</i>. You will find the various <i>X</i> fonts in the <i>/usr/lib/X11/fonts</i> directory. Note that <i>Emacs</i> will only accept fixed width fonts. Under the X11 Release 4 font-naming conventions, any font with the value &quot;m&quot; or &quot;c&quot; in the eleventh field of the font name is a fixed width font. Furthermore, fonts whose name are of the form <i>width</i>x<i>height</i> are generally fixed width, as is the font <i>fixed</i>. See <b><a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a></b>(1) for more information. <p>When you specify a font, be sure to put a space between the switch and the font name.</p> </dd> 
<dt><b>--xrm=</b><i>resources</i></dt> 
<dd>Set additional X resources.</dd> 
<dt><b>--color, --color=</b><i>mode</i></dt> 
<dd>Override color mode for character terminals; <i>mode</i> defaults to &quot;auto&quot;, and can also be &quot;never&quot;, &quot;auto&quot;, &quot;always&quot;, or a mode name like &quot;ansi8&quot;.</dd> 
<dt><b>-bw</b><i> pixels, </i><b>--border-width=</b><i>pixels</i></dt> 
<dd>Set the <i>Emacs</i> window's border width to the number of pixels specified by <i>pixels</i>. Defaults to one pixel on each side of the window.</dd> 
<dt><b>-ib</b><i> pixels, </i><b>--internal-border=</b><i>pixels</i></dt> 
<dd>Set the window's internal border width to the number of pixels specified by <i>pixels</i>. Defaults to one pixel of padding on each side of the window.</dd> 
<dt><b>-g</b><i> geometry, </i><b>--geometry=</b><i>geometry</i></dt> 
<dd>Set the <i>Emacs</i> window's width, height, and position as specified. The geometry specification is in the standard X format; see <b><a href="/docs/linux/man/7-x/">X</a></b>(7) for more information. The width and height are specified in characters; the default for GUI frames is a width of 80 and a height between 35 and 40, depending on the OS and the window manager. See the Emacs manual, section &quot;Options for Window Size and Position&quot;, for information on how window sizes interact with selecting or deselecting the tool bar, tab bar and menu bar.</dd> 
<dt><b>-lsp</b><i> pixels, </i><b>--line-spacing=</b><i>pixels</i></dt> 
<dd>Additional space to put between lines.</dd> 
<dt><b>-vb</b>, <b>--vertical-scroll-bars</b></dt> 
<dd>Enable vertical scrollbars.</dd> 
<dt><b>-fh</b>, <b>--fullheight</b></dt> 
<dd>Make the first frame as high as the screen.</dd> 
<dt><b>-fs</b>, <b>--fullscreen</b></dt> 
<dd>Make the first frame fullscreen.</dd> 
<dt><b>-fw</b>, <b>--fullwidth</b></dt> 
<dd>Make the first frame as wide as the screen.</dd> 
<dt><b>-mm</b>, <b>--maximized</b></dt> 
<dd>Maximize the first frame, like &quot;-fw -fh&quot;.</dd> 
<dt><b>-fg</b><i> color, </i><b>--foreground-color=</b><i>color</i></dt> 
<dd>On color displays, set the color of the text. <p>Use the command <i>M-x list-colors-display</i> for a list of valid color names.</p> </dd> 
<dt><b>-bg</b><i> color, </i><b>--background-color=</b><i>color</i></dt> 
<dd>On color displays, set the color of the window's background.</dd> 
<dt><b>-bd</b><i> color, </i><b>--border-color=</b><i>color</i></dt> 
<dd>On color displays, set the color of the window's border.</dd> 
<dt><b>-cr</b><i> color, </i><b>--cursor-color=</b><i>color</i></dt> 
<dd>On color displays, set the color of the window's text cursor.</dd> 
<dt><b>-ms</b><i> color, </i><b>--mouse-color=</b><i>color</i></dt> 
<dd>On color displays, set the color of the window's mouse cursor.</dd> 
<dt><b>-d</b><i> displayname, </i><b>--display=</b><i>displayname</i></dt> 
<dd>Create the <i>Emacs</i> window on the display specified by <i>displayname</i>. Must be the first option specified in the command line.</dd> 
<dt><b>-nbi</b>, <b>--no-bitmap-icon</b></dt> 
<dd>Do not use picture of gnu for Emacs icon.</dd> 
<dt><b>--iconic</b></dt> 
<dd>Start <i>Emacs</i> in iconified state.</dd> 
<dt><b>-nbc</b>, <b>--no-blinking-cursor</b></dt> 
<dd>Disable blinking cursor.</dd> 
<dt><b>--parent-id=</b><i>xid</i></dt> 
<dd>Set parent window.</dd> 
<dt><b>-nw</b>, <b>--no-window-system</b></dt> 
<dd>Tell <i>Emacs</i> not to create a graphical frame. If you use this switch when invoking <i>Emacs</i> from an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) window, display is done in that window.</dd> 
<dt><b>-D</b>, <b>--basic-display</b></dt> 
<dd>This option disables many display features; use it for debugging Emacs.</dd>
</dl> <p>You can set <i>X</i> default values for your <i>Emacs</i> windows in your <i>.Xresources</i> file (see <b><a href="/docs/linux/man/1-xrdb/">xrdb</a></b>(1)). Use the following format:</p>
<dl> 
 
<dd>emacs.<i>keyword</i>:<i>value</i></dd>
</dl>
<p>where <i>value</i> specifies the default value of <i>keyword</i>. <i>Emacs</i> lets you set default values for the following keywords:</p> <dl> 
<dt><b>background</b> (class <b>Background</b>)</dt> 
<dd>For color displays, sets the window's background color.</dd> 
<dt><b>bitmapIcon</b> (class <b>BitmapIcon</b>)</dt> 
<dd>If <b>bitmapIcon</b>'s value is set to <i>on</i>, the window will iconify into the &quot;kitchen sink.&quot;</dd> 
<dt><b>borderColor</b> (class <b>BorderColor</b>)</dt> 
<dd>For color displays, sets the color of the window's border.</dd> 
<dt><b>borderWidth</b> (class <b>BorderWidth</b>)</dt> 
<dd>Sets the window's border width in pixels.</dd> 
<dt><b>cursorColor</b> (class <b>Foreground</b>)</dt> 
<dd>For color displays, sets the color of the window's text cursor.</dd> 
<dt><b>cursorBlink</b> (class <b>CursorBlink</b>)</dt> 
<dd>Specifies whether to make the cursor blink. The default is <i>on</i>. Use <i>off</i> or <i>false</i> to turn cursor blinking off.</dd> 
<dt><b>font</b> (class <b>Font</b>)</dt> 
<dd>Sets the window's text font.</dd> 
<dt><b>foreground</b> (class <b>Foreground</b>)</dt> 
<dd>For color displays, sets the window's text color.</dd> 
<dt><b>fullscreen</b> (class <b>Fullscreen</b>)</dt> 
<dd>The desired fullscreen size. The value can be one of <i>fullboth</i>, <i>maximized</i>, <i>fullwidth</i>, or <i>fullheight</i>, which correspond to the command-line options &quot;-fs&quot;, &quot;-mm&quot;, &quot;-fw&quot;, and &quot;-fh&quot;, respectively. Note that this applies to the initial frame only.</dd> 
<dt><b>geometry</b> (class <b>Geometry</b>)</dt> 
<dd>Sets the geometry of the <i>Emacs</i> window (as described above).</dd> 
<dt><b>iconName</b> (class <b>Title</b>)</dt> 
<dd>Sets the icon name for the <i>Emacs</i> window icon.</dd> 
<dt><b>internalBorder</b> (class <b>BorderWidth</b>)</dt> 
<dd>Sets the window's internal border width in pixels.</dd> 
<dt><b>lineSpacing</b> (class <b>LineSpacing</b>)</dt> 
<dd>Additional space (&quot;leading&quot;) between lines, in pixels.</dd> 
<dt><b>menuBar</b> (class <b>MenuBar</b>)</dt> 
<dd>Gives frames menu bars if <i>on</i>; don't have menu bars if <i>off</i>. See the Emacs manual, sections &quot;Lucid Resources&quot; and &quot;Motif Resources&quot;, for how to control the appearance of the menu bar if you have one.</dd> 
<dt><b>minibuffer</b> (class <b>Minibuffer</b>)</dt> 
<dd>If <i>none</i>, don't make a minibuffer in this frame. It will use a separate minibuffer frame instead.</dd> 
<dt><b>paneFont</b> (class <b>Font</b>)</dt> 
<dd>Font name for menu pane titles, in non-toolkit versions of <i>Emacs</i>.</dd> 
<dt><b>pointerColor</b> (class <b>Foreground</b>)</dt> 
<dd>For color displays, sets the color of the window's mouse cursor.</dd> 
<dt><b>privateColormap</b> (class <b>PrivateColormap</b>)</dt> 
<dd>If <i>on</i>, use a private color map, in the case where the &quot;default visual&quot; of class <b>PseudoColor</b> and <b>Emacs</b> is using it.</dd> 
<dt><b>reverseVideo</b> (class <b>ReverseVideo</b>)</dt> 
<dd>If <b>reverseVideo</b>'s value is set to <i>on</i>, the window will be displayed in reverse video.</dd> 
<dt><b>screenGamma</b> (class <b>ScreenGamma</b>)</dt> 
<dd>Gamma correction for colors, equivalent to the frame parameter &quot;screen-gamma&quot;.</dd> 
<dt><b>scrollBarWidth</b> (class <b>ScrollBarWidth</b>)</dt> 
<dd>The scroll bar width in pixels, equivalent to the frame parameter &quot;scroll-bar-width&quot;.</dd> 
<dt><b>selectionFont</b> (class <b>SelectionFont</b>)</dt> 
<dd>Font name for pop-up menu items, in non-toolkit versions of <i>Emacs</i>. (For toolkit versions, see the Emacs manual, sections &quot;Lucid Resources&quot; and &quot;Motif Resources&quot;.)</dd> 
<dt><b>selectionTimeout</b> (class <b>SelectionTimeout</b>)</dt> 
<dd>Number of milliseconds to wait for a selection reply. A value of 0 means wait as long as necessary.</dd> 
<dt><b>synchronous</b> (class <b>Synchronous</b>)</dt> 
<dd>Run Emacs in synchronous mode if <i>on</i>. Synchronous mode is useful for debugging X problems.</dd> 
<dt><b>title</b> (class <b>Title</b>)</dt> 
<dd>Sets the title of the <i>Emacs</i> window.</dd> 
<dt><b>toolBar</b> (class <b>ToolBar</b>)</dt> 
<dd>Number of lines to reserve for the tool bar.</dd> 
<dt><b>tabBar</b> (class <b>TabBar</b>)</dt> 
<dd>Number of lines to reserve for the tab bar.</dd> 
<dt><b>useXIM</b> (class <b>UseXIM</b>)</dt> 
<dd>Turns off use of X input methods (XIM) if <i>false</i> or <i>off</i>.</dd> 
<dt><b>verticalScrollBars</b> (class <b>ScrollBars</b>)</dt> 
<dd>Gives frames scroll bars if <i>on</i>; suppresses scroll bars if <i>off</i>.</dd> 
<dt><b>visualClass</b> (class <b>VisualClass</b>)</dt> 
<dd>Specify the &quot;visual&quot; that X should use. This tells X how to handle colors. The value should start with one of <i>TrueColor</i>, <i>PseudoColor</i>, <i>DirectColor</i>, <i>StaticColor</i>, <i>GrayScale</i>, and <i>StaticGray</i>, followed by <b>-</b><i>depth,</i> where <i>depth</i> is the number of color planes.</dd>
</dl> <h2>MANUALS</h2>
<p>You can order printed copies of the GNU Emacs Manual from the Free Software Foundation, which develops GNU software. See the online store at &lt;https://shop.fsf.org/&gt;. <br/> Your local administrator might also have copies available. As with all software and publications from FSF, everyone is permitted to make and distribute copies of the Emacs manual. The Texinfo source to the manual is also included in the Emacs source distribution.</p> <h2>FILES</h2>
<p>/usr/local/share/info — files for the Info documentation browser. The complete text of the Emacs reference manual is included in a convenient tree structured form. This includes the Emacs Lisp Reference Manual, useful to anyone wishing to write programs in the Emacs Lisp extension language, and the Introduction to Programming in Emacs Lisp.</p>
<p>/usr/local/share/emacs/$VERSION/lisp — Lisp source files and compiled files that define most editing commands. Some are preloaded; others are autoloaded from this directory when used.</p>
<p>/usr/local/libexec/emacs/$VERSION/$ARCH — various programs that are used with GNU Emacs.</p>
<p>/usr/local/share/emacs/$VERSION/etc — various files of information.</p>
<p>/usr/local/share/emacs/$VERSION/etc/DOC.* — contains the documentation strings for the Lisp primitives and preloaded Lisp functions of GNU Emacs. They are stored here to reduce the size of Emacs proper.</p>
 <h2>BUGS</h2>
<p>There is a mailing list, bug-gnu-emacs@gnu.org, for reporting Emacs bugs and fixes. But before reporting something as a bug, please try to be sure that it really is a bug, not a misunderstanding or a deliberate feature. We ask you to read the section &quot;Reporting Bugs&quot; in the Emacs manual for hints on how and when to report bugs. Also, include the version number of the Emacs you are running in <i>every</i> bug report that you send in. Bugs tend actually to be fixed if they can be isolated, so it is in your interest to report them in such a way that they can be easily reproduced.</p>
<p>Do not expect a personal answer to a bug report. The purpose of reporting bugs is to get them fixed for everyone in the next release, if possible. For personal assistance, consult the service directory at &lt;https://www.fsf.org/resources/service/&gt; for a list of people who offer it.</p>
<p>Please do not send anything but bug reports to this mailing list. For other Emacs lists, see &lt;https://savannah.gnu.org/mail/?group=emacs&gt;.</p> <h2>UNRESTRICTIONS</h2>
<p><i>Emacs</i> is free; anyone may redistribute copies of <i>Emacs</i> to anyone under the terms stated in the GNU General Public License, a copy of which accompanies each copy of <i>Emacs</i> and which also appears in the reference manual.</p>
<p>Copies of <i>Emacs</i> may sometimes be received packaged with distributions of Unix systems, but it is never included in the scope of any license covering those systems. Such inclusion violates the terms on which distribution is permitted. In fact, the primary purpose of the GNU General Public License is to prohibit anyone from attaching any other restrictions to redistribution of <i>Emacs</i>.</p>
<p>Richard Stallman encourages you to improve and extend <i>Emacs</i>, and urges that you contribute your extensions to the GNU library. Eventually GNU (Gnu's Not Unix) will be a complete replacement for Unix. Everyone will be free to use, copy, study and change the GNU system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-emacsclient/">emacsclient</a></b>(1), <b><a href="/docs/linux/man/1-etags/">etags</a></b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a></b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1), <b><a href="/docs/linux/man/1-xrdb/">xrdb</a></b>(1)</p> <h2>AUTHORS</h2>
<p><i>Emacs</i> was written by Richard Stallman and the Free Software Foundation. For detailed credits and acknowledgments, see the GNU Emacs manual.</p> <h2>COPYING</h2>
<p>Copyright 1995-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this document provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this document under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this document into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Free Software Foundation.</p>
<p>There is NO WARRANTY, to the extent permitted by law.</p>
