---

title: "tuxpaint(1)"
name: "tuxpaint"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tuxpaint/"
description: "tuxpaint – \"Tux Paint\", a drawing program for young children."
---

<p>tuxpaint -- &quot;Tux Paint&quot;, a drawing program for young children.</p>
 <h2>SYNOPSYS</h2>
<p><b>tuxpaint</b> [--help --version --verbose-version --usage --copying]</p>

<dl> 
<dt><b>tuxpaint</b></dt> 
<dd>[--fullscreen {yes|native|no}] <br/> [--allowscreensaver] <br/> [--<i>WIDTH</i>x<i>HEIGHT</i>] <br/> [--native] <br/> [--orient=portrait] <br/> [--buttonsize <i>SIZE</i> | --buttonsize auto] <br/> [--startblank] <br/> [--nosound] <br/> [--nostereo] <br/> [--noquit] <br/> [--noprint] <br/> [--printdelay=<i>SECONDS</i>] <br/> [--printcfg] <br/> [--altprintalways | --altprintnever] <br/> [--papersize <i>PAPERSIZE</i> | --papersize help] <br/> [--printcommand <i>COMMAND</i>] <br/> [--altprintcommand <i>COMMAND</i>] <br/> [--simpleshapes] <br/> [--uppercase] <br/> [--grab] <br/> [--noshortcuts] <br/> [--nowheelmouse] <br/> [--nobuttondistinction] <br/> [--nofancycursors] <br/> [--hidecursor] <br/> [--nooutlines] <br/> [--nostamps] <br/> [--nostampcontrols] <br/> [--nostamprotation] <br/> [--nomagiccontrols] <br/> [--nomagicsizes] <br/> [--ungroupmagictools] <br/> [--noshapecontrols] <br/> [--nolabel] <br/> [--nobrushspacing] <br/> [--complexity=<i>beginner</i> | --complexity=<i>novice</i>] <br/> [--notemplateexport] <br/> [--newcolorslast] <br/> [--mirrorstamps] <br/> [--colorsrows=<i>ROWS</i>] <br/> [--mouse-accessibility] <br/> [--onscreen-keyboard] <br/> [--onscreen-keyboard-layout <i>LAYOUT</i>] <br/> [--onscreen-keyboard-disable-change] <br/> [--joystick-dev=<i>DEVICE</i>] <br/> [--joystick-dev=list] <br/> [--joystick-slowness=<i>SPEED</i>] <br/> [--joystick-threshold=<i>THRESHOLD</i>] <br/> [--joystick-maxsteps=<i>STEPS</i>] <br/> [--joystick-hat-timeout=<i>MILLISECONDS</i>] <br/> [--joystick-hat-slowness=<i>SPEED</i>] <br/> [--joystick-btn-escape=<i>BUTTON</i>] <br/> [--joystick-btn-brush=<i>BUTTON</i>] <br/> [--joystick-btn-stamp=<i>BUTTON</i>] <br/> [--joystick-btn-lines=<i>BUTTON</i>] <br/> [--joystick-btn-shapes=<i>BUTTON</i>] <br/> [--joystick-btn-text=<i>BUTTON</i>] <br/> [--joystick-btn-label=<i>BUTTON</i>] <br/> [--joystick-btn-magic=<i>BUTTON</i>] <br/> [--joystick-btn-undo=<i>BUTTON</i>] <br/> [--joystick-btn-redo=<i>BUTTON</i>] <br/> [--joystick-btn-eraser=<i>BUTTON</i>] <br/> [--joystick-btn-new=<i>BUTTON</i>] <br/> [--joystick-btn-open=<i>BUTTON</i>] <br/> [--joystick-btn-save=<i>BUTTON</i>] <br/> [--joystick-btn-pgsetup=<i>BUTTON</i>] <br/> [--joystick-btn-print=<i>BUTTON</i>] <br/> [--joystick-buttons-ignore=<i>BUTTON1,BUTTON2,...</i>] <br/> [--stampsize=<i>SIZE</i>] <br/> [--keyboard] <br/> [--nosysfonts] <br/> [--alllocalefonts] <br/> [--uifont <i>FONT NAME</i>] <br/> [--savedir <i>DIR</i>] <br/> [--exportdir <i>DIR</i>] <br/> [--datadir <i>DIR</i>] <br/> [--saveover] <br/> [--saveovernew] <br/> [--nosave] <br/> [--noerase] <br/> [--autosave] <br/> [--reversesort] <br/> [--colorfile <i>FILE</i>]  </dd> 
<dt><b>tuxpaint (defaults)</b></dt> 
<dd>[--windowed] <br/> [--disablescreensaver] <br/> [--800x600] <br/> [--orient=landscape] <br/> [--buttonsize 48] <br/> [--startlast] <br/> [--sound] <br/> [--stereo] <br/> [--quit] <br/> [--print] <br/> [--printdelay=0] <br/> [--noprintcfg] <br/> [--altprintmod] <br/> [--complexshapes] <br/> [--mixedcase] <br/> [--dontgrab] <br/> [--shortcuts] <br/> [--wheelmouse] <br/> [--buttondistinction] <br/> [--fancycursors] <br/> [--showcursor] <br/> [--outlines] <br/> [--stamps] <br/> [--stampcontrols] <br/> [--stamprotation] <br/> [--magiccontrols] <br/> [--magicsizes] <br/> [--groupmagictools] <br/> [--shapecontrols] <br/> [--label] <br/> [--brushspacing] <br/> [--complexity=<i>advanced</i>] <br/> [--templateexport] <br/> [--newcolorsfirst] <br/> [--dontmirrorstamps] <br/> [--stampsize=default] <br/> [--mouse] <br/> [--sysfonts] <br/> [--currentlocalefont] <br/> [--uifont=default] <br/> [--saveoverask] <br/> [--save] <br/> [--erase] <br/> [--noautosave] <br/> [--noreversesort]  </dd> 
<dt><b>tuxpaint</b></dt> 
<dd>[--locale <i>LOCALE</i>]  </dd> 
<dt><b>tuxpaint</b></dt> 
<dd>[--lang <i>LANGUAGE</i> | --lang help]  </dd> 
<dt><b>tuxpaint</b></dt> 
<dd>[--nosysconfig] <br/> [--nolockfile]  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>Tux Paint</i> is a drawing program for young children. It is meant to be easy and fun to use. It provides a simple interface and fixed canvas size, and provides access to previous images using a thumbnail browser (i.e., no access to the underlying filesystem).</p>
<p>Unlike popular drawing programs like &quot;<i>The GIMP</i>,&quot; it has a very limited toolset. However, it provides a much simpler interface, and has entertaining, child-oriented additions such as sound effects.</p>
 <h2>OPTIONS - INFORMATIONAL</h2>
