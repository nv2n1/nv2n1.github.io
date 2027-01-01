---

title: "darktable(1)"
name: "darktable"
section: "1"
letter: "d"
url: "/docs/linux/man/1-darktable/"
description: "darktable – a digital photography workflow application"
---

<p>darktable – a digital photography workflow application</p> <h2>SYNOPSIS</h2>
<pre><code>    darktable [options] [IMG_1234.{RAW,...}|image_folder/]</code></pre><p>Options:</p><pre><code>    --cachedir &lt;user cache directory&gt;
    --conf &lt;key&gt;=&lt;value&gt;
    --configdir &lt;user config directory&gt;
    -d {all,cache,camctl,camsupport,control,dev,fswatch,imageio,input,
        ioporder,lighttable,lua,masks,memory,nan,opencl,params,perf,
        pwstorage,print,signal,sql,undo}
    --datadir &lt;data directory&gt;
    --disable-opencl
    -h, --help
    --library &lt;library file&gt;
    --localedir &lt;locale directory&gt;
    --luacmd &lt;lua command&gt;
    --moduledir &lt;module directory&gt;
    --noiseprofiles &lt;noiseprofiles json file&gt;
    -t &lt;num openmp threads&gt;
    --tmpdir &lt;tmp directory&gt;
    --version</code></pre><h2>DESCRIPTION</h2>
