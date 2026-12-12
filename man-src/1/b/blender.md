---

title: "blender(1)"
name: "blender"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blender/"
description: "blender – a 3D modelling and rendering package"
---

<p> blender &#8211; a 3D modelling and rendering package </p>
<h2>SYNOPSIS</h2>
<p> <code>blender [args &#8230;] [file] [args &#8230;]</code> </p>
<h2>DESCRIPTION</h2>
<p> <code>blender</code> is a 3D modelling and rendering package. It is the in-house software of a high quality animation studio, Blender has proven to be an extremely fast and versatile design instrument. The software has a personal touch, offering a unique approach to the world of Three Dimensions. </p>
<p> Use Blender to create TV commercials, to make technical visualizations, business graphics, to do some morphing, or design user interfaces. You can easy build and manage complex environments. The renderer is versatile and extremely fast. All basic animation principles (curves &amp; keys) are well implemented. </p>
<p> <a rel="nofollow" href="http://www.blender.org">http://www.blender.org</a></p>
<h2>OPTIONS</h2>
<p> Blender 2.66 Usage: blender [args &#8230;] [file] [args &#8230;] </p>
<h3>Render Options:</h3>
<dl>
<dt><code>-b or --background &lt;file&gt;</code></dt>
<dd>
 Load &lt;file&gt; in background (often used for UI-less rendering) </dd>
<dt><code>-a or --render-anim</code></dt>
<dd>
 Render frames from start to end (inclusive) </dd>
<dt><code>-S or --scene &lt;name&gt;</code></dt>
<dd>
 Set the active scene &lt;name&gt; for rendering </dd>
<dt><code>-f or --render-frame &lt;frame&gt;</code></dt>
<dd>
 Render frame &lt;frame&gt; and save it.<br/>
 +&lt;frame&gt; start frame relative, -&lt;frame&gt; end frame relative. </dd>
<dt><code>-s or --frame-start &lt;frame&gt;</code></dt>
<dd>
 Set start to frame &lt;frame&gt; (use before the -a argument) </dd>
<dt><code>-e or --frame-end &lt;frame&gt;</code></dt>
<dd>
 Set end to frame &lt;frame&gt; (use before the -a argument) </dd>
<dt><code>-j or --frame-jump &lt;frames&gt;</code></dt>
<dd>
 Set number of frames to step forward after each rendered frame </dd>
<dt><code>-o or --render-output &lt;path&gt;</code></dt>
<dd>
 Set the render path and file name.<br/>
 Use // at the start of the path to </dd>
<p>&nbsp;render relative to the blend file.<br/>
 The # characters are replaced by the frame number, and used to define zero padding. </p>
<p>&nbsp;ani_##_test.png becomes ani_01_test.png </p>
<p>&nbsp;test-######.png becomes test-000001.png </p>
<p>&nbsp;When the filename does not contain&nbsp;#, The suffix&nbsp;####&nbsp;is added to the filename<br/>
 The frame number will be added at the end of the filename. </p>
<p>&nbsp;eg: blender -b foobar.blend -o&nbsp;//render_&nbsp;-F PNG -x 1 -a </p>
<p>&nbsp;//render_&nbsp;becomes&nbsp;//render_####, writing frames as&nbsp;//render_0001.png// </p>
<dt><code>-E or --engine &lt;engine&gt;</code></dt>
<dd>
 Specify the render engine<br/>
 use -E help to list available engines </dd>
</dl>
<h3>Format Options:</h3>
<dl>
<dt><code>-F or --render-format &lt;format&gt;</code></dt>
<dd>
 Set the render format, Valid options are&#8230; </dd>
<p>&nbsp;TGA IRIS JPEG MOVIE IRIZ RAWTGA </p>
<p>&nbsp;AVIRAW AVIJPEG PNG BMP FRAMESERVER<br/>
 (formats that can be compiled into blender, not available on all systems) </p>
<p>&nbsp;HDR TIFF EXR MULTILAYER MPEG AVICODEC QUICKTIME CINEON DPX DDS </p>
<dt><code>-x or --use-extension &lt;bool&gt;</code></dt>
<dd>
 Set option to add the file extension to the end of the file </dd>
<dt><code>-t or --threads &lt;threads&gt;</code></dt>
<dd>
 Use amount of &lt;threads&gt; for rendering in background<br/>
 [1-64], 0 for systems processor count. </dd>
</dl>
<h3>Animation Playback Options:</h3>
<dl>
<dt><code>-a &lt;options&gt; &lt;file(s)&gt;</code></dt>
<dd>
 Playback &lt;file(s)&gt;, only operates this way when not running in background. </dd>
<p>&nbsp;-p&nbsp;&lt;sx&gt;&nbsp;&lt;sy&gt;&nbsp;Open with lower left corner at&nbsp;&lt;sx&gt;,&nbsp;&lt;sy&gt; </p>
<p>&nbsp;-m Read from disk&nbsp;(Don&#8217;t buffer) </p>
<p>&nbsp;-f&nbsp;&lt;fps&gt;&nbsp;&lt;fps-base&gt;&nbsp;Specify FPS to start with </p>
<p>&nbsp;-j&nbsp;&lt;frame&gt;&nbsp;Set frame step to&nbsp;&lt;frame&gt; </p>
<p>&nbsp;-s&nbsp;&lt;frame&gt;&nbsp;Play from&nbsp;&lt;frame&gt; </p>
<p>&nbsp;-e&nbsp;&lt;frame&gt;&nbsp;Play until&nbsp;&lt;frame&gt; </p>
</dl>
<h3>Window Options:</h3>
<dl>
<dt><code>-w or --window-border</code></dt>
<dd>
 Force opening with borders (default) </dd>
<dt><code>-W or --window-borderless</code></dt>
<dd>
 Force opening without borders </dd>
<dt><code>-p or --window-geometry &lt;sx&gt; &lt;sy&gt; &lt;w&gt; &lt;h&gt;</code></dt>
<dd>
 Open with lower left corner at &lt;sx&gt;, &lt;sy&gt; and width and height as &lt;w&gt;, &lt;h&gt; </dd>
<dt><code>-con or --start-console</code></dt>
<dd>
 Start with the console window open (ignored if -b is set) </dd>
</dl>
<h3>Game Engine Specific Options:</h3>
<dl>
<dt><code>-g Game Engine specific options</code></dt>
<dd>
 -g fixedtime Run on 50 hertz without dropping frames<br/>
 -g vertexarrays Use Vertex Arrays for rendering (usually faster)<br/>
 -g nomipmap No Texture Mipmapping<br/>
 -g linearmipmap Linear Texture Mipmapping instead of Nearest (default) </dd>
</dl>
<h3>Misc Options:</h3>
<dl>
<dt><code>-d or --debug</code></dt>
<dd>
 Turn debugging on </dd>
<dd> * Prints every operator call and their arguments<br/>
 * Disables mouse grab (to interact with a debugger in some cases)<br/>
 * Keeps python sys.stdin rather than setting it to None </dd>
<dt><code>--debug-fpe</code></dt>
<dd>
 Enable floating point exceptions </dd>
<dt><code>--disable-crash-handler</code></dt>
<dd>
 Disable the crash handler </dd>
<dt><code>--factory-startup</code></dt>
<dd>
 Skip reading the &quot;startup.blend&quot; in the users home directory </dd>
<dt><code>--env-system-datafiles</code></dt>
<dd>
 Set the BLENDER_SYSTEM_DATAFILES environment variable </dd>
<dt><code>--env-system-scripts</code></dt>
<dd>
 Set the BLENDER_SYSTEM_SCRIPTS environment variable </dd>
<dt><code>--env-system-python</code></dt>
<dd>
 Set the BLENDER_SYSTEM_PYTHON environment variable </dd>
<dt><code>-nojoystick</code></dt>
<dd>
 Disable joystick support </dd>
<dt><code>-noglsl</code></dt>
<dd>
 Disable GLSL shading </dd>
<dt><code>-noaudio</code></dt>
<dd>
 Force sound system to None </dd>
<dt><code>-setaudio</code></dt>
<dd>
 Force sound system to a specific device<br/>
 NULL SDL OPENAL JACK </dd>
<dt><code>-h or --help</code></dt>
<dd>
 Print this help text and exit </dd>
<dt><code>-y or --enable-autoexec</code></dt>
<dd>
 Enable automatic python script execution, (default) </dd>
<dt><code>-Y or --disable-autoexec</code></dt>
<dd>
 Disable automatic python script execution (pydrivers &amp; startup scripts) </dd>
<dt><code>-P or --python &lt;filename&gt;</code></dt>
<dd>
 Run the given Python script file </dd>
<dt><code>--python-text &lt;name&gt;</code></dt>
<dd>
 Run the given Python script text block </dd>
<dt><code>--python-console</code></dt>
<dd>
 Run blender with an interactive console </dd>
<dt><code>--addons</code></dt>
<dd>
 Comma separated list of addons (no spaces) </dd>
<dt><code>-v or --version</code></dt>
<dd>
 Print Blender version and exit </dd>
<dt><code>&#8212;</code></dt>
<dd>
 Ends option processing, following arguments passed unchanged. Access via python&#8217;s sys.argv </dd>
</dl>
<h3>Other Options:</h3>
<dl>
<dt><code>/?</code></dt>
<dd>
 Print this help text and exit (windows only) </dd>
<dt><code>--debug-python</code></dt>
<dd>
 Enable debug messages for python </dd>
<dt><code>--debug-events</code></dt>
<dd>
 Enable debug messages for the event system </dd>
<dt><code>--debug-handlers</code></dt>
<dd>
 Enable debug messages for event handling </dd>
<dt><code>--debug-wm</code></dt>
<dd>
 Enable debug messages for the window manager </dd>
<dt><code>--debug-all</code></dt>
<dd>
 Enable all debug messages (excludes libmv) </dd>
<dt><code>--debug-value &lt;value&gt;</code></dt>
<dd>
 Set debug value of &lt;value&gt; on startup </dd>
<dt><code>--debug-jobs</code></dt>
<dd>
 Enable time profiling for background jobs. </dd>
<dt><code>--verbose &lt;verbose&gt;</code></dt>
<dd>
 Set logging verbosity level. </dd>
<dt><code>-R</code></dt>
<dd>
 Register .blend extension, then exit (Windows only) </dd>
<dt><code>-r</code></dt>
<dd>
 Silently register .blend extension, then exit (Windows only) </dd>
<dt><code>--no-native-pixels</code></dt>
<dd>
 Do not use native pixel size, for high resolution displays (MacBook &#8216;Retina&#8217;) </dd>
</dl>
<h3>Argument Parsing:</h3>
<p>&nbsp;arguments must be separated by white space. eg<br/>
&nbsp;&nbsp;&quot;blender -ba test.blend&quot;<br/>
&nbsp;&#8230;will ignore the&nbsp;&#8216;a&#8217;<br/>
&nbsp;&nbsp;&quot;blender -b test.blend -f8&quot;<br/>
&nbsp;&#8230;will ignore 8 because there is no space between the -f and the frame value </p>
<h3>Argument Order:</h3>
<p> Arguments are executed in the order they are given. eg<br/>
&nbsp;&nbsp;&quot;blender &#8211;background test.blend &#8211;render-frame 1 &#8211;render-output&nbsp;/tmp&quot;<br/>
&nbsp;&#8230;will not render to&nbsp;/tmp because&nbsp;&#8216;&#8211;render-frame 1&#8217;&nbsp;renders before the output path is set<br/>
&nbsp;&nbsp;&quot;blender &#8211;background &#8211;render-output&nbsp;/tmp test.blend &#8211;render-frame 1&quot;<br/>
&nbsp;&#8230;will not render to&nbsp;/tmp because loading the blend file overwrites the render output that was set<br/>
&nbsp;&nbsp;&quot;blender &#8211;background test.blend &#8211;render-output&nbsp;/tmp &#8211;render-frame 1&quot;&nbsp;works as expected. </p>
<h2>ENVIRONMENT VARIABLES</h2>
<p>&nbsp;&nbsp;<i>BLENDER_USER_CONFIG</i>&nbsp;Directory for user configuration files.<br/>
&nbsp;&nbsp;<i>BLENDER_USER_SCRIPTS</i>&nbsp;Directory for user scripts.<br/>
&nbsp;&nbsp;<i>BLENDER_SYSTEM_SCRIPTS</i>&nbsp;Directory for system wide scripts.<br/>
&nbsp;&nbsp;<i>Directory</i>&nbsp;for user data files&nbsp;(icons, translations, ..).<br/>
&nbsp;&nbsp;<i>BLENDER_SYSTEM_DATAFILES</i>&nbsp;Directory for system wide data files.<br/>
&nbsp;&nbsp;<i>BLENDER_SYSTEM_PYTHON</i>&nbsp;Directory for system python libraries.<br/>
&nbsp;&nbsp;<i>TMP</i>&nbsp;or&nbsp;<i>TMPDIR</i>&nbsp;Store temporary files here.<br/>
&nbsp;&nbsp;<i>PYTHONHOME</i>&nbsp;Path to the python directory, eg.&nbsp;/usr/lib/python. </p>
<h2>SEE ALSO</h2>
<p> <code>yafaray(1)</code> </p>
<h2>AUTHORS</h2>
<p> This manpage was written for a Debian GNU/Linux system by Daniel Mester &lt;mester [at] uni-bremen.de&gt; and updated by Cyril Brulebois &lt;cyril.brulebois [at] enst-bretagne.fr&gt; and Dan Eicher &lt;dan [at] trollwerks.org&gt;. </p>