<p><i>tuxpaint</i> accepts the following options to emit information about the program. It then exits immediately (without opening a graphical window).</p>

<dl> 
<dt><b>--help</b></dt> 
<dd>Display short, helpful information about Tux Paint.</dd> 
<dt><b>--version</b></dt> 
<dd>Output the version info.</dd> 
<dt><b>--verbose-version</b></dt> 
<dd>Output the version info and compile-time build options.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a list of all commandline options.</dd> 
<dt><b>--copying</b></dt> 
<dd>Show the license (GNU GPL) under which Tux Paint is released.</dd> 
<dt><b>--listfonts</b></dt> 
<dd>Display a list of fonts found by Pango (and so available to Tux Paint via --uifont).  </dd>
</dl> <h2>OPTIONS - INTERFACE</h2>
<p><i>tuxpaint</i> accepts the following options to alter the interface. They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>
 <h3>VIDEO</h3>
<dl> 
<dt><b>--fullscreen=yes --fullscreen=native --fullscreen=no --windowed</b></dt> 
<dd>Run <i>Tux Paint</i> in full-screen mode at its default -- or a specified -- screen resolution (&quot;--fullscreen=yes&quot;); or in full-screen mode at the system's native resolution (&quot;--fullscreen=native&quot;); or run in a window (&quot;--fullscreen=no&quot; or &quot;--windowed&quot;) (default).  </dd> 
<dt><b>--native</b></dt> 
<dd>When in fullscreen mode, use the system's default screen resolution.  </dd> 
<dt><b>--<i>WIDTH</i>x<i>HEIGHT</i></b></dt> 
<dd>Run <i>Tux Paint</i> in a particularly-sized window, or at a particular fullscreen resolution (if --native is not used). Default is 800x600. Minimum width is 640. Minimum height is 480. Portrait and landscape orientations are both supported. (Also see --orient, below.)  </dd> 
<dt><b>--orient=landscape --orient=portrait</b></dt> 
<dd>If --orient=portrait is set, asks <i>Tux Paint</i> to swap the WIDTH and HEIGHT values it uses for windowed or fullscreen mode, without having to actually change the WIDTH and HEIGHT values in the configuration file or on the command-line. (This is useful on devices where the screen can be rotated, e.g. tablet PCs.)  </dd> 
<dt><b>--allowscreensaver --disablescreensaver</b></dt> 
<dd>Normally, <i>tuxpaint</i> disables your screensaver. Use --allowscreensaver to prevent this from happening.  </dd>
</dl> <h3>SOUND</h3>
<dl> 
<dt><b>--nosound --sound</b></dt> 
<dd>Disable or enable (default) sound.  </dd> 
<dt><b>--nostereo --stereo</b></dt> 
<dd>Disable or enable (default) stereo panning support.  </dd>
</dl> <h3>INTERFACE SIZE</h3>
<dl> 
<dt><b>--buttonsize <i>SIZE</i> --buttonsize auto</b></dt> 
<dd>Adjust the size of the buttons in <i>Tux Paint</i>'s user interface, between 24 and 192 pixels (48 is the default, and suitable for displays with 96 to 120dpi pixel density). Use &quot;auto&quot; to have <i>Tux Paint</i> choose a button size based on <i>Tux Paint</i>'s window/display size.  </dd> 
<dt><b>--colorsrows=<i>ROWS</i></b></dt> 
<dd>How many rows of color palette buttons to show; useful when using a large color palette, and/or for use with coarse input devices (like eyegaze trackers). It can be between 1 (default) and 3.  </dd>
</dl> <h3>INTERFACE SIMPLIFICATION</h3>
<dl> 
<dt><b>--simpleshapes --complexshapes</b></dt> 
<dd>Disable or enable (default) the rotation step when using the Shape tool within Tux Paint. When disabled, shapes cannot be rotated; however, the interface is easier (click, drag, release), which can be useful for younger or disabled children.  </dd> 
<dt><b>--nooutlines --outlines</b></dt> 
<dd>With &quot;--nooutlines&quot; enabled, much simpler outlines and 'rubber-band' lines are displayed when using the Lines, Shapes, Stamps and Eraser tools. (This can help when Tux Paint is run on slower computers, or displayed on a remote terminal.)  </dd> 
<dt><b>--uppercase --mixedcase</b></dt> 
<dd>With &quot;--uppercase&quot; enabled, all text prompts and the Text and Label drawing tools will display only uppercase letters. This is useful for children who are not yet comfortable with the lowercase characterset. Default mode is mixed case.  </dd>
</dl> <h3>INITIAL STAMP SIZE</h3>
<dl> 
<dt><b>--stampsize=<i>SIZE</i> --stampsize=default</b></dt> 
<dd>Overrides the default size of all stamps, relative to their possible sizes (determined by Tux Paint, based on the dimensions of both the stamps themselves, and the drawing canvas). Valid values are from 0 (smallest) to 10 (largest). Use &quot;--stampsize=default&quot; to let Tux Paint choose on a per-stamp basis (this is the default setting).  </dd>
</dl> <h3>STARTING OUT</h3>
<dl> 
<dt><b>--startblank --startlast</b></dt> 
<dd>When you start Tux Paint, it loads the last image that was being worked on. <br/> The &quot;--startblank&quot; option disables this, so it always starts with a blank canvas. The default behavior is &quot;--startlast&quot;.  </dd> 
<dt><b>--newcolorslast --newcolorsfirst</b></dt> 
<dd>List solid (blank) colors at the end, or beginning (default) of the options displayed when using the New tool to start a new picture.  </dd>
</dl> <h3>CONTROL SIMPLIFICATION</h3>
<dl> 
<dt><b>--noquit --quit</b></dt> 
<dd>Disable or enable (default) the on-screen Quit button and [Escape] key for quitting Tux Paint. Instead, use the window close button in the titlebar, the [Alt]+[F4] key sequence, or the [Shift]+[Control]+[Escape] key sequence.  </dd> 
<dt><b>--nostamps --stamps</b></dt> 
<dd>With &quot;--nostamps&quot; set, Rubber Stamp images are not loaded, so the Stamps tool will not be available. This option can be used to reduce the time Tux Paint takes to load, and reduce the amount of RAM it requires.  </dd> 
<dt><b>--nostampcontrols --stampcontrols</b></dt> 
<dd>Disable or enable (default) buttons to control stamps. Controls include mirror, flip, shrink and grow. (Note: Not all stamps will be controllable in all ways.)  </dd> 
<dt><b>--nostamprotation --stamprotation</b></dt> 
<dd>Disable or enable (default) the rotation step when placing a stamp in the drawing.  </dd> 
<dt><b>--nomagiccontrols --magiccontrols</b></dt> 
<dd>Disable or enable (default) buttons to control Magic tools. Controls include controlling whether a Magic tool is used like a paint brush, or if it affects the entire image at once. (Note: Not all Magic tools will be controllable.)  </dd> 
<dt><b>--nomagicsizes --magicsizes</b></dt> 
<dd>Disable or enable (default) Magic size controls. (Note: Not all Magic tools offer size controls.)  </dd> 
<dt><b>--ungroupmagictools --groupmagictools</b></dt> 
<dd>Disable or enable (default) grouping of Magic tools.  </dd> 
<dt><b>--noshapecontrols --shapecontrols</b></dt> 
<dd>Disable or enable (default) buttons to change the Shape tool's behavior -- shapes expanding from the center, or from a corner, where the mouse is initially clicked.  </dd> 
<dt><b>--nolabel --label</b></dt> 
<dd>Disable or enable (default) the Label tool, which lets you create text which can be altered or moved later.  </dd> 
<dt><b>--nobrushspacing --brushspacing</b></dt> 
<dd>Disable or enable (default) the brush spacing option of the Paint and Lines tools, which allows you to override the default spacing of a brush.  </dd> 
<dt><b>--complexity=advanced --complexity=beginner --complexity=novice</b></dt> 
<dd>Set the complexity (expertise) level, which affects whether certain Magic tools are available, or how they operate. (advanced is the default)  </dd> 
<dt><b>--notemplateexport --templateexport</b></dt> 
<dd>Disable or enable (default) the ability to create new Templates from saved drawings via the Open dialog.  </dd> 
<dt><b>--noerase --erase</b></dt> 
<dd>The --noerase option disables Tux Paint's ability to erase files (saved drawings, via the Open dialog, and exported templates, via the New dialog). Useful to prevent a user from accidentally erasing their own work, or that of others (especially used in combination with --saveovernew).  </dd>
</dl> <h2>OPTIONS - CONTROLLING TUX PAINT</h2>
<p><i>tuxpaint</i> accepts the following options to alter how you control Tux Paint. They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>
 <h3>CURSOR</h3>