<p><b>darktable</b> is a digital photography workflow application for <b>Linux</b>, <b>Mac OS X</b> and several other <b>Unices</b>.</p>
<p>The application is designed to ease editing and consistent processing of large photo sessions and provides an easy to use digital lighttable and a set of sophisticated post-processing tools.</p>
<p>Most processing is done in 32-bit floating point per channel mode in device independent <b>CIE L*a*b*</b> color space. <b>darktable</b> is also fully color managed, which gives you full control over the look of the photos.</p>
<p>The application relies on a modern plugin architecture thus making it easy for 3rd party developers to extend the existing capabilities of the application. All lighttable and darkroom features are implemented as plugins, so you can create your plugins reusing existing code. Most workflow specific things can also be scripted in <b>Lua</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>IMG_1234.RAW or image_folder/</b></dt> 
<dd>You may optionally supply the filename of an image or the name of a folder containing image files. If a filename is given darktable starts in darkroom view with that file opened. If a folder is given darktable starts in lighttable view with the content of that folder as the current collection. If there is already an instance of darktable running (using the same library) the image or folder will be opened there, using <b>D-Bus</b> to communicate between the two processes.</dd> 
<dt><b>--cachedir &lt;cache directory&gt;</b></dt> 
<dd>darktable keeps a cache of image thumbnails for fast image preview and of precompiled OpenCL binaries for fast startup. By default the cache is located in &quot;$HOME/.cache/darktable/&quot;. There may exist multiple thumbnail caches in parallel - one for each library file.</dd> 
<dt><b>--conf &lt;key&gt;=&lt;value&gt;</b></dt> 
<dd>darktable supports a rich set of configuration parameters which the user defines in &quot;darktablerc&quot; - darktable's configuration file in the user config directory. You may temporarily overwrite individual settings on the command line with this option - however, these settings will not be stored in &quot;darktablerc&quot;.</dd> 
<dt><b>--configdir &lt;config directory&gt;</b></dt> 
<dd>This option defines the directory where darktable stores the user specific configuration. The default place is &quot;$HOME/.config/darktable/&quot;.</dd> 
<dt><b>-d &lt;debug option&gt;</b></dt> 
<dd>This option enables debug output to the terminal. There are several subsystems of darktable and debugging of each of them can be activated separately. You can use this option multiple times if you want debugging output of more than one subsystem. <p>A few of those debug options are:</p> </dd>
</dl> <dl> 
<dt><b>control</b></dt> 
<dd>Enable job queue debugging. If you redirect darktable's output to <b>control.log</b> and call <b>./tools/create_control_svg.sh control.log</b>, you will get a nice <b>control.svg</b> with a visualization of the threads' work.</dd> 
<dt><b>cache</b></dt> 
<dd>This will give you a lot of debugging info about the thumbnail cache for lighttable mode. If compiled in debug mode, this will also tell you where in the code a certain buffer has last been locked.</dd> 
<dt><b>perf</b></dt> 
<dd>Use this for performance tweaking your darkroom modules. It will rdtsc-measure the runtimes of all plugins and print them to stdout.</dd> 
<dt><b>all</b></dt> 
<dd>Enable all debugging output. In general this is not very useful.</dd>
</dl> 
<dl> 
<dt><b>--datadir &lt;data directory&gt;</b></dt> 
<dd>This option defines the directory where darktable finds its runtime data. The default place depends on your installation. Typical places are &quot;/opt/darktable/share/darktable/&quot; and &quot;/usr/share/darktable/&quot;.</dd> 
<dt><b>--disable-opencl</b></dt> 
<dd>Prevent darktable from initializing the OpenCL subsystem. Use this option in case darktable crashes at startup due to a defective OpenCL implementation.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the available command line options and exit.</dd> 
<dt><b>--library &lt;library file&gt;</b></dt> 
<dd>darktable keeps image information in an sqlite database for fast access. The default location of that database file is &quot;$HOME/.config/darktable/library.db&quot;. You may give an alternative location, e.g. if you want to do some experiments without compromising your original library.db. If the database file does not exist, darktable creates it for you. You may also give &quot;:memory:&quot; as a library file in which case the database is kept in system memory - all changes are discarded when darktable terminates.</dd> 
<dt><b>--localedir &lt;locale directory&gt;</b></dt> 
<dd>The place where darktable finds its language specific text strings. The default place depends on your installation. Typical places are &quot;/opt/darktable/share/locale/&quot; and &quot;/usr/share/locale/&quot;.</dd> 
<dt><b>--luacmd &lt;lua command&gt;</b></dt> 
<dd>A string containing lua commands to execute after lua initialization. These commands will be run after your &quot;luarc&quot; file. <p>If lua is not compiled in, this option will be accepted but won't do anything.</p> </dd> 
<dt><b>--moduledir &lt;module directory&gt;</b></dt> 
<dd>darktable has a modular structure and organizes its modules as shared libraries for loading at runtime. With this option you tell darktable where to look for its shared libraries. The default place depends on your installation; typical places are &quot;/opt/darktable/lib/darktable/&quot; and &quot;/usr/lib/darktable/&quot;.</dd> 
<dt><b>--noiseprofiles &lt;noiseprofiles json file&gt;</b></dt> 
<dd>darktable's profiled denoise module uses camera specific profile data that gets loaded from an external JSON file. With this option the file to be loaded can be changed to allow testing alternative profiles. The default profile file is &quot;noiseprofiles.json&quot; and is typically found in &quot;/opt/darktable/share/darktable/&quot; or &quot;/usr/share/darktable/&quot;.</dd> 
<dt><b>-t &lt;num openmp threads&gt;</b></dt> 
<dd>darktable uses OpenMP to parallelize many computation steps and make use of all the available CPU cores. With this option you can specify the number of threads to use. Valid values are between 1 and 100.</dd> 
<dt><b>--tmpdir &lt;tmp directory&gt;</b></dt> 
<dd>The place where darktable stores its temporary files. If this option is not supplied darktable uses the system default.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the darktable version along with some important build options and exit.</dd>
</dl> <h2>DEFAULT KEYBINDINGS</h2>
<p><i>All modes</i></p>
<dl> 
<dt><b>l</b></dt> 
<dd>Switch to lighttable view</dd> 
<dt><b>d</b></dt> 
<dd>Switch to darkroom view</dd> 
<dt><b>t</b></dt> 
<dd>Switch to tethered capture view</dd> 
<dt><b>m</b></dt> 
<dd>Switch to map view</dd> 
<dt><b>s</b></dt> 
<dd>Switch to slideshow view</dd> 
<dt><b>p</b></dt> 
<dd>Switch to print view</dd> 
<dt><b>.</b></dt> 
<dd>Switch between lighttable and darkroom views</dd> 
<dt><b>Ctrl-q</b></dt> 
<dd>Quit</dd> 
<dt><b>F11</b></dt> 
<dd>Switch between fullscreen and normal modes of the application's window</dd> 
<dt><b>Esc</b></dt> 
<dd>Leave fullscreen mode</dd> 
<dt><b>Ctrl-h</b></dt> 
<dd>Show/hide header</dd> 
<dt><b>Tab</b></dt> 
<dd>Show/hide sidebars</dd>
</dl>
<p><i>Lighttable mode</i></p>
<dl> 
<dt><b>g, Shift-g</b></dt> 
<dd>Navigate to top, bottom row</dd> 
<dt><b>PageUp, PageDown</b></dt> 
<dd>Navigate one page up, down</dd> 
<dt><b>'</b></dt> 
<dd>Scroll center</dd> 
<dt><b>Down, Left, Right, Up</b></dt> 
<dd>Scroll down, left, right, up</dd> 
<dt><b>z</b></dt> 
<dd>Preview image</dd> 
<dt><b>Ctrl-z</b></dt> 
<dd>Preview image with focus detection</dd> 
<dt><b>F1, F2, F3, F4, F5</b></dt> 
<dd>Color labels: toggle red, yellow, green, blue and purple</dd> 
<dt><b>1, 2, 3, 4, 5</b></dt> 
<dd>Star rating</dd> 
<dt><b>0</b></dt> 
<dd>Strip all stars</dd> 
<dt><b>r</b></dt> 
<dd>Mark as rejected</dd> 
<dt><b>l</b></dt> 
<dd>Realign images to the grid</dd> 
<dt><b>Alt-1</b></dt> 
<dd>Zoom in on first visible image</dd> 
<dt><b>Alt-2, 3</b></dt> 
<dd>Adjust zoom</dd> 
<dt><b>Alt-4</b></dt> 
<dd>Zoom out completely</dd> 
<dt><b>Ctrl-a</b></dt> 
<dd>Select all images</dd> 
<dt><b>Ctrl-Shift-a</b></dt> 
<dd>Select no images</dd> 
<dt><b>Ctrl-i</b></dt> 
<dd>Invert selection</dd> 
<dt><b>Ctrl-d</b></dt> 
<dd>Duplicate image</dd> 
<dt><b>Ctrl-g, Ctrl-Shift-g</b></dt> 
<dd>Group/ungroup selected images</dd> 
<dt><b>Delete</b></dt> 
<dd>Remove image from collection</dd> 
<dt><b>Ctrl-c, Ctrl-Shift-c</b></dt> 
<dd>Copy all, selected history</dd> 
<dt><b>Ctrl-v, Ctrl-Shift-v</b></dt> 
<dd>Paste all, selected history</dd> 
<dt><b>Space</b></dt> 
<dd>Toggle selection of an image</dd> 
<dt><b>Return</b></dt> 
<dd>Select an image</dd> 
<dt><b>Ctrl-e</b></dt> 
<dd>Export currently selected images</dd> 
<dt><b>Ctrl-k</b></dt> 
<dd>Jump back to the previous collection</dd> 
<dt><b>Ctrl-t</b></dt> 
<dd>Open a popup to quickly tag an image</dd> 
<dt><b>Ctrl-Shift-i</b></dt> 
<dd>Import a folder</dd> 
<dt><b>Ctrl-j</b></dt> 
<dd>Jump to the filmroll of an image</dd>
</dl>
<p><i>Darkroom mode</i></p>
<dl> 
<dt><b>Alt-1, 2, 3</b></dt> 
<dd>Zoom to 1:1, fill, and fit, respectively</dd> 
<dt><b>Ctrl-f</b></dt> 
<dd>Show/hide filmstrip</dd> 
<dt><b>Space, Backspace</b></dt> 
<dd>Step to next, previous image</dd> 
<dt><b>Ctrl-e</b></dt> 
<dd>Export current image</dd> 
<dt><b>Ctrl-c, Ctrl-Shift-c</b></dt> 
<dd>Copy all, selected history</dd> 
<dt><b>Ctrl-v, Ctrl-Shift-v</b></dt> 
<dd>Paste all, selected history</dd> 
<dt><b>o</b></dt> 
<dd>Toggle show of over- and under-exposure</dd> 
<dt><b>Ctrl-g</b></dt> 
<dd>Toggle gamut check</dd> 
<dt><b>Ctrl-s</b></dt> 
<dd>Toggle softproofing</dd> 
<dt><b>Enter</b></dt> 
<dd>In Crop &amp; Rotate module, commit the crop</dd> 
<dt><b>[, ]</b></dt> 
<dd>In Flip module, rotate 90 degrees ccw, cw</dd> 
<dt><b>&lt;, &gt;</b></dt> 
<dd>When drawing masks, decrease, increase brush opacity, respectively</dd> 
<dt><b>{, }</b></dt> 
<dd>When drawing masks, decrease, increase brush hardness, respectively</dd> 
<dt><b>[, ]</b></dt> 
<dd>When drawing masks, decrease, increase brush size, respectively</dd>
</dl>
<p><i>Tethered mode</i></p>
<dl> 
<dt><b>Ctrl-f</b></dt> 
<dd>Show/hide filmstrip</dd> 
<dt><b>v</b></dt> 
<dd>Toggle live view</dd>
</dl>
<p><i>Map mode</i></p>
<dl> 
<dt><b>Ctrl-f</b></dt> 
<dd>Show/hide filmstrip</dd> 
<dt><b>Ctrl-z</b></dt> 
<dd>Undo</dd> 
<dt><b>Ctrl-r</b></dt> 
<dd>Redo</dd>
</dl>
<p><i>Filmstrip (when the cursor is on top of the filmstrip)</i></p>
<dl> 
<dt><b>F1, F2, F3, F4, F5</b></dt> 
<dd>Color labels: toggle red, yellow, green, blue and purple</dd> 
<dt><b>1, 2, 3, 4, 5</b></dt> 
<dd>Star rating</dd> 
<dt><b>0</b></dt> 
<dd>Strip all stars</dd> 
<dt><b>r</b></dt> 
<dd>Mark as rejected</dd> 
<dt><b>Ctrl-d</b></dt> 
<dd>Duplicate image</dd> 
<dt><b>Ctrl-a</b></dt> 
<dd>Select all images</dd> 
<dt><b>Ctrl-Shift-a</b></dt> 
<dd>Select no images</dd> 
<dt><b>Ctrl-i</b></dt> 
<dd>Invert selection</dd> 
<dt><b>Ctrl-c, Ctrl-Shift-c</b></dt> 
<dd>Copy all, selected history</dd> 
<dt><b>Ctrl-v, Ctrl-Shift-v</b></dt> 
<dd>Paste all, selected history</dd>
</dl>
<p><i>Slideshow mode</i></p>
<dl> 
<dt><b>Space</b></dt> 
<dd>Start/stop playback</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-darktable-cli/">darktable-cli</a></b>(1)</p> <h2>OTHER INFO</h2>
<p>Please visit <b>darktable</b>'s website for news, blog and bug tracker: &lt;https://www.darktable.org/&gt;</p>
<p>&lt;https://www.darktable.org/usermanual/&gt; The complete darktable usermanual.</p>
<p><b>darktablerc.html</b> An overview over all default config settings. The default place depends on your installation. Typical places are &quot;/opt/darktable/share/doc/darktable/&quot; and &quot;/usr/share/doc/darktable/&quot;.</p> <h2>REPORTING BUGS</h2>
<p>Please use the bug tracker on &lt;https://github.com/darktable-org/darktable/issues&gt; to report bugs, feature requests and so on.</p> <h2>AUTHORS</h2>
<p>The principal developer of darktable is Johannes Hanika. The (hopefully) complete list of contributors to the project is:</p>
<p>* Developers: Pascal Obry Victor Forsiuk Hanno Schwalm Mario Zimmermann Ralf Brown Roman Lebedev Kofa Diederik ter Rahe Jeronimo Pellegrini Martin Straeten Bill Ferguson Miloš Komarčević Vladimir Tyrtov EdgarLux Marko Vertainen Matjaž Jeran Jonas Schäfer Hwanyong Lee bajdero</p>
<p>* Translators: Victor Forsiuk Pascal Obry Jeronimo Pellegrini Martin Straeten EdgarLux Marko Vertainen Matjaž Jeran Hwanyong Lee bajdero Besmir Godolja Elia Devito Kang-Wei Hsu Яна Тунгушпаева Báthory Péter Jan Šmucr Johan Schiff Reinder Mulder Ryo Shinozaki Tianhao Chai</p>
<p>* Sub-module rawspeed contributors (at least 1 commit): Miloš Komarčević Roman Lebedev Jonas Schäfer</p>
<p>* Sub-module integration contributors (at least 1 commit): Pascal Obry ralfbrown</p>
<p>* Sub-module lua-scripts contributors (at least 1 commit): wpferguson Bill Ferguson Michael Reiger Tasos Bakogiannis deekayhd Balázs Dura-Kovács sjjh</p>
<p>And all those of you that made previous releases possible</p>
<p>This man page was written by Alexandre Prokoudine &lt;alexandre.prokoudine@gmail.com&gt; and Richard Levitte &lt;richard@levittr.org&gt;. Additions were made by Tobias Ellinghaus &lt;me@houz.org&gt;.</p> <h2>HISTORY</h2>
<p>The project was started by Johannes Hanika in early 2009 to fill the gap (or, rather, a black hole) of a digital photography workflow tool on Linux.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p><b>Copyright (C)</b> 2009-2017 by Authors.</p>
<p><b>darktable</b> is free software; you can redistribute it and/or modify it under the terms of the GPL v3 or (at your option) any later version.</p>
