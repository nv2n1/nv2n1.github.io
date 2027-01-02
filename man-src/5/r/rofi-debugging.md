---
title: "rofi-debugging(5)"
name: "rofi-debugging"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-debugging/"
description: "Debugging rofi."
---

<p>Debugging rofi.</p>
<p>When reporting an issue with rofi crashing, or misbehaving. It helps to do some small test to help pin-point the problem.</p>
<p>First try disabling your custom configuration: <b>-no-config</b></p>
<p>This disables the parsing of the configuration files. This runs rofi in <i>stock</i> mode.</p>
<p>If you run custom C plugins, you can disable the plugins using: <b>-no-plugins</b></p> <h2>Get the relevant information for an issue</h2>
<p>Please pastebin the output of the following commands:</p>
<dl> 
 
<dd> <pre>rofi -help
rofi -dump-config
rofi -dump-theme
    </pre> </dd>
</dl>
<dl> 
<dt><b>rofi -help</b> provides us with the configuration files parsed, the exact version, monitor layout and more useful information.</dt> 
<dd>The <b>rofi -dump-config</b> and <b>rofi -dump-theme</b> output gives us <b>rofi</b> interpretation of your configuration and theme.</dd>
</dl> <p>Please check the output for identifiable information and remove this.</p> <h2>Timing traces</h2>
<p>To get a timing trace, enable the <b>Timings</b> debug domain.</p>
<dl> 
 
<dd> <pre>G_MESSAGES_DEBUG=Timings rofi -show drun
    </pre> </dd>
</dl>
<p>It will show a trace with (useful) timing information at relevant points during the execution. This will help debugging when rofi is slow to start.</p>
<p>Example trace:</p>
<dl> 
 