<dl> 
<dt><b>--nofancycursors --fancycursors</b></dt> 
<dd>Disable or enable (default) the 'fancy' mouse pointer shapes in Tux Paint. While the shapes are larger, and context sensitive, some environments have trouble displaying the mouse pointer, and/or leave 'trails' on the screen.  </dd> 
<dt><b>--hidecursor --showcursor</b></dt> 
<dd>Completely hide, or enable (default) the mouse pointer in Tux Paint. This can be useful on touchscreen devices, such as tablet PCs.  </dd>
</dl> <h3>KEYBOARD</h3>
<dl> 
<dt><b>--noshortcuts --shortcuts</b></dt> 
<dd>If &quot;--noshortcuts&quot; mode, keyboard shortcuts (e.g., [Ctrl]+[S] for Save) will be disabled. Default mode is for shortcuts to be enabled.  </dd>
</dl> <h3>MOUSE AND ACCESSIBILITY</h3>
<dl> 
<dt><b>--grab --dontgrab</b></dt> 
<dd>Grab the mouse and keyboard input (if possible), so that the mouse is confined to the Tux Paint window. Default is to not grab.  </dd> 
<dt><b>--nowheelmouse --wheelmouse</b></dt> 
<dd>By default, the wheel (jog dial) on a mouse will be used to scroll the completely ignored, with the &quot;--nowheelmouse&quot; option. This is useful for children who aren't yet comfortable with the mouse. Default is to support the wheel.  </dd> 
<dt><b>--mouse-accessibility</b></dt> 
<dd>In this mode, instead of clicking, dragging and releasing (e.g., to draw), you click, move, and click again to end the motion. (&quot;Sticky mouse clicks.&quot;)  </dd> 
<dt><b>--keyboard --mouse</b></dt> 
<dd>The &quot;--keyboard&quot; option lets the mouse pointer in Tux Paint be controlled with the keyboard. The [Up], [Down], [Left], and [Right] arrow keys move the pointer. [Spacebar] acts as the mouse button.  </dd> 
<dt><b>--nobuttondistinction --buttondistinction</b></dt> 
<dd>By default, only mouse button #1 (typically the leftmost mouse button on mice with more than one button) can be used for interacting with Tux Paint. <br/> With the &quot;--nobuttondistinction&quot; option, mouse buttons #2 (middle) and #3 (right) can be used, as well. This is useful for children who aren't yet comfortable with the mouse. Default is to only recognize button #1.  </dd>
</dl> <h3>ONSCREEN KEYBOARD</h3>
<dl> 
<dt><b>--onscreen-keyboard</b></dt> 
<dd>Presents a clickable on-screen keyboard when using the Text and Label tools.  </dd> 
<dt><b>--onscreen-keyboard-layout <i>LAYOUT</i></b></dt> 
<dd>Specify the default layout for the on-screen keyboard (see above).  </dd> 
<dt><b>--onscreen-keyboard-disable-change</b></dt> 
<dd>Disables the left/right arrow buttons visible on the on-screen keyboard, which are used to switch between the available on-screen keyboard layouts.  </dd>
</dl> <h3>JOYSTICK</h3>
<dl> 
<dt><b>--joystick-dev=<i>DEVICE</i></b></dt> 
<dd>Specify which joystick device should be used by Tux Paint. Default value is 0 (the first joystick).  </dd> 
<dt><b>--joystick-dev=list</b></dt> 
<dd>List the system's available joysticks and exit. (Does not launch Tux Paint.)  </dd> 
<dt><b>--joystick-slowness=<i>SPEED</i></b></dt> 
<dd>Sets a delay at each axis motion, allowing to slow the joystick. Allowed values are from 0 to 500. Default value is 15.  </dd> 
<dt><b>--joystick-threshold=<i>THRESHOLD</i></b></dt> 
<dd>Sets the minimum level of axis motion to start moving the pointer. Allowed values are from 0 to 32766. Default value is 3200.  </dd> 
<dt><b>--joystick-maxsteps=<i>STEPS</i></b></dt> 
<dd>Sets the maximum pixels the pointer will move at once. Allowed values are from 1 to 7. Default value is 7.  </dd> 
<dt><b>--joystick-hat-timeout=<i>MILLISECONDS</i></b></dt> 
<dd>Sets the delay after wich the pointer will start moving automatically if the hat is keeped pushed. Allowed values are from 0 to 3000. Default value is 1000.  </dd> 
<dt><b>--joystick-hat-slowness=<i>SPEED</i></b></dt> 
<dd>Sets a delay at each automatic motion, allowing to slow the speed of the hat. Allowed values are from 0 to 500. Default value is 15.  </dd> 
<dt><b>--joystick-btn-escape=<i>BUTTON</i></b></dt> 
<dd>Selects the joystick button number, as seen by SDL, that will be used to generate a escape event. Useful to dismiss dialogs and quit.  </dd> 
<dt><b>--joystick-btn-<i>COMMAND</i>=<i>BUTTON</i></b></dt> 
<dd>Selects the joystick button number, as seen by SDL, that will be a shortcut to various tools within Tux Paint.  </dd>
</dl>
 <dl> 
