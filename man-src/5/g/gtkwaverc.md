---
title: "gtkwaverc(5)"
name: "gtkwaverc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gtkwaverc/"
description: "gtkwaverc – GTKWave Configuration File"
---

<p>gtkwaverc – GTKWave Configuration File</p> <h2>SYNTAX</h2>
<p>option &lt;<i>value</i>&gt;</p>
<dl> 
<dt>The configuration file is a series of option and value pairs. Comment lines marked with an initial '#' character are permissible. Blank lines are ignored.</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Configuration file for <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1). The search path for the configuration file (if unspecified) is the current working directory followed by the user's home directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>accel</b> &lt;<i>&quot;pathvalue&quot; accelerator</i>&gt;</dt> 
<dd>This allows replacement of menu accelerator keys. See the .gtkwaverc file in the source distribution for examples on pathvalue and accelerator syntax. The special accelerator value of <i>(null)</i> means that no accelerator is bound to the menu item.</dd> 
<dt><b>alt_hier_delimeter</b> &lt;<i>value</i>&gt;</dt> 
<dd>This allows another character in addition to the hier_delimeter to be used to delimit levels in the hierarchy for VCD. Only the first character in the value is significant. Note that this is normally off. The intended use is to resolve the hierarchies of netlist based models that often contain slashes to delimit hierarchy inside of $var statements.</dd> 
<dt><b>alt_wheel_mode</b> &lt;<i>value</i>&gt;</dt> 
<dd>Default is on. Scrollwheel alone pans along a quarter at a time rather than a full page, so you don't get lost. Ctrl+wheel zooms in/out around the mouse cursor position, not the marker position. Alt+wheel edges left/right based on the currently selected signal. This makes measuring deltas easier.</dd> 
<dt><b>analog_redraw_skip_count</b> &lt;<i>value</i>&gt;</dt> 
<dd>Specifies how many overlapping analog segments can be drawn for a given X position onscreen. (Default: 20) If there are gaps in analog traces, this value is too low.</dd> 
<dt><b>append_vcd_hier</b> &lt;<i>value</i>&gt;</dt> 
<dd>Allows the specification of a prefix hierarchy for VCD files. This can be done in &quot;pieces,&quot; so that multiple layers of hierarchy are prepended to symbol names with the most significant addition occurring first (see .gtkwaverc in the examples/vcd directory). The intended use of this is to have the ability to add &quot;project&quot; prefixes which allow easier selection of everything from the tree hierarchy.</dd> 
<dt><b>atomic_vectors</b> &lt;<i>value</i>&gt;</dt> 
<dd>Speeds up vcd loading and takes up less memory. This option is deprecated; it is currently the default.</dd> 
<dt><b>autocoalesce</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value enables autocoalescing of VCD vectors when applicable. This may be toggled dynamically during wave viewer usage.</dd> 
<dt><b>autocoalesce_reversal</b> &lt;<i>value</i>&gt;</dt> 
<dd>causes split vectors to be reconstructed in reverse order (only if autocoalesce is also active).</dd> 
<dt><b>autoname_bundles</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that GTKWave will create its own bundle names rather than prompting the user for them.</dd> 
<dt><b>clipboard_mouseover</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that when mouseover is enabled, all values generated for the tooltips will be automatically copied into the clipboard so they may be pasted into other programs such as text editors, etc.</dd> 
<dt><b>color_0</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when 0.</dd> 
<dt><b>color_1</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when 1.</dd> 
<dt><b>color_1fill</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color (inside of box) when 1.</dd> 
<dt><b>color_back</b> &lt;<i>value</i>&gt;</dt> 
<dd>background color.</dd> 
<dt><b>color_baseline</b> &lt;<i>value</i>&gt;</dt> 
<dd>middle mouse button marker color.</dd> 
<dt><b>color_black</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;black&quot; in signal window.</dd> 
<dt><b>color_brkred &lt;</b><i>value</i><b>&gt;</b></dt> 
<dd>brick red color for comments.</dd> 
<dt><b>color_dash</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when don't care (&quot;-&quot;).</dd> 
<dt><b>color_dashfill</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color (inside of box) when don't care (&quot;-&quot;).</dd> 
<dt><b>color_dkblue</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;dark blue&quot; in signal window.</dd> 
<dt><b>color_dkgray</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;dark gray&quot; in signal window.</dd> 
<dt><b>color_gmstrd</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for trace groupings.</dd> 
<dt><b>color_grid</b> &lt;<i>value</i>&gt;</dt> 
<dd>grid color (use Alt-G/Shift-Alt-G to show/hide grid). This is also the color used for <b>highlight_wavewindow</b> when enabled.</dd> 
<dt><b>color_grid2</b> &lt;<i>value</i>&gt;</dt> 
<dd>grid color for secondary pattern search.</dd> 
<dt><b>color_high</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when high (&quot;H&quot;).</dd> 
<dt><b>color_highfill</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color (inside of box) when high (&quot;H&quot;).</dd> 
<dt><b>color_low</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when low (&quot;L&quot;).</dd> 
<dt><b>color_ltblue</b> &lt;<i>value</i>&gt;</dt> 
<dd>color for shadowed traces.</dd> 
<dt><b>color_ltgray</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;light gray&quot; in signal window.</dd> 
<dt><b>color_mark</b> &lt;<i>value</i>&gt;</dt> 
<dd>color of the named markers.</dd> 
<dt><b>color_mdgray</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;medium gray&quot; in signal window.</dd> 
<dt><b>color_mid</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when floating (&quot;Z&quot;).</dd> 
<dt><b>color_normal</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;normal&quot; GTK state in signal window.</dd> 
<dt><b>color_time</b> &lt;<i>value</i>&gt;</dt> 
<dd>text color for timebar.</dd> 
<dt><b>color_timeb</b> &lt;<i>value</i>&gt;</dt> 
<dd>text color for timebar's background.</dd> 
<dt><b>color_trans</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when transitioning.</dd> 
<dt><b>color_u</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when undefined (&quot;U&quot;).</dd> 
<dt><b>color_ufill</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color (inside of box) when undefined (&quot;U&quot;).</dd> 
<dt><b>color_umark</b> &lt;<i>value</i>&gt;</dt> 
<dd>color of the unnamed (primary) marker.</dd> 
<dt><b>color_value</b> &lt;<i>value</i>&gt;</dt> 
<dd>text color for vector values.</dd> 
<dt><b>color_vbox</b> &lt;<i>value</i>&gt;</dt> 
<dd>vector color (horizontal).</dd> 
<dt><b>color_vtrans</b> &lt;<i>value</i>&gt;</dt> 
<dd>vector color (verticals/transitions).</dd> 
<dt><b>color_w</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when weak (&quot;W&quot;).</dd> 
<dt><b>color_wfill</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color (inside of box) when weak (&quot;W&quot;).</dd> 
<dt><b>color_white</b> &lt;<i>value</i>&gt;</dt> 
<dd>color value for &quot;white&quot; in signal window.</dd> 
<dt><b>color_x</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color when undefined (&quot;X&quot;) (collision for VHDL).</dd> 
<dt><b>color_xfill</b> &lt;<i>value</i>&gt;</dt> 
<dd>trace color (inside of box) when undefined (&quot;X&quot;) (collision for VHDL).</dd> 
<dt><b>constant_marker_update</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the values for traces listed in the signal window are to be updated constantly when the left mouse button is being held down rather than only when it is first pressed then when released (which is the default).</dd> 
<dt><b>context_tabposition</b> &lt;<i>value</i>&gt;</dt> 
<dd>Use zero for tabbed viewing with named tabs at the top. Nonzero places numerically indexed tabs at the left.</dd> 
<dt><b>convert_to_reals</b> &lt;<i>value</i>&gt;</dt> 
<dd>Converts all integer and parameter VCD declarations to real-valued ones when set to a nonzero/yes value. The positive aspect of this is that integers and parameters will take up less space in memory and will automatically display in decimal format. The negative aspect of this is that integers and parameters will only be displayable as decimals and can't be bit reversed, inverted, etc.</dd> 
<dt><b>cursor_snap</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates the number of pixels the marker should snap to for the nearest signal transition.</dd> 
<dt><b>disable_ae2_alias</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the AE2 loader is to ignore the aliasdb keyword and is not to construct facility aliases.</dd> 
<dt><b>disable_auto_comphier</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the loaders that support compressed hierarchies should not automatically turn on compression if the threshold count of signals (500000) has been reached.</dd> 
<dt><b>disable_empty_gui</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that if gtkwave is invoked without a dumpfile name, then an empty gtkwave session is to be suppressed. Default is a zero value: to bring up an empty session which needs a file loaded or dragged into it.</dd> 
<dt><b>disable_mouseover</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that signal/value tooltip pop up bubbles on mouse button presses should be disabled in the value window. A zero value indicates that value tooltips should be active (default is disabled).</dd> 
<dt><b>disable_tooltips</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that tooltip pop up bubbles should be disabled. A zero value indicates that tooltips should be active (default).</dd> 
<dt><b>do_initial_zoom_fit</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the trace should initially be crunched to fit the screen. A zero value indicates that the initial zoom should be zero (default).</dd> 
<dt><b>dragzoom_threshold</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates the number of pixels in the x direction the marker must move in order for a dragzoom to be triggered. This is largely to handle noisy input devices.</dd> 
<dt><b>dynamic_resizing</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that dynamic resizing should be initially enabled (default). A zero value indicates that dynamic resizing should be initially disabled.</dd> 
<dt><b>editor</b> &lt;<i>&quot;value&quot;</i>&gt;</dt> 
<dd>This is used to specify a string (quotes mandatory) for when gtkwave invokes a text editor (e.g., Open Source Definition). Examples are: editor &quot;vimx -g +%d %s&quot;, editor &quot;gedit +%d %s&quot;, editor &quot;emacs +%d %s&quot;, and for OSX, editor &quot;mate -l %d %s&quot;. The %d may be combined with other characters in a string such as +, etc. The %s argument must stand by itself. Note that if this rc variable is not set, then the environment variable GTKWAVE_EDITOR will be consulted next, then finally gedit will be used (if found).</dd> 
<dt><b>enable_fast_exit</b> &lt;<i>value</i>&gt;</dt> 
<dd>Allows exit without bringing up a confirmation requester. The default is nonzero/yes.</dd> 
<dt><b>enable_ghost_marker</b> &lt;<i>value</i>&gt;</dt> 
<dd>lets the user turn on/off the ghost marker during primary marker dragging. Default is enabled.</dd> 
<dt><b>enable_horiz_grid</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that when grid drawing is enabled, horizontal lines are to be drawn. This is the default.</dd> 
<dt><b>enable_vcd_autosave</b> &lt;<i>value</i>&gt;</dt> 
<dd>causes the vcd loader to automatically generate a .sav file (vcd_autosave.sav ) in the cwd if a save file is not specified on the command line. Note that this mirrors the VCD $var defs and no attempt is made to coalesce split bitvectors back together.</dd> 
<dt><b>enable_vert_grid</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that when grid drawing is enabled, vertical lines are to be drawn. This is the default. Note that all possible combinations of enable_horiz_grid and enable_vert_grid values are acceptable.</dd> 
<dt><b>fill_waveform</b> &lt;<i>value</i>&gt;</dt> 
<dd>A zero value indicates that the waveform should not be filled for 1/H values. This is the default.</dd> 
<dt><b>fontname_logfile</b> &lt;<i>value</i>&gt;</dt> 
<dd>When followed by an argument, this indicates the name of the X11 font that you wish to use for the logfile browser. You may generate appropriate fontnames using the xfontsel program.</dd> 
<dt><b>fontname_signals</b> &lt;<i>value</i>&gt;</dt> 
<dd>When followed by an argument, this indicates the name of the X11 font that you wish to use for signals. You may generate appropriate fontnames using the xfontsel program.</dd> 
<dt><b>fontname_waves</b> &lt;<i>value</i>&gt;</dt> 
<dd>When followed by an argument, this indicates the name of the X11 font that you wish to use for waves. You may generate appropriate fontnames using the xfontsel program. Note that the signal font must be taller than the wave font or the viewer will complain then terminate.</dd> 
<dt><b>force_toolbars</b> &lt;<i>value</i>&gt;</dt> 
<dd>When enabled, this forces everything above the signal and wave windows to be rendered as toolbars. This allows for them to be detached which allows for more usable wave viewer space. By default this is off.</dd> 
<dt><b>headerbar</b> &lt;<i>value</i>&gt;</dt> 
<dd>Determines whether the headerbar (with hamburger menu that is specifically disliked by many) is rendered for GTK3, default is on. Note that the -H/--noheader command line option always overrides this.</dd> 
<dt><b>hide_sst</b> &lt;<i>value</i>&gt;</dt> 
<dd>Hides the Signal Search Tree widget for GTK2.4 and greater such that it is not embedded into the main viewer window. It is still reachable as an external widget through the menus.</dd> 
<dt><b>hier_delimeter</b> &lt;<i>value</i>&gt;</dt> 
<dd>This allows characters other than '/' to be used to delimit levels in the hierarchy. Only the first character in the value is significant.</dd> 
<dt><b>hier_grouping</b> &lt;<i>value</i>&gt;</dt> 
<dd>For the tree widgets, this allows the hierarchies to be grouped in a single place rather than spread among the netnames.</dd> 
<dt><b>hier_ignore_escapes</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the signal pane ignores escapes in identifiers when determining the hierarchy maximum depth. Default is disabled so that escapes are examined.</dd> 
<dt><b>hier_max_level</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the maximum hierarchy depth (from the right side) to display for trace names. Note that a value of zero displays the full hierarchy name.</dd> 
<dt><b>highlight_wavewindow</b> &lt;<i>value</i>&gt;</dt> 
<dd>When enabled, this causes traces highlighted in the signal window also to be highlighted in the wave window.</dd> 
<dt><b>hpane_pack</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the horizontal pane should be constructed using the gtk_paned_pack functions (default and recommended). A zero value indicates that gtk_paned_add will be used instead.</dd> 
<dt><b>ignore_savefile_pane_pos</b> &lt;<i>value</i>&gt;</dt> 
<dd>If nonzero, specifies that the pane position attributes (i.e., signal window width size, SST is expanded, etc.) are to be ignored during savefile loading and is to be skipped during saving. Default is that the attribute is used.</dd> 
<dt><b>ignore_savefile_pos</b> &lt;<i>value</i>&gt;</dt> 
<dd>If nonzero, specifies that the window position attribute is to be ignored during savefile loading and is to be skipped during saving. Default is that the position attribute is used.  </dd> 
<dt><b>ignore_savefile_size</b> &lt;<i>value</i>&gt;</dt> 
<dd>If nonzero, specifies that the window size attribute is to be ignored during savefile loading and is to be skipped during saving. Default is that the size attribute is used.</dd> 
<dt><b>initial_signal_window_width</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the creation width for the signal pane on GUI initialization. Also sets another potential minimum value for dynamic resizing.</dd> 
<dt><b>initial_window_x</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the size of the initial width of the wave viewer window. Values less than or equal to zero will set the initial width equal to -1 which will let GTK determine the minimum size.</dd> 
<dt><b>initial_window_xpos</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the size of the initial x coordinate of the wave viewer window. -1 will let the window manager determine the position.</dd> 
<dt><b>initial_window_y</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the size of the initial height of the wave viewer window. Values less than or equal to zero will set the initial width equal to -1 which will let GTK determine the minimum size.</dd> 
<dt><b>initial_window_ypos</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the size of the initial y coordinate of the wave viewer window. -1 will let the window manager determine the position.</dd> 
<dt><b>keep_xz_colors</b> &lt;<i>value</i>&gt;</dt> 
<dd>When nonzero, indicates that the original color scheme for non 0/1 signal values is to be used when Color Format overrides are in effect. Default is off.</dd> 
<dt><b>left_justify_sigs</b> &lt;<i>value</i>&gt;</dt> 
<dd>When nonzero, indicates that the signal window signal name justification should default to left, else the justification is to the right (default).</dd> 
<dt><b>lxt_clock_compress_to_z</b> &lt;<i>value</i>&gt;</dt> 
<dd>For LXT (not LXT2) allows clocks to compress to a 'z' value so that regular/periodic value changes may be noted.</dd> 
<dt><b>lz_removal</b> &lt;<i>value</i>&gt;</dt> 
<dd>When nonzero, suppresses the display of leading zeros on non-filtered traces. This has no effect on filtered traces.</dd> 
<dt><b>max_fsdb_trees</b> &lt;<i>value</i>&gt;</dt> 
<dd>sets the maximum number of hierarchy and signal trees to process for an FSDB file. Default = 0 = unlimited. The intent of this is to work around sim environments that accidentally call fsdbDumpVars multiple times.</dd> 
<dt><b>page_divisor</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the scroll amount for page left and right operations. (The buttons, not the hscrollbar.) Values over 1.0 are taken as 1/x and values equal to and less than 1.0 are taken literally. (i.e., 2 gives a half-page scroll and .67 gives 2/3). The default is 1.0.</dd> 
<dt><b>ps_maxveclen</b> &lt;<i>value</i>&gt;</dt> 
<dd>sets the maximum number of characters that can be printed for a value in the signal window portion of a postscript file (not including the net name itself). Legal values are 4 through 66 (default).</dd> 
<dt><b>ruler_origin</b> &lt;<i>value</i>&gt;</dt> 
<dd>sets the zero origin for alternate time tick marks.</dd> 
<dt><b>ruler_step</b> &lt;<i>value</i>&gt;</dt> 
<dd>sets the left/right step value for the alternate time tick marks from the origin. When this value is zero, alternate time tick marks are disabled.</dd> 
<dt><b>scale_to_time_dimension</b> &lt;<i>value</i>&gt;</dt> 
<dd>The value can be any of the characters m, u, n, f, p, or s, which indicates which time dimension to convert the time values to. The default for this is * which means that time dimension conversion is disabled.</dd> 
<dt><b>show_base_symbols</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value (default) indicates that the numeric base symbols for hexadecimal ('$'), binary ('%'), and octal ('#') should be rendered. Otherwise they will be omitted.</dd> 
<dt><b>show_grid</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value (default) indicates that a grid should be drawn behind the traces. A zero indicates that no grid should be drawn.</dd> 
<dt><b>splash_disable</b> &lt;<i>value</i>&gt;</dt> 
<dd>Turning this off enables the splash screen with the GTKWave mascot when loading a trace. Default is on.</dd> 
<dt><b>sst_dbl_action_type</b> &lt;<i>value</i>&gt;</dt> 
<dd>Allows double-clicking to be active in the SST signals pane with the following actions possible: insert (default), replace, append, prepend, none. The value specified for the action is case insensitive and only the first letter is required. Invalid action types default to none.</dd> 
<dt><b>sst_dynamic_filter</b> &lt;<i>value</i>&gt;</dt> 
<dd>When true (default) allows the SST dialog signal filter to filter signals while keys are being pressed, otherwise enter must be pressed to cause the filter to go active.</dd> 
<dt><b>sst_expanded</b> &lt;<i>value</i>&gt;</dt> 
<dd>When true allows the SST dialog (when not hidden) to come up already expanded.</dd> 
<dt><b>strace_repeat_count</b> &lt;<i>value</i>&gt;</dt> 
<dd>Determines how many times that edge search and pattern search will iterate on a search. This allows, for example, skipping ahead 10 clock edges instead of 1.</dd> 
<dt><b>use_big_fonts</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that any text rendered into the wave window will use fonts that are four points larger in size than normal. This can enhance readability. A zero value indicates that normal font sizes should be used.</dd> 
<dt><b>use_fat_lines</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that any lines rendered into the wave window will be two pixels wide instead of a single pixel in width. This can enhance readability. A zero value indicates that normal line widths should be used.</dd> 
<dt><b>use_frequency_delta</b> &lt;<i>value</i>&gt;</dt> 
<dd>allows you to switch between the delta time and frequency display in the upper right corner of the main window when measuring distances between markers. Default behavior is that the delta time is displayed (off).</dd> 
<dt><b>use_gestures</b> &lt;<i>value</i>&gt;</dt> 
<dd>if supported by the GTK version will enable gestures such as swipe in the wave window. The default is that this feature is enabled if a touch screen is available (value is &quot;maybe&quot;). Values of on or off are also permissible.</dd> 
<dt><b>use_full_precision</b> &lt;<i>value</i>&gt;</dt> 
<dd>does not round time values when the number of ticks per pixel onscreen is greater than 10 when active. The default is that this feature is disabled.</dd> 
<dt><b>use_maxtime_display</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the maximum time will be displayed in the upper right corner of the screen. Otherwise, the current primary (unnamed) marker time will be displayed. This can be toggled at any time with the Toggle Max-Marker menu option.</dd> 
<dt><b>use_nonprop_fonts</b> &lt;<i>value</i>&gt;</dt> 
<dd>Allows accelerated redraws of the signalwindow that can be done because the font width is constant. Default is off.</dd> 
<dt><b>use_pango_fonts</b> &lt;<i>value</i>&gt;</dt> 
<dd>Uses anti-aliased pango fonts (GTK2) rather than bitmapped X11 ones. Default is on.</dd> 
<dt><b>use_roundcaps</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that vector traces should be drawn with rounded caps rather than perpendicular ones. The default for this is zero.</dd> 
<dt><b>use_scrollbar_only</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the page, shift, fetch, and discard buttons should not be drawn (i.e., time manipulations should be through the scrollbar only rather than front panel buttons). The default for this is zero.</dd> 
<dt><b>use_scrollwheel_as_y</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that the scroll wheel on the mouse should be used to scroll the signals up and down rather than scrolling the time value from left to right.</dd> 
<dt><b>use_standard_clicking</b> &lt;<i>value</i>&gt;</dt> 
<dd>This option no longer has any effect in gtkwave: normal GTK click semantics are used in the signalwindow.</dd> 
<dt><b>use_standard_trace_select</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value keeps the currently selected traces from deselecting on mouse button press. This allows drag and drop to function more smoothly. As this behavior is not how GTK normally functions, it is by default disabled.</dd> 
<dt><b>use_toolbutton_interface</b> &lt;<i>value</i>&gt;</dt> 
<dd>A nonzero value indicates that a toolbar with buttons should be at the top of the screen instead of the traditional style gtkwave button groups. Default is on.</dd> 
<dt><b>vcd_explicit_zero_subscripts</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates that signal names should be stored internally as name.bitnumber when enabled. When disabled, a more &quot;normal&quot; ordering of name[bitnumber] is used. Note that when disabled, the Bundle Up and Bundle Down options are disabled in the Signal Search Regexp, Signal Search Hierarchy, and Signal Search Tree options. This is necessary as the internal data structures for signals are represented with one &quot;less&quot; level of hierarchy than when enabled and those functions would not work properly. This should not be an issue if atomic_vectors are enabled. Default for vcd_explicit_zero_subscripts is disabled.</dd> 
<dt><b>vcd_preserve_glitches</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates that any repeat equal values for a net spanning different time values in the VCD/FST file are not to be compressed into a single value change but should remain in order to allow glitches to be present for this case. Default for vcd_preserve_glitches is disabled.</dd> 
<dt><b>vcd_preserve_glitches_real</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates that any repeat equal values for a real net spanning different time values in the VCD/FST file are not to be compressed into a single value change but should remain for this case. Default for vcd_preserve_glitches is disabled. The intended use is for when viewing analog interpolated data such that removing duplicate values would incorrectly deform the interpolation.</dd> 
<dt><b>vcd_warning_filesize</b> &lt;<i>value</i>&gt;</dt> 
<dd>produces a warning message if the VCD filesize is greater than the argument's size in MB. Set to zero to disable this.</dd> 
<dt><b>vector_padding</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates the number of pixels of extra whitespace that should be added to any strings for the purpose of calculating text in vectors. Permissible values are 0 to 16 with the default being 4.</dd> 
<dt><b>vlist_compression</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates the value to pass to zlib during vlist processing (which is used in the VCD recoder). -1 disables compression, 0-9 correspond to the value zlib expects. 4 is default.</dd> 
<dt><b>vlist_prepack</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates that the VCD recoder should pre-compress data going into the value change vlists in order to reduce memory usage. This is done before potential zlib packing. Default is off.</dd> 
<dt><b>vlist_spill</b> &lt;<i>value</i>&gt;</dt> 
<dd>indicates that the VCD recoder should spill all generated vlists to a tempfile on disk in order to reduce memory usage. Default is off.</dd> 
<dt><b>wave_scrolling</b> &lt;<i>value</i>&gt;</dt> 
<dd>a nonzero value enables scrolling by dragging the marker off the left or right sides of the wave window. A zero value disables it.</dd> 
<dt><b>zoom_base</b> &lt;<i>value</i>&gt;</dt> 
<dd>allows setting of the zoom base with a value between 1.5 and 10.0. Default is 2.0.</dd> 
<dt><b>zoom_center</b> &lt;<i>value</i>&gt;</dt> 
<dd>a nonzero value enables center zooming, a zero value disables it.</dd> 
<dt><b>zoom_dynamic</b> &lt;<i>value</i>&gt;</dt> 
<dd>a nonzero value enables dynamic full zooming when using the partial VCD (incremental) loader, a zero value disables it.</dd> 
<dt><b>zoom_dynamic_end</b> &lt;<i>value</i>&gt;</dt> 
<dd>a nonzero value enables dynamic zoom to the end when using the partial VCD (incremental) loader, a zero value disables it.</dd> 
<dt><b>zoom_pow10_snap</b> &lt;<i>value</i>&gt;</dt> 
<dd>corresponds to the Zoom Pow10 Snap menu option. Default for this is disabled (zero).</dd>
</dl> <h2>AUTHORS</h2>
<p>Anthony Bybell &lt;bybell@rocketmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
