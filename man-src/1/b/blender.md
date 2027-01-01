---

title: "blender(1)"
name: "blender"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blender/"
description: "blender – a full-featured 3D application"
---

<p>blender – a full-featured 3D application</p> <h2>SYNOPSIS</h2>
<pre><code>blender [args ...] [file] [args ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>blender</b> is a full-featured 3D application. It supports the entirety of the 3D pipeline - modeling, rigging, animation, simulation, rendering, compositing, motion tracking, and video editing.</p>
<p>Use Blender to create 3D images and animations, films and commercials, content for games, architectural and industrial visualizations, and scientific visualizations.</p>
<p>https://www.blender.org</p> <h2>OPTIONS</h2>
<p>Usage: blender [args ...] [file] [args ...] <br/>
</p> <h3>Render Options:</h3>
<dl> 
<dt><b>-b or --background</b></dt> 
<dd>Run in background (often used for UI-less rendering).  </dd>
<dd>The audio device is disabled in background-mode by default <br/> and can be re-enabled by passing in '-setaudio Default' afterwards.  </dd></dl>
<dl> 
<dt><b>-a or --render-anim</b></dt> 
<dd>Render frames from start to end (inclusive).  </dd> 
<dt><b>-S or --scene &lt;name&gt;</b></dt> 
<dd>Set the active scene &lt;name&gt; for rendering.  </dd> 
<dt><b>-f or --render-frame &lt;frame&gt;</b></dt> 
<dd>Render frame &lt;frame&gt; and save it.  </dd>
<dd>* +&lt;frame&gt; start frame relative, -&lt;frame&gt; end frame relative. <br/> * A comma separated list of frames can also be used (no spaces). <br/> * A range of frames can be expressed using '..' separator between the first and last frames (inclusive).  </dd></dl>
<dl> 
<dt><b>-s or --frame-start &lt;frame&gt;</b></dt> 
<dd>Set start to frame &lt;frame&gt;, supports +/- for relative frames too.  </dd> 
<dt><b>-e or --frame-end &lt;frame&gt;</b></dt> 
<dd>Set end to frame &lt;frame&gt;, supports +/- for relative frames too.  </dd> 
<dt><b>-j or --frame-jump &lt;frames&gt;</b></dt> 
<dd>Set number of frames to step forward after each rendered frame.  </dd> 
<dt><b>-o or --render-output &lt;path&gt;</b></dt> 
<dd>Set the render path and file name. <br/> Use '//' at the start of the path to render relative to the blend-file.  </dd>
<dd>You can use path templating features such as '{blend_name}' in the path. <br/> See Blender's documentation on path templates for more details.  </dd> 
 
<dd>The '#' characters are replaced by the frame number, and used to define zero padding.  </dd> 
 
<dd>* 'animation_##_test.png' becomes 'animation_01_test.png' <br/> * 'test-######.png' becomes 'test-000001.png'  </dd> 
 
<dd>When the filename does not contain '#', the suffix '####' is added to the filename.  </dd> 
 
<dd>The frame number will be added at the end of the filename, eg: <br/> # blender -b animation.blend -o //render_ -F PNG -x 1 -a <br/> '//render_' becomes '//render_####', writing frames as '//render_0001.png'  </dd></dl>
<dl> 
<dt><b>-E or --engine &lt;engine&gt;</b></dt> 
<dd>Specify the render engine. <br/> Use '-E help' to list available engines.  </dd> 
<dt><b>-t or --threads &lt;threads&gt;</b></dt> 
<dd>Use amount of &lt;threads&gt; for rendering and other operations <br/> [1-1024], 0 to use the systems processor count.  </dd>
</dl> <h3>Cycles Render Options:</h3><p> Cycles add-on options must be specified following a double dash. <br/>
</p>
<dl> 
<dt><b>--cycles-device &lt;device&gt;</b></dt> 
<dd>Set the device used for rendering. <br/> Valid options are: 'CPU' 'CUDA' 'OPTIX' 'HIP' 'ONEAPI' 'METAL'.  </dd>
<dd>Append +CPU to a GPU device to render on both CPU and GPU.  </dd> 
 
<dd>Example: <br/> # blender -b file.blend -f 20 -- --cycles-device OPTIX</dd></dl>
<dl> 
<dt><b>--cycles-print-stats</b></dt> 
<dd>Log statistics about render memory and time usage.  </dd>
</dl> <h3>Format Options:</h3>
<dl> 
<dt><b>-F or --render-format &lt;format&gt;</b></dt> 
<dd>Set the render format. <br/> Valid options are: <br/> 'TGA' 'RAWTGA' 'JPEG' 'IRIS' 'PNG' 'BMP' 'HDR' 'TIFF'.  </dd>
<dd>Formats that can be compiled into Blender, not available on all systems: <br/> 'OPEN_EXR' 'OPEN_EXR_MULTILAYER' 'FFMPEG' 'CINEON' 'DPX' 'JP2' 'WEBP'.  </dd></dl>
<dl> 
<dt><b>-x or --use-extension &lt;bool&gt;</b></dt> 
<dd>Set option to add the file extension to the end of the file.  </dd>
</dl> <h3>Animation Playback Options:</h3>
<dl> 
<dt><b>-a &lt;options&gt; &lt;file(s)&gt;</b></dt> 
<dd>Instead of showing Blender's user interface, this runs Blender as an animation player, <br/> to view movies and image sequences rendered in Blender (ignored if '-b' is set).  </dd>
<dd>Playback Arguments:  </dd> 
 
<dd>-p &lt;sx&gt; &lt;sy&gt; <br/> Open with lower left corner at &lt;sx&gt;, &lt;sy&gt;. <br/> -m <br/> Read from disk (Do not buffer). <br/> -f &lt;fps&gt; &lt;fps_base&gt; <br/> Specify FPS to start with. <br/> -j &lt;frame&gt; <br/> Set frame step to &lt;frame&gt;. <br/> -s &lt;frame&gt; <br/> Play from &lt;frame&gt;. <br/> -e &lt;frame&gt; <br/> Play until &lt;frame&gt;. <br/> -c &lt;cache_memory&gt; <br/> Amount of memory in megabytes to allow for caching images during playback. <br/> Zero disables (clamping to a fixed number of frames instead).  </dd></dl> <h3>Window Options:</h3>
<dl> 
<dt><b>-w or --window-border</b></dt> 
<dd>Force opening with borders, in a normal (non maximized) state.  </dd> 
<dt><b>-M or --window-maximized</b></dt> 
<dd>Force opening maximized.  </dd> 
<dt><b>-W or --window-fullscreen</b></dt> 
<dd>Force opening full-screen.  </dd> 
<dt><b>-p or --window-geometry &lt;sx&gt; &lt;sy&gt; &lt;w&gt; &lt;h&gt;</b></dt> 
<dd>Open with lower left corner at &lt;sx&gt;, &lt;sy&gt; and width and height as &lt;w&gt;, &lt;h&gt;.  </dd> 
<dt><b>-con or --start-console</b></dt> 
<dd>Start with the console window open (ignored if '-b' is set), (Windows only).  </dd> 
<dt><b>--no-native-pixels</b></dt> 
<dd>Do not use native pixel size, for high resolution displays (MacBook 'Retina').  </dd> 
<dt><b>--no-window-frame</b></dt> 
<dd>Disable all window decorations (Linux only).  </dd> 
<dt><b>--no-window-focus</b></dt> 
<dd>Open behind other windows and without taking focus.  </dd>
</dl> <h3>Python Options:</h3>
<dl> 
<dt><b>-y or --enable-autoexec</b></dt> 
<dd>Enable automatic Python script execution.  </dd> 
<dt><b>-Y or --disable-autoexec</b></dt> 
<dd>Disable automatic Python script execution (Python-drivers &amp; startup scripts), (default).  </dd>
</dl>
<dl> 
<dt><b>-P or --python &lt;filepath&gt;</b></dt> 
<dd>Run the given Python script file.  </dd> 
<dt><b>--python-text &lt;name&gt;</b></dt> 
<dd>Run the given Python script text block.  </dd> 
<dt><b>--python-expr &lt;expression&gt;</b></dt> 
<dd>Run the given expression as a Python script.  </dd> 
<dt><b>--python-console</b></dt> 
<dd>Run Blender with an interactive console.  </dd> 
<dt><b>--python-exit-code &lt;code&gt;</b></dt> 
<dd>Set the exit-code in [0..255] to exit if a Python exception is raised <br/> (only for scripts executed from the command line), zero disables.  </dd> 
<dt><b>--python-use-system-env</b></dt> 
<dd>Allow Python to use system environment variables such as 'PYTHONPATH' and the user site-packages directory.  </dd> 
<dt><b>--addons &lt;addon(s)&gt;</b></dt> 
<dd>Comma separated list (no spaces) of add-ons to enable in addition to any default add-ons.  </dd>
</dl> <h3>Network Options:</h3>
<dl> 
<dt><b>--online-mode</b></dt> 
<dd>Allow internet access, overriding the preference.  </dd> 
<dt><b>--offline-mode</b></dt> 
<dd>Disallow internet access, overriding the preference.  </dd>
</dl> <h3>Logging Options:</h3>
<dl> 
<dt><b>--log &lt;match&gt;</b></dt> 
<dd>Enable logging categories, taking a single comma separated argument.  </dd>
<dd>--log &quot;*&quot;: log everything <br/> --log &quot;event&quot;: logs every category starting with 'event'. <br/> --log &quot;render,cycles&quot;: log both render and cycles messages. <br/> --log &quot;*mesh*&quot;: log every category containing 'mesh' sub-string. <br/> --log &quot;*,^operator&quot;: log everything except operators, with '^prefix' to exclude.  </dd></dl>
<dl> 
<dt><b>--log-level &lt;level&gt;</b></dt> 
<dd>Set the logging verbosity level.  </dd>
<dd>fatal: Fatal errors only <br/> error: Errors only <br/> warning: Warnings <br/> info: Information about devices, files, configuration, operations <br/> debug: Verbose messages for developers <br/> trace: Very verbose code execution tracing  </dd></dl>
<dl> 
<dt><b>--log-show-memory</b></dt> 
<dd>Show memory usage for each log message.  </dd> 
<dt><b>--log-show-source</b></dt> 
<dd>Show source file and function name in output.  </dd> 
<dt><b>--log-show-backtrace</b></dt> 
<dd>Show a back trace for each log message (debug builds only).  </dd> 
<dt><b>--log-file &lt;filepath&gt;</b></dt> 
<dd>Set a file to output the log to.  </dd> 
<dt><b>--log-list-categories</b></dt> 
<dd>List all available logging categories for '--log', and exit.  </dd>
</dl> <h3>Debug Options:</h3>
<dl> 
<dt><b>-d or --debug</b></dt> 
<dd>Turn debugging on.  </dd>
<dd>* Enables memory error detection <br/> * Disables mouse grab (to interact with a debugger in some cases) <br/> * Keeps Python's 'sys.stdin' rather than setting it to None  </dd></dl>
<dl> 
<dt><b>--debug-value &lt;value&gt;</b></dt> 
<dd>Set debug value of &lt;value&gt; on startup.  </dd>
</dl>
<dl> 
<dt><b>--debug-events</b></dt> 
<dd>Enable debug messages for the event system.  </dd> 
<dt><b>--debug-handlers</b></dt> 
<dd>Enable debug messages for event handling.  </dd> 
<dt><b>--debug-libmv</b></dt> 
<dd>Enable debug messages from libmv library.  </dd> 
<dt><b>--debug-memory</b></dt> 
<dd>Enable fully guarded memory allocation and debugging.  </dd> 
<dt><b>--debug-jobs</b></dt> 
<dd>Enable time profiling for background jobs.  </dd> 
<dt><b>--debug-python</b></dt> 
<dd>Enable debug messages for Python.  </dd> 
<dt><b>--debug-depsgraph</b></dt> 
<dd>Enable all debug messages from dependency graph.  </dd> 
<dt><b>--debug-depsgraph-eval</b></dt> 
<dd>Enable debug messages from dependency graph related on evaluation.  </dd> 
<dt><b>--debug-depsgraph-build</b></dt> 
<dd>Enable debug messages from dependency graph related on graph construction.  </dd> 
<dt><b>--debug-depsgraph-tag</b></dt> 
<dd>Enable debug messages from dependency graph related on tagging.  </dd> 
<dt><b>--debug-depsgraph-no-threads</b></dt> 
<dd>Switch dependency graph to a single threaded evaluation.  </dd> 
<dt><b>--debug-depsgraph-time</b></dt> 
<dd>Enable debug messages from dependency graph related on timing.  </dd> 
<dt><b>--debug-depsgraph-pretty</b></dt> 
<dd>Enable colors for dependency graph debug messages.  </dd> 
<dt><b>--debug-depsgraph-uid</b></dt> 
<dd>Verify validness of session-wide identifiers assigned to ID data-blocks.  </dd> 
<dt><b>--debug-ghost</b></dt> 
<dd>Enable debug messages for Ghost (Linux only).  </dd> 
<dt><b>--debug-wintab</b></dt> 
<dd>Enable debug messages for Wintab.  </dd> 
<dt><b>--debug-gpu</b></dt> 
<dd>Enable GPU debug context and information for OpenGL 4.3+.  </dd> 
<dt><b>--debug-gpu-force-workarounds</b></dt> 
<dd>Enable workarounds for typical GPU issues and disable all GPU extensions.  </dd> 
<dt><b>--debug-gpu-compile-shaders</b></dt> 
<dd>Compile all statically defined shaders to test platform compatibility.  </dd> 
<dt><b>--debug-gpu-shader-debug-info</b></dt> 
<dd>Enable shader debug info generation (Vulkan only).  </dd> 
<dt><b>--debug-gpu-vulkan-local-read</b></dt> 
<dd>Force Vulkan dynamic rendering local read when supported by device.  </dd> 
<dt><b>--debug-wm</b></dt> 
<dd>Enable debug messages for the window manager, shows all operators in search, shows keymap errors.  </dd> 
<dt><b>--debug-xr</b></dt> 
<dd>Enable debug messages for virtual reality contexts. <br/> Enables the OpenXR API validation layer, (OpenXR) debug messages and general information prints.  </dd> 
<dt><b>--debug-xr-time</b></dt> 
<dd>Enable debug messages for virtual reality frame rendering times.  </dd> 
<dt><b>--debug-all</b></dt> 
<dd>Enable all debug messages.  </dd> 
<dt><b>--debug-io</b></dt> 
<dd>Enable debug messages for I/O.  </dd>
</dl>
<dl> 
<dt><b>--debug-fpe</b></dt> 
<dd>Enable floating-point exceptions.  </dd> 
<dt><b>--debug-exit-on-error</b></dt> 
<dd>Immediately exit when internal errors are detected.  </dd> 
<dt><b>--debug-freestyle</b></dt> 
<dd>Enable debug messages for Freestyle.  </dd> 
<dt><b>--disable-crash-handler</b></dt> 
<dd>Disable the crash handler.  </dd> 
<dt><b>--disable-abort-handler</b></dt> 
<dd>Disable the abort handler.  </dd> 
<dt><b>--verbose &lt;verbose&gt;</b></dt> 
<dd>Set the logging verbosity level for debug messages that support it.  </dd> 
<dt><b>-q or --quiet</b></dt> 
<dd>Suppress status printing (warnings &amp; errors are still printed).  </dd>
</dl> <h3>GPU Options:</h3>
<dl> 
<dt><b>--gpu-backend</b></dt> 
<dd>Force to use a specific GPU backend. Valid options: 'opengl' or 'vulkan'.  </dd> 
<dt><b>--gpu-vsync</b></dt> 
<dd>Set the VSync. <br/> Valid options are: 'on', 'off' &amp; 'auto' for adaptive sync.  </dd>
<dd>* The default settings depend on the GPU driver. <br/> * Disabling VSync can be useful for testing performance. <br/> * 'auto' is only supported by the OpenGL backend.  </dd></dl>
<dl> 
<dt><b>--gpu-compilation-subprocesses</b></dt> 
<dd>Override the Max Compilation Subprocesses setting (OpenGL only).  </dd> 
<dt><b>--profile-gpu</b></dt> 
<dd>Enable CPU &amp; GPU performance profiling for GPU debug groups <br/> (Outputs a profile.json file in the Trace Event Format to the current directory)  </dd>
</dl> <h3>Misc Options:</h3>
<dl> 
<dt><b>--open-last</b></dt> 
<dd>Open the most recently opened blend file, instead of the default startup file.  </dd> 
<dt><b>--app-template &lt;template&gt;</b></dt> 
<dd>Set the application template (matching the directory name), use 'default' for none.  </dd> 
<dt><b>--factory-startup</b></dt> 
<dd>Skip reading the 'startup.blend' in the users home directory.  </dd> 
<dt><b>--enable-event-simulate</b></dt> 
<dd>Enable event simulation testing feature 'bpy.types.Window.event_simulate'.  </dd>
</dl>
<dl> 
<dt><b>--env-system-datafiles</b></dt> 
<dd>Set the BLENDER_SYSTEM_DATAFILES environment variable.  </dd> 
<dt><b>--env-system-scripts</b></dt> 
<dd>Set the BLENDER_SYSTEM_SCRIPTS environment variable.  </dd> 
<dt><b>--env-system-extensions</b></dt> 
<dd>Set the BLENDER_SYSTEM_EXTENSIONS environment variable.  </dd> 
<dt><b>--env-system-python</b></dt> 
<dd>Set the BLENDER_SYSTEM_PYTHON environment variable.  </dd>
</dl>
<dl> 
<dt><b>-noaudio</b></dt> 
<dd>Force sound system to None.  </dd> 
<dt><b>-setaudio</b></dt> 
<dd>Force sound system to a specific device. <br/> 'None' 'Default' 'SDL' 'OpenAL' 'CoreAudio' 'JACK' 'PulseAudio' 'WASAPI'.  </dd>
</dl>
<dl> 
<dt><b>-c or --command &lt;command&gt;</b></dt> 
<dd>Run a command which consumes all remaining arguments. <br/> Use '-c help' to list all other commands. <br/> Pass '--help' after the command to see its help text.  </dd>
<dd>This implies '--background' mode.  </dd></dl>
<dl> 
<dt><b>-h or --help</b></dt> 
<dd>Print this help text and exit.  </dd> 
<dt><b>/?</b></dt> 
<dd>Print this help text and exit (Windows only).  </dd> 
<dt><b>-r or --register</b></dt> 
<dd>Register blend-file extension for current user, then exit (Windows &amp; Linux only).  </dd> 
<dt><b>--register-allusers</b></dt> 
<dd>Register blend-file extension for all users, then exit (Windows &amp; Linux only).  </dd> 
<dt><b>--unregister</b></dt> 
<dd>Unregister blend-file extension for current user, then exit (Windows &amp; Linux only).  </dd> 
<dt><b>--unregister-allusers</b></dt> 
<dd>Unregister blend-file extension for all users, then exit (Windows &amp; Linux only).  </dd> 
<dt><b>--qos &lt;level&gt;</b></dt> 
<dd>Set the Quality of Service (QoS) mode for hybrid CPU architectures (Windows only).  </dd>
<dd>default: Uses the default behavior of the OS. <br/> high: Always makes use of performance cores. <br/> eco: Schedules Blender threads exclusively to efficiency cores.  </dd></dl>
<dl> 
<dt><b>-v or --version</b></dt> 
<dd>Print Blender version and exit.  </dd> 
<dt><b>--</b></dt> 
<dd>End option processing, following arguments passed unchanged. Access via Python's 'sys.argv'.  </dd>
</dl> <h3>Other Options:</h3>
<dl> 
<dt><b>--disable-depsgraph-on-file-load</b></dt> 
<dd>Background mode: Do not systematically build and evaluate ViewLayers' dependency graphs <br/> when loading a blend-file in background mode ('-b' or '-c' options).  </dd>
<dd>Scripts requiring evaluated data then need to explicitly ensure that <br/> an evaluated depsgraph is available <br/> (e.g. by calling 'depsgraph = context.evaluated_depsgraph_get()').  </dd> 
 
<dd>NOTE: this is a temporary option, in the future depsgraph will never be <br/> automatically generated on file load in background mode.  </dd></dl>
<dl> 
<dt><b>--disable-liboverride-auto-resync</b></dt> 
<dd>Do not perform library override automatic resync when loading a new blend-file.  </dd>
<dd>NOTE: this is an alternative way to get the same effect as when setting the <br/> 'No Override Auto Resync' User Preferences Debug option.  </dd></dl>
<dl> 
<dt><b>--debug-ffmpeg</b></dt> 
<dd>Enable debug messages from FFmpeg video input and output.  </dd> 
<dt><b>--debug-cycles</b></dt> 
<dd>Enable debug messages from Cycles.  </dd>
</dl> <h3>Argument Parsing:</h3> <h3>Arguments must be separated by white space, eg:</h3><p> # blender -ba test.blend <br/> ...will exit since '-ba' is an unknown argument.</p> <h3>Argument Order:</h3> <h3>Arguments are executed in the order they are given. eg:</h3><p> # blender --background test.blend --render-frame 1 --render-output &quot;/tmp&quot; <br/> ...will not render to '/tmp' because '--render-frame 1' renders before the output path is set. <br/> # blender --background --render-output /tmp test.blend --render-frame 1 <br/> ...will not render to '/tmp' because loading the blend-file overwrites the render output that was set. <br/> # blender --background test.blend --render-output /tmp --render-frame 1 <br/> ...works as expected.</p> <h2>ENVIRONMENT VARIABLES</h2><p> $BLENDER_USER_RESOURCES Replace default directory of all user files. <br/> Other 'BLENDER_USER_*' variables override when set. <br/> $BLENDER_USER_CONFIG Directory for user configuration files. <br/> $BLENDER_USER_SCRIPTS Directory for user scripts. <br/> $BLENDER_USER_EXTENSIONS Directory for user extensions. <br/> $BLENDER_USER_DATAFILES Directory for user data files (icons, translations, ..). <br/> $BLENDER_SYSTEM_RESOURCES Replace default directory of all bundled resource files. <br/> $BLENDER_SYSTEM_SCRIPTS Directories to add extra scripts. <br/> $BLENDER_SYSTEM_EXTENSIONS Directory for system extensions repository. <br/> $BLENDER_SYSTEM_DATAFILES Directory to replace bundled datafiles. <br/> $BLENDER_SYSTEM_PYTHON Directory to replace bundled Python libraries. <br/> $BLENDER_CUSTOM_SPLASH Full path to an image that replaces the splash screen. <br/> $BLENDER_CUSTOM_SPLASH_BANNER Full path to an image to overlay on the splash screen. <br/> $BLENDER_OCIO Path to override the OpenColorIO configuration file. <br/> If not set, the 'OCIO' environment variable is used. <br/> $TMPDIR Store temporary files here (UNIX Systems). <br/> The path must reference an existing directory or it will be ignored.</p>
 <h2>SEE ALSO</h2>
<p><b>luxrender(1)</b></p>
 <h2>AUTHORS</h2>
<p>This manpage was written for a Debian GNU/Linux system by Daniel Mester &lt;mester@uni-bremen.de&gt; and updated by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and Dan Eicher &lt;dan@trollwerks.org&gt;.</p>