<dt>-</dt> 
<dd>brush | Paint</dd> 
<dt>-</dt> 
<dd>stamp | Stamp</dd> 
<dt>-</dt> 
<dd>lines | Lines</dd> 
<dt>-</dt> 
<dd>shapes | Shapes</dd> 
<dt>-</dt> 
<dd>text | Text</dd> 
<dt>-</dt> 
<dd>label | Label</dd> 
<dt>-</dt> 
<dd>magic | Magic</dd> 
<dt>-</dt> 
<dd>undo | Undo</dd> 
<dt>-</dt> 
<dd>redo | Redo</dd> 
<dt>-</dt> 
<dd>eraser | Eraser</dd> 
<dt>-</dt> 
<dd>new | New</dd> 
<dt>-</dt> 
<dd>open | Open</dd> 
<dt>-</dt> 
<dd>save | Save</dd> 
<dt>-</dt> 
<dd>pgsetup | Print (dialog)</dd> 
<dt>-</dt> 
<dd>print | Print (immediate)</dd>
</dl> 
<dl> 
<dt><b>--joystick-buttons-ignore=<i>BUTTON1,BUTTON2,...</i></b></dt> 
<dd>A set of joystick button numbers, as seen by SDL, that should be ignored. Otherwise, unless they are used by one of the &quot;--joystick-btn-...&quot; options above, buttons will be seen as a mouse left-click. Comma-separated.  </dd>
</dl> <h2>OPTIONS - PRINTING</h2>
<p><i>tuxpaint</i> accepts the following options to alter how Tux Paint handles printing. They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>
 <h3>PRINT PERMISSIONS</h3>