<dd> <pre>(process:14942): Timings-DEBUG: 13:47:39.335: 0.000000 (0.000000): Started
(process:14942): Timings-DEBUG: 13:47:39.335: 0.000126 (0.000126): ../source/rofi.c:main:786 
(process:14942): Timings-DEBUG: 13:47:39.335: 0.000163 (0.000037): ../source/rofi.c:main:819 
(process:14942): Timings-DEBUG: 13:47:39.336: 0.000219 (0.000056): ../source/rofi.c:main:826 Setup Locale
(process:14942): Timings-DEBUG: 13:47:39.337: 0.001235 (0.001016): ../source/rofi.c:main:828 Collect MODI
(process:14942): Timings-DEBUG: 13:47:39.337: 0.001264 (0.000029): ../source/rofi.c:main:830 Setup MODI
(process:14942): Timings-DEBUG: 13:47:39.337: 0.001283 (0.000019): ../source/rofi.c:main:834 Setup mainloop
(process:14942): Timings-DEBUG: 13:47:39.337: 0.001369 (0.000086): ../source/rofi.c:main:837 NK Bindings
(process:14942): Timings-DEBUG: 13:47:39.337: 0.001512 (0.000143): ../source/xcb.c:display_setup:1177 Open Display
(process:14942): Timings-DEBUG: 13:47:39.337: 0.001829 (0.000317): ../source/xcb.c:display_setup:1192 Setup XCB
(process:14942): Timings-DEBUG: 13:47:39.346: 0.010650 (0.008821): ../source/rofi.c:main:844 Setup Display
(process:14942): Timings-DEBUG: 13:47:39.346: 0.010715 (0.000065): ../source/rofi.c:main:848 Setup abe
(process:14942): Timings-DEBUG: 13:47:39.350: 0.015101 (0.004386): ../source/rofi.c:main:883 Load cmd config 
(process:14942): Timings-DEBUG: 13:47:39.351: 0.015275 (0.000174): ../source/rofi.c:main:907 Setup Modi
(process:14942): Timings-DEBUG: 13:47:39.351: 0.015291 (0.000016): ../source/view.c:rofi_view_workers_initialize:1922 Setup Threadpool, start
(process:14942): Timings-DEBUG: 13:47:39.351: 0.015349 (0.000058): ../source/view.c:rofi_view_workers_initialize:1945 Setup Threadpool, done
(process:14942): Timings-DEBUG: 13:47:39.367: 0.032018 (0.016669): ../source/rofi.c:main:1000 Setup late Display
(process:14942): Timings-DEBUG: 13:47:39.367: 0.032080 (0.000062): ../source/rofi.c:main:1003 Theme setup
(process:14942): Timings-DEBUG: 13:47:39.367: 0.032109 (0.000029): ../source/rofi.c:startup:668 Startup
(process:14942): Timings-DEBUG: 13:47:39.367: 0.032121 (0.000012): ../source/rofi.c:startup:677 Grab keyboard
(process:14942): Timings-DEBUG: 13:47:39.368: 0.032214 (0.000093): ../source/view.c:__create_window:701 xcb create window
(process:14942): Timings-DEBUG: 13:47:39.368: 0.032235 (0.000021): ../source/view.c:__create_window:705 xcb create gc
(process:14942): Timings-DEBUG: 13:47:39.368: 0.033136 (0.000901): ../source/view.c:__create_window:714 create cairo surface
(process:14942): Timings-DEBUG: 13:47:39.369: 0.033286 (0.000150): ../source/view.c:__create_window:723 pango cairo font setup
(process:14942): Timings-DEBUG: 13:47:39.369: 0.033351 (0.000065): ../source/view.c:__create_window:761 configure font
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045896 (0.012545): ../source/view.c:__create_window:769 textbox setup
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045944 (0.000048): ../source/view.c:__create_window:781 setup window attributes
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045955 (0.000011): ../source/view.c:__create_window:791 setup window fullscreen
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045966 (0.000011): ../source/view.c:__create_window:797 setup window name and class
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045974 (0.000008): ../source/view.c:__create_window:808 setup startup notification
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045981 (0.000007): ../source/view.c:__create_window:810 done
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045992 (0.000011): ../source/rofi.c:startup:679 Create Window
(process:14942): Timings-DEBUG: 13:47:39.381: 0.045999 (0.000007): ../source/rofi.c:startup:681 Parse ABE
(process:14942): Timings-DEBUG: 13:47:39.381: 0.046113 (0.000114): ../source/rofi.c:startup:684 Config sanity check
(process:14942): Timings-DEBUG: 13:47:39.384: 0.048229 (0.002116): ../source/dialogs/run.c:get_apps:216 start
(process:14942): Timings-DEBUG: 13:47:39.390: 0.054626 (0.006397): ../source/dialogs/run.c:get_apps:336 stop
(process:14942): Timings-DEBUG: 13:47:39.390: 0.054781 (0.000155): ../source/dialogs/drun.c:get_apps:634 Get Desktop apps (start)
(process:14942): Timings-DEBUG: 13:47:39.391: 0.055264 (0.000483): ../source/dialogs/drun.c:get_apps:641 Get Desktop apps (user dir)
(process:14942): Timings-DEBUG: 13:47:39.418: 0.082884 (0.027620): ../source/dialogs/drun.c:get_apps:659 Get Desktop apps (system dirs)
(process:14942): Timings-DEBUG: 13:47:39.418: 0.082944 (0.000060): ../source/dialogs/drun.c:get_apps_history:597 Start drun history
(process:14942): Timings-DEBUG: 13:47:39.418: 0.082977 (0.000033): ../source/dialogs/drun.c:get_apps_history:617 Stop drun history
(process:14942): Timings-DEBUG: 13:47:39.419: 0.083638 (0.000661): ../source/dialogs/drun.c:get_apps:664 Sorting done.
(process:14942): Timings-DEBUG: 13:47:39.419: 0.083685 (0.000047): ../source/view.c:rofi_view_create:1759 
(process:14942): Timings-DEBUG: 13:47:39.419: 0.083700 (0.000015): ../source/view.c:rofi_view_create:1783 Startup notification
(process:14942): Timings-DEBUG: 13:47:39.419: 0.083711 (0.000011): ../source/view.c:rofi_view_create:1786 Get active monitor
(process:14942): Timings-DEBUG: 13:47:39.420: 0.084693 (0.000982): ../source/view.c:rofi_view_refilter:1028 Filter start
(process:14942): Timings-DEBUG: 13:47:39.421: 0.085992 (0.001299): ../source/view.c:rofi_view_refilter:1132 Filter done
(process:14942): Timings-DEBUG: 13:47:39.421: 0.086090 (0.000098): ../source/view.c:rofi_view_update:982 
(process:14942): Timings-DEBUG: 13:47:39.421: 0.086123 (0.000033): ../source/view.c:rofi_view_update:1002 Background
(process:14942): Timings-DEBUG: 13:47:39.428: 0.092864 (0.006741): ../source/view.c:rofi_view_update:1008 widgets
    </pre> </dd>
</dl> <h2>Debug domains</h2>
<p>To further debug the plugin, you can get a trace with (lots of) debug information. This debug output can be enabled for multiple parts in rofi using the glib debug framework. Debug domains can be enabled by setting the G_MESSAGES_DEBUG environment variable. At the time of creation of this page, the following debug domains exist:</p>
<dl> 
<dt>•</dt> 
<dd>all: Show debug information from all domains.</dd> 
<dt>•</dt> 
<dd>X11Helper: The X11 Helper functions.</dd> 
<dt>•</dt> 
<dd>View: The main window view functions.</dd> 
<dt>•</dt> 
<dd>Widgets.Box: The Box widget.</dd> 
<dt>•</dt> 
<dd>Modes.DMenu: The dmenu mode.</dd> 
<dt>•</dt> 
<dd>Modes.Run: The run mode.</dd> 
<dt>•</dt> 
<dd>Modes.DRun: The desktop file run mode.</dd> 
<dt>•</dt> 
<dd>Modes.Window: The window mode.</dd> 
<dt>•</dt> 
<dd>Modes.Script: The script mode.</dd> 
<dt>•</dt> 
<dd>Modes.Combi: The script mode.</dd> 
<dt>•</dt> 
<dd>Modes.Ssh: The ssh mode.</dd> 
<dt>•</dt> 
<dd>Rofi: The main application.</dd> 
<dt>•</dt> 
<dd>Timings: Get timing output.</dd> 
<dt>•</dt> 
<dd>Theme: Theme engine debug output. (warning lots of output).</dd> 
<dt>•</dt> 
<dd>Widgets.Icon: The Icon widget.</dd> 
<dt>•</dt> 
<dd>Widgets.Box: The box widget.</dd> 
<dt>•</dt> 
<dd>Widgets.Container: The container widget.</dd> 
<dt>•</dt> 
<dd>Widgets.Window: The window widget.</dd> 
<dt>•</dt> 
<dd>Helpers.IconFetcher: Information about icon lookup.</dd>
</dl>
<p>For full list see <b>man rofi</b>.</p>
<p>Example: <b>G_MESSAGES_DEBUG=Dialogs.DRun rofi -show drun</b> To get specific output from the Desktop file run dialog.</p>
<p>To redirect the debug output to a file (<b>~/rofi.log</b>) add:</p>
<dl> 
 
<dd> <pre>rofi -show drun -log ~/rofi.log
    </pre> </dd>
</dl>
<p>Specifying the logfile automatically enabled all log domains. This can be useful when rofi is launched from a window manager.</p> <h2>Creating a backtrace</h2>
<p>First make sure you compile <b>rofi</b> with debug symbols:</p>
<dl> 
 
<dd> <pre>make CFLAGS=&quot;-O0 -g3&quot; clean rofi
    </pre> </dd>
</dl>
<p>Getting a backtrace using GDB is not very handy. Because if rofi get stuck, it grabs keyboard and mouse. So if it crashes in GDB you are stuck. The best way to go is to enable core file. (ulimit -c unlimited in bash) then make rofi crash. You can then load the core in GDB.</p>
<dl> 
 
<dd> <pre>gdb rofi core
    </pre> </dd>
</dl>
<p>Then type inside gdb:</p>
<dl> 
 
<dd> <pre>thread apply all bt
    </pre> </dd>
</dl>
<p>The output trace is useful when reporting crashes.</p>
<p>Some distribution have <b>systemd-coredump</b>, this way you can easily get a backtrace via <b>coredumpctl</b>.</p> <h2>SEE ALSO</h2>
<p>rofi-sensible-terminal(1), <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1), rofi-theme(5), rofi-script(5), rofi-keys(5),rofi-theme-selector(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Qball Cow &lt;qball@blame.services&gt;</dd>
</dl>