<dl> 
<dt><b>--noprint --print</b></dt> 
<dd>Disable or enable (default) the Print command within Tux Paint.  </dd> 
<dt><b>--printdelay=<i>SECONDS</i> --printdelay=0</b></dt> 
<dd>Only allow printing (via the Print command) once every SECONDS seconds. Default is 0 (no limitation).  </dd>
</dl> <h3>SHOW PRINTER DIALOG</h3>
<dl> 
<dt><b>--altprintmod --altprintnever --altprintalways</b></dt> 
<dd>These options control whether an system printer dialog appears when the user clicks the Print button. By default (&quot;--altprintmod&quot;), pressing [Alt] while clicking Print will bring up a dialog (unless you're in fullscreen mode). With &quot;--altprintalways&quot;, the dialog will always appear, even if [Alt] is not being held. With &quot;--altprintnever&quot;, the dialog will never appear, even if [Alt] is being held.  </dd>
</dl> <h3>SAVE PRINTER CONFIGURATION</h3>
<dl> 
<dt><b>--printcfg --noprintcfg</b></dt> 
<dd>(Windows and Mac OS X only.) Enable or disable loading and saving of printer settings. By default, Tux Paint will print to the default printer with default settings. Pressing [Alt] while pushing the Print button will cause a printer dialog to appear (as long as you're not in fullscreen mode; see also &quot;--altprintalways&quot; and &quot;--altprintnever&quot;, below.) Unless &quot;--noprintcfg&quot; is used, your previous settings will be loaded when Tux Paint starts up, and setting changes will be saved for next time.  </dd>
</dl> <h3>PRINT COMMANDS</h3>
<dl> 
<dt><b>--printcommand <i>COMMAND</i></b></dt> 
<dd>(Only when PostScript printing is used.) Have Tux Paint print via an alternate command, rather than <a href="/docs/linux/man/1-lpr/">lpr</a>(1).  </dd> 
<dt><b>--altprintcommand <i>COMMAND</i></b></dt> 
<dd>(Only when PostScript printing is used.) Have Tux Paint print via an alternate command, when a dialog is expect (e.g., when holding [Alt] while clicking Print; see above), rather than kprinter.  </dd>
</dl> <h3>PAPER SIZE</h3>
<dl> 
<dt><b>--papersize <i>PAPERSIZE</i></b></dt> 
<dd>(Only when PostScript printing is used.) Ask Tux Paint to generate PostScript of a particular paper size. Valid sizes are those supported by libpaper. See <a href="/docs/linux/man/5-papersize/">papersize</a>(5).  </dd>
</dl> <h2>OPTIONS - SAVING</h2>
<p><i>tuxpaint</i> accepts the following options to alter how Tux Paint operates when saving or exporting drawings. They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>
 <h3>SAVE OVER EARLIER WORK</h3>
<dl> 
<dt><b>--saveover --saveovernew --saveoverask</b></dt> 
<dd>If, when saving a picture, an older version of the file will be overwritten, Tux Paint will, by default, ask for confirmation: either save over the old file, or create a new file. This prompt can be disabled with &quot;--saveover&quot; (which always saves over older versions of pictures) or &quot;--saveovernew&quot; (which always saves a new file). The default is to prompt (&quot;--saveoverask&quot;).  </dd>
</dl> <h3>SAVE AND EXPORT DIRECTORIES</h3>
<dl> 
<dt><b>--savedir <i>DIR</i></b></dt> 
<dd>Specify where Tux Paint should save and load its drawings.  </dd> 
<dt><b>--exportdir <i>DIR</i></b></dt> 
<dd>Specify where Tux Paint should export drawings and animations.  </dd>
</dl> <h3>MORE SAVING OPTIONS</h3>
<dl> 
<dt><b>--nosave --save</b></dt> 
<dd>The --nosave option disables Tux Paint's ability to save files. This can be used in situations where the program is only being used for fun, or in a test environment.  </dd> 
<dt><b>--autosave --noautosave</b></dt> 
<dd>The --autosave option prevents Tux Paint from asking whether you want to save the current picture when quitting, and assumes you do.  </dd> 
<dt><b>--reversesort --noautosave</b></dt> 
<dd>The --reversesort option causes Tux Paint's Open and Slideshow dialogs to display the oldest images at the top of the list (normally the newest appear at the top, and the oldest at the bottom.  </dd>
</dl> <h2>OPTIONS - DATA FILES</h2>
<p><i>tuxpaint</i> accepts the following options to alter where Tux Paint loads data (stamps, brushes, etc.) They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>

<dl> 
<dt><b>--datadir <i>DIR</i></b></dt> 
<dd>Specify where Tux Paint should look for personal data files (brushes, stamps, etc.).  </dd> 
<dt><b>--colorfile <i>FILE</i></b></dt> 
<dd>This option allows you to override the default color palette in Tux Paint and replace it with your own. The file should be a plain ASCII text file containing one color description per line. Colors may be in decimal or 6- or 3-digit hexadecimal, and followed by a description. (For example, &quot;<i>#000 Black</i>&quot; and &quot;<i>255 192 64 Orange</i>&quot;.)  </dd>
</dl> <h2>OPTIONS - LANGUAGE</h2>
<p><i>tuxpaint</i> accepts the following options to alter the language used by Tux Paint's interface, and other related settings. They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>
<p>Various parts of Tux Paint have been translated into numerous languages. Tux Paint will try its best to honor your locale setting (i.e., the &quot;LANG&quot; environment variable), if possible. You can also specifically set the language using options on the command-line or in a configuration file.</p>

<dl> 
<dt><b>--locale <i>LOCALE</i></b></dt> 
<dd>Specify the language to use, based on locale name (which is typically of the form &quot;language[_territory][.codeset][@modifier], where &quot;language&quot; is an ISO 639 language code, &quot;territory&quot; is an ISO 3166 country code, and &quot;codeset&quot; is a character set or encoding identifier like &quot;ISO-8859-1&quot; or &quot;UTF-8&quot;.)</dd>
</dl>

<p>For example, &quot;de_DE@euro&quot; for German, or &quot;pt_BR&quot; for Brazilian Portuguese.</p>

<dl> 
<dt><b>--lang <i>LANGUAGE</i></b></dt> 
<dd>Specify the language to use, based on the language's name (as recognized by Tux Paint). Choose one of the language names listed below:</dd>
</dl>
 <dl> 
<dt>-</dt> 
<dd>english | american-english</dd> 
<dt>-</dt> 
<dd>acholi | acoli</dd> 
<dt>-</dt> 
<dd>afrikaans</dd> 
<dt>-</dt> 
<dd>akan | twi-fante</dd> 
<dt>-</dt> 
<dd>albanian</dd> 
<dt>-</dt> 
<dd>amharic</dd> 
<dt>-</dt> 
<dd>arabic</dd> 
<dt>-</dt> 
<dd>aragones</dd> 
<dt>-</dt> 
<dd>armenian | hayeren</dd> 
<dt>-</dt> 
<dd>assamese</dd> 
<dt>-</dt> 
<dd>asturian</dd> 
<dt>-</dt> 
<dd>azerbaijani</dd> 
<dt>-</dt> 
<dd>australian-english</dd> 
<dt>-</dt> 
<dd>bambara</dd> 
<dt>-</dt> 
<dd>basque | euskara</dd> 
<dt>-</dt> 
<dd>belarusian | bielaruskaja</dd> 
<dt>-</dt> 
<dd>bengali</dd> 
<dt>-</dt> 
<dd>bodo</dd> 
<dt>-</dt> 
<dd>bokmal</dd> 
<dt>-</dt> 
<dd>bosnian</dd> 
<dt>-</dt> 
<dd>brazilian-portuguese | portugues-brazilian | brazilian</dd> 
<dt>-</dt> 
<dd>breton | brezhoneg</dd> 
<dt>-</dt> 
<dd>british | british-english</dd> 
<dt>-</dt> 
<dd>bulgarian</dd> 
<dt>-</dt> 
<dd>canadian-english</dd> 
<dt>-</dt> 
<dd>catalan | catala</dd> 
<dt>-</dt> 
<dd>chinese | simplified-chinese</dd> 
<dt>-</dt> 
<dd>croatian | hrvatski</dd> 
<dt>-</dt> 
<dd>czech | cesky</dd> 
<dt>-</dt> 
<dd>danish | dansk</dd> 
<dt>-</dt> 
<dd>dogri</dd> 
<dt>-</dt> 
<dd>dutch | nederlands</dd> 
<dt>-</dt> 
<dd>esperanto</dd> 
<dt>-</dt> 
<dd>estonian</dd> 
<dt>-</dt> 
<dd>faroese</dd> 
<dt>-</dt> 
<dd>finnish | suomi</dd> 
<dt>-</dt> 
<dd>french | francais</dd> 
<dt>-</dt> 
<dd>fula | fulah | pulaar-fulfulde</dd> 
<dt>-</dt> 
<dd>gaelic | irish-gaelic | gaidhlig</dd> 
<dt>-</dt> 
<dd>galician | galego</dd> 
<dt>-</dt> 
<dd>georgian</dd> 
<dt>-</dt> 
<dd>german | deutsch</dd> 
<dt>-</dt> 
<dd>greek</dd> 
<dt>-</dt> 
<dd>gronings | zudelk-veenkelonioals</dd> 
<dt>-</dt> 
<dd>gujarati</dd> 
<dt>-</dt> 
<dd>hebrew</dd> 
<dt>-</dt> 
<dd>hindi</dd> 
<dt>-</dt> 
<dd>hungarian | magyar</dd> 
<dt>-</dt> 
<dd>icelandic | islenska</dd> 
<dt>-</dt> 
<dd>indonesian | bahasa-indonesia</dd> 
<dt>-</dt> 
<dd>inuktitut</dd> 
<dt>-</dt> 
<dd>italian | italiano</dd> 
<dt>-</dt> 
<dd>japanese</dd> 
<dt>-</dt> 
<dd>kabyle | kabylian</dd> 
<dt>-</dt> 
<dd>kannada</dd> 
<dt>-</dt> 
<dd>kashmiri-devanagari</dd> 
<dt>-</dt> 
<dd>kashmiri-perso-arabic</dd> 
<dt>-</dt> 
<dd>kiga | chiga</dd> 
<dt>-</dt> 
<dd>kinyarwanda</dd> 
<dt>-</dt> 
<dd>khmer</dd> 
<dt>-</dt> 
<dd>klingon | tlhIngan</dd> 
<dt>-</dt> 
<dd>konkani-devanagari</dd> 
<dt>-</dt> 
<dd>konkani-roman</dd> 
<dt>-</dt> 
<dd>korean</dd> 
<dt>-</dt> 
<dd>kurdish</dd> 
<dt>-</dt> 
<dd>latvian</dd> 
<dt>-</dt> 
<dd>lithuanian | lietuviu</dd> 
<dt>-</dt> 
<dd>luganda</dd> 
<dt>-</dt> 
<dd>luxembourgish | letzebuergesch</dd> 
<dt>-</dt> 
<dd>macedonian</dd> 
<dt>-</dt> 
<dd>maithili</dd> 
<dt>-</dt> 
<dd>malay</dd> 
<dt>-</dt> 
<dd>malayalam</dd> 
<dt>-</dt> 
<dd>manipuri-bengali</dd> 
<dt>-</dt> 
<dd>manipuri-meitei-mayek</dd> 
<dt>-</dt> 
<dd>marathi</dd> 
<dt>-</dt> 
<dd>mexican-spanish | espanol-mejicano | mexican</dd> 
<dt>-</dt> 
<dd>mongolian</dd> 
<dt>-</dt> 
<dd>ndebele</dd> 
<dt>-</dt> 
<dd>nepali</dd> 
<dt>-</dt> 
<dd>northern-sotho | sesotho-sa-leboa</dd> 
<dt>-</dt> 
<dd>norwegian | nynorsk | norsk</dd> 
<dt>-</dt> 
<dd>occitan</dd> 
<dt>-</dt> 
<dd>odia | oriya</dd> 
<dt>-</dt> 
<dd>ojibway | ojibwe</dd> 
<dt>-</dt> 
<dd>persian</dd> 
<dt>-</dt> 
<dd>polish | polski</dd> 
<dt>-</dt> 
<dd>portuguese | portugues</dd> 
<dt>-</dt> 
<dd>punjabi | panjabi</dd> 
<dt>-</dt> 
<dd>romanian</dd> 
<dt>-</dt> 
<dd>russian | russkiy</dd> 
<dt>-</dt> 
<dd>sanskrit</dd> 
<dt>-</dt> 
<dd>santali-devanagari</dd> 
<dt>-</dt> 
<dd>santali-ol-chiki</dd> 
<dt>-</dt> 
<dd>sardinian</dd> 
<dt>-</dt> 
<dd>scottish | scottish-gaelic | ghaidhlig</dd> 
<dt>-</dt> 
<dd>serbian</dd> 
<dt>-</dt> 
<dd>serbian-latin</dd> 
<dt>-</dt> 
<dd>shuswap | secwepemctin</dd> 
<dt>-</dt> 
<dd>shuswap-devanagari</dd> 
<dt>-</dt> 
<dd>sindhi-perso-arabic</dd> 
<dt>-</dt> 
<dd>slovak</dd> 
<dt>-</dt> 
<dd>slovenian | slovensko</dd> 
<dt>-</dt> 
<dd>songhay</dd> 
<dt>-</dt> 
<dd>southafrican-english</dd> 
<dt>-</dt> 
<dd>spanish | espanol</dd> 
<dt>-</dt> 
<dd>sundanese</dd> 
<dt>-</dt> 
<dd>swahili</dd> 
<dt>-</dt> 
<dd>swedish | svenska</dd> 
<dt>-</dt> 
<dd>tagalog</dd> 
<dt>-</dt> 
<dd>tamil</dd> 
<dt>-</dt> 
<dd>telugu</dd> 
<dt>-</dt> 
<dd>thai</dd> 
<dt>-</dt> 
<dd>tibetan</dd> 
<dt>-</dt> 
<dd>traditional-chinese</dd> 
<dt>-</dt> 
<dd>turkish</dd> 
<dt>-</dt> 
<dd>twi</dd> 
<dt>-</dt> 
<dd>ukrainian</dd> 
<dt>-</dt> 
<dd>urdu</dd> 
<dt>-</dt> 
<dd>valencian</dd> 
<dt>-</dt> 
<dd>venda</dd> 
<dt>-</dt> 
<dd>venetian | veneto</dd> 
<dt>-</dt> 
<dd>vietnamese</dd> 
<dt>-</dt> 
<dd>walloon | walon</dd> 
<dt>-</dt> 
<dd>welsh | cymraeg</dd> 
<dt>-</dt> 
<dd>wolof</dd> 
<dt>-</dt> 
<dd>xhosa</dd> 
<dt>-</dt> 
<dd>zapotec | miahuatlan-zapotec</dd> 
<dt>-</dt> 
<dd>zulu</dd>
</dl> 
<dl> 
<dt><b>--lang help</b></dt> 
<dd>Display a lists of all supported languages.  </dd> 
<dt><b>--mirrorstamps --dontmirrorstamps</b></dt> 
<dd>With &quot;--mirrorstamps&quot; set, stamps which can be mirrored will appear mirrored by default. This can be useful when used by people who prefer things right-to-left over left-to-right.  </dd>
</dl> <h3>FONTS</h3>
<dl> 
<dt><b>--nosysfonts --sysfonts</b></dt> 
<dd>Tux Paint normally attempts to search for additional TrueType Fonts installed in common places on your system. If this causes trouble, or you'd prefer to only make fonts installed in Tux Paint's directory available, use the &quot;--nosysfonts&quot; option to disable this feature.  </dd> 
<dt><b>--alllocalefonts --currentlocalefont</b></dt> 
<dd>Tux Paint avoids loading any fonts found in its &quot;locale&quot; font subdirectory, except any that match the current locale Tux Paint is running under. Use the &quot;--alllocalefonts&quot; option to load all such fonts, for use in the Text and Label tools. (This was the default behavior, prior to version 0.9.21.)  </dd> 
<dt><b>--uifont=<i>&quot;FONT NAME&quot;</i> --uifont=default</b></dt> 
<dd>Specify the name of a font for Tux Paint to attempt to use for its user interface (UI) -- button labels, dialog pop-up text, instructional text at the bottom. If left unspecified, or &quot;default&quot; is given, then &quot;DejaVu Sans&quot; will be used. (This was the default behavior, prior to version 0.9.31.)  </dd>
</dl> <h2>OPTIONS - MISCELLANEOUS</h2>
<p><i>tuxpaint</i> accepts the following options to alter its behavior. They can be used along with, instead of, or to override options set in configuration files. (See below.)</p>

<dl> 
<dt><b>--nosysconfig</b></dt> 
<dd>With this option, Tux Paint will not attempt to read the system-wide configuration file (typically &quot;/etc/tuxpaint/tuxpaint.conf&quot; or &quot;/usr/local/etc/tuxpaint/tuxpaint.conf&quot;).  </dd> 
<dt><b>--nolockfile</b></dt> 
<dd>By default, Tux Paint uses a lockfile (stored in the user's local Tux Paint directory) which prevents it from being launched more than once in 30 seconds. (Sometimes children get too eager, or user interfaces only require one click, but users think they need to double-click.) This option makes Tux Paint ignore the current lockfile.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>While Tux Paint may refer to a number of environment variables indirectly (e.g., via SDL(3)), it directly accesses the following: (See &quot;FILES&quot; below, as well.)</p>
<dl> 
<dt><b>HOME</b></dt> 
<dd>to determine where picture files go when using the Save and Open commands within Tux Paint, to keep track of the current image, when quitting and restarting Tux Paint, and to get the user's configuration file.  </dd> 
<dt><b>LANG, LC_ALL, LANGUAGE, and LC_MESSAGES</b></dt> 
<dd>to determine language to use, if <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) refers to &quot;LC_MESSAGES&quot;.  </dd> 
<dt><b>SDL_VIDEO_ALLOW_SCREENSAVER</b></dt> 
<dd>Set this environment variable to '1' to allow a screensaver to appear while Tux Paint is running. This can also be done via the &quot;--allowscreensaver&quot; option.  </dd> 
<dt><b>SDL_VIDEO_WINDOW_POS</b></dt> 
<dd>If this is NOT set, Tux Paint will set it to &quot;center&quot;, to attempt to place the Tux Paint window in the center of a display. If it IS set (e.g., to &quot;nopref&quot;, meaning &quot;no preference&quot;), Tux Paint will not override it.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>[/usr/local/]/etc/tuxpaint/tuxpaint.conf</b></dt> 
<dd>System-wide configuration file. It is read first (unless the &quot;--nosysconfig&quot; option was given on the command-line).</dd>
</dl> <p>(Created during installation.)</p> <dl> 
<dt><b>$HOME/.tuxpaintrc</b></dt> 
<dd>User's configuration file. It can be used to set default options (rather than setting them on the command-line every time), and/or to override any settings in the system-wide configuration file.</dd>
</dl> <p>(Not created or edited automatically; must be created manually. You can do this by hand, or use tuxpaint-config(1).)</p> <dl> 
<dt><b>$HOME/.tuxpaint/saved/</b></dt> 
<dd>A directory of previously-saved images (and thumbnails). Only files in this directory will be made available using the Open command within Tux Paint. Overridden via the &quot;--savedir&quot; option.</dd>
</dl> <p>(Created when Save command is used.)</p> <dl> 
<dt><b>$HOME/.tuxpaint/current_id.txt</b></dt> 
<dd>A reference to the image which was being edited when Tux Paint was last quit. (This image is automatically loaded the next time Tux Paint is re-run, unless the &quot;--startblank&quot; option is set.)</dd>
</dl> <p>(Created when Tux Paint is Quit.)</p> <dl> 
<dt><b>$HOME/.tuxpaint/lockfile.dat</b></dt> 
<dd>A lockfile that prevents Tux Paint from being launched more than once every 30 seconds. Disable checking the lockfile by using the &quot;--nolockfile&quot; option.</dd>
</dl> <p>(There's no reason to delete the lockfile, as it contains a timestamp inside which causes it to expire after 30 seconds.)</p> <dl> 
<dt><b>$XDG_CONFIG_HOME[XDG_PICTURES_DIR]/TuxPaint/</b></dt> 
<dd>A directory where images and animations should be exported (via options found in Tux Paint's Open dialog), if the &quot;--exportdir&quot; option is not used to override it. If &quot;$XDG_CONFIG_HOME&quot; is set, a configuration file &quot;user-dirs.dirs&quot; will be scanned within the directory it points to; if not, Tux Paint will attempt to do so within &quot;$HOME/.config/&quot;. If a setting named &quot;XDG_PICTURES_DIR&quot; is found, it will be used as the location to export images. If all else fails, then &quot;$HOME/Pictures/&quot; will be used. A &quot;TuxPaint&quot; subdirectory will be created.</dd> 
<dt><b>$XDG_DATA_HOME/Trash/ or $HOME/.local/share/Trash/</b></dt> 
<dd>A directory where images are placed when the Erase option is used from the Open dialog.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
 <h2>OTHER INFO</h2>
<p>See the documentation that comes with Tux Paint for further instructions on using the program's features.</p>
<p>The canonical place to find Tux Paint information is at https://tuxpaint.org/.</p>
 <h2>AUTHORS</h2>
<p>Lead developer and project manager: Bill Kendrick &lt;bill@newbreedsoftware.com&gt;.</p>
<p>With patches, fixes, extensions, porting, translations, documentation, and more from lots of people, including, but probably not limited to (see AUTHORS.txt and CHANGES.txt):</p>
<p>Aki, Ashish Arora, A S Alam, Khalid Al Holan, Daniel Andersson, Hodorog Andrei, Joana Portia Antwi-Danso, Adorilson Bezerra de Araujo, Xandru Armesto, Ben Armstrong, Ravishankar Ayyakkannu,</p>
<p>Dwayne Bailey, Matías Bellone, Martin Benjamin, Besnik Bleta, Denis Bodor, Rahul Borade, Yacine Bouklif, Miguel Anxo Bouzada, René Brandenburger, Herman Bruyninckx, Lucie Burianova, Laurentiu Buzdugan,</p>
<p>Albert Cahalan, Pere Pujal i Carabantes, Hugo Carvalho, Felipe Castro, Ouychai Chaita, Zdenek Chalupský, Wei-Lun Chao, Jacques Chion, Ankit Choudary, Yuri Chornoivan, Abdoul Cisse, Urska Colner, Adam 'akanewbie' Corcoran, Helder Correia, Ricardo Cruz,</p>
<p>Magnus Dahl, Laurent Dhima, Chandrakant Dhutadmal, Yavor Doganov, Joe Dalton, Tim Dickson, Dawa Dolma, Kevin Donnelly, Dovix, Korvigellou An Drouizig (Philippe), Serhij Dubyk,</p>
<p>Ander Elortondo, Alberto Escudero-Pascual,</p>
<p>T. Surya Fajri, Jamil Farzana, Fasokan, Sveinn í Felli, Emanuel Feruzi, Doruk Fisek, Flavia Floris, Fòram na Gàidhlig, Fabian Franz, Derrick Frimpong, Martin Fuhrer, Fula Localization Project,</p>
<p>Alexander Gabillondo, Török Gábor, Gabriel Gazzan, Robert Buj Gelonch, Olesya Gerasimenko, Alexander Geroimenko, Torsten Giebl, Harvey Ginter, Solomon Gizaw, Robert Glowczynski, Chris Goerner, Mikel González, Volker Grabsch, The Greek Linux i18n Team, Edmund GRIMLEY EVANS, Frederico Goncalves Guimaraes,</p>
<p>HackerGene, Joe Hanson, Sam &quot;Criswell&quot; Hart, Guy Hed, Farinaz Hedayat, Prasanta Hembram, Willem Heppe, Tedi Heriyanto, Pjetur G. Hjaltason, Knut Erik Hollund, Henrik Holst, Khaled Hosny, Henry House, Mohomodou Houssouba, Song Huang, Karl Ove Hufthammer,</p>
<p>Roland Illig, Daniel Illingworth, Indigenas Sin Fronteras, Juan Irigoien, Students of Vocational Higher Secondary School Irimpanam, Itai, Dmitriy Ivanov,</p>
<p>Mogens Jaeger, Lis Gøthe í Jákupsstovu, Nedjeljko Jedvaj, Aleksandar Jelenak, Rasmus Erik Voel Jensen, Lauri Jesmin, Wang Jian, Amed Ç. Jiyan, Klaus Ade Johnstad, Petri Jooste, Richard June,</p>
<p>Andrej Kacian, Thomas Kalka, Alevtina Karashokova, Carole Karema, Jorma Karvonen, Yannis Kaskamanidis, Kazuhiko, Gabor Kelemen, Mark Kim, Thomas Klausner, Koby, Marcin 'Shard' Konicki, Ines Kovacevic, Mantas Kriauciunas, Freek de Kruijf, Andrzej M. Krzysztofowicz, Anand Kulkarni, Enes Burhan KURAN, Piotr Kwilinski, Serafeim Kyriaki,</p>
<p>J.F.M. Lange, Matthew Lange, Fabio Lazarin, Niko Lewman, Arkadiusz Lipiec, Ricky Lontoc, Dag H. Loras, Burkhard Luck,</p>
<p>Nuno Magalhães, Vincent Mahlangu, Ankit Malik, Neskie Manuel, Fred Ulisses Maranhao, Yannig MARCHEGAY (Kokoyaya), Jorge Mariano, Martin, Sergio Marques, Pheledi Mathibela, Scott McCreary, Marco Milanesi, Never Min, Kartik Mistry, Viateur MUGENZI, Mugunth, Benson Muite, Noëlla Mupole, Steve Murphy, Samuel Murray (Groenkloof),</p>
<p>Philibert Ndandali, Shumani Mercy Nehulaudzi, Mikkel Kirkgaard Nielsen, Alesis Novik, Nudjaree, Daniel Nylander,</p>
<p>Olli, Sven Ollino, James Olweny, Teresa Orive, Gareth Owen,</p>
<p>Quentin PAGÈS, Sorin Paliga, Yannis Papatzikos, Nikolay Parukhin, Cas Pascal, Alessandro Pasotti, Flavio Pastor, Patrick, George Patrick, Primoz Peterlin, Le Quang Phan, Henrik Pihl, Auk Piseth, Pablo Pita, Milan Plzik, Eric Poncet, Sergei Popov, John Popplewell,</p>
<p>Ivana Rakic, Adam 'foo-script' Rakowski, Rodrigo Perez Ramirez and Indigenas Sin Fronteras, Sebastian Rasmussen, Robert Readman, Leandro Regueiro, Samir Ribić, Jozef Říha, Simona Riva, Michael de Rooij, Robin Rosenberg, Philipp Rösner, Ilir Rugova, Jaroslav Rynik,</p>
<p>Bert Saal, Ibraahiima SAAR, Saikumar, Pablo Saratxaga, Samuel Sarpong, Kevin Patrick Scannell, Stephanie Schilling, Luc 'Begasus' Schrijvers, Kiriaki SERAFEIM, Pavithran Shakamuri, Savitha Shankar, Terrence Sheflin, Gia Shervashidze, Clytie Siddall, Kliment Simoncev, sipho, Tomas Skäre, Sokratis Sofianopoulos, Khoem Sokhem, Songhay localisation and dictionary project, Geert Stams, Peter Sterba, Raivis Strogonovs, Luis C. Suárez, Sugar Labs i18n team,</p>
<p>Tomasz 'karave' Tarach, Michal Terbert, Will Thompson, Ignacio Tike, Tilo, Tarmo Toikkanen, TOYAMA Shin-ichi, Niall Tracey, Gerasim Troeglazov, tropikhajma, Peter Tuhársky, Florence Tushabe,</p>
<p>Matej Urbančič,</p>
<p>Vankata453, Rita Verbauskaite, Daniel Jose Viana, Charles Vidal,</p>
<p>Darrell Walisser, Frank Weng,</p>
<p>Damian Yerrick,</p>
<p>Muhammad Najmi Ahmad Zabidi, 臧传明, Eugene Zelenko, Martin Zhekov, and Huang Zuzhen.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tuxpaint-import/">tuxpaint-import</a></b>(1), <b>tuxpaint-config</b>(1), <b><a href="/docs/linux/man/1-tp-magic-config/">tp-magic-config</a></b>(1), <b>xpaint</b>(1), <b>gpaint</b>(1), <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1), <b>kolourpaint</b>(1), <b>krita</b>(1), <b>gcompris</b>(1)</p>
<p>And documentation within /usr/[local/]share/doc/tuxpaint/0.9.35/.</p>
