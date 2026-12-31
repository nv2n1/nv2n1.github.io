---

title: "recordmydesktop(1)"
name: "recordmydesktop"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recordmydesktop/"
description: "recordMyDesktop – record desktop sessions to an Ogg Theora video file with Vorbis audio"
---

<p>recordMyDesktop - record desktop sessions to an Ogg Theora video file with Vorbis audio</p> <h2>Synopsis</h2>
<p>recordmydesktop</p><p>recordmydesktop output-filename</p><p>recordmydesktop --rescue path-to-data</p><p>recordmydesktop {image-options|sound-options|encoding-options|miscellaneous-options| ... }</p><p>recordmydesktop {-h|--help}</p><p>recordmydesktop --version</p><p>recordmydesktop --print-config</p><h2>Description</h2>
<p><b>recordMyDesktop</b> produces a file (<i>out.ogv</i> by default) containing a video and audio recording of an X Window System session.</p>
<p>For a typical scenario, recording your session is as simple as</p>
<p>$ <b>recordmydesktop</b></p><p>which will produce a full-screen recording named <i>out.ogv</i> in the current working directory, while the command</p><p>$ <b>recordmydesktop ../foo</b></p><p>will save the recording in <i>foo.ogv</i> in the parent of the current working directory.</p><p>To end a recording, press <b>Control+C</b>. (This action sends a <b>SIGINT</b> to <b>recordMyDesktop</b>.)</p>
<p>To designate a region of the screen for recording you can type this:</p>
<p>$ <b>recordmydesktop -x</b> <i>x-pos</i> <b>-y</b> <i>y-pos</i> <b>--width</b> <i>w</i> <b>--height</b> <i>h</i> <b>-o foo.ogv</b></p><p>where <i>x-pos</i> and <i>y-pos</i> specify the offset in pixels from the upper-left corner of your screen and <i>w</i> and <i>h</i> the size of the region to be recorded, again in pixels. If the area extends beyond your current resolution, you will be notified appropriately and nothing will happen.</p><p><i>Note</i>: If <i>any</i> options are used, and you wish to use an output filename other than the default, you must specify it with the <b>-o</b> option.</p>
<p>Since version 0.3 of <b>recordMyDesktop</b>, encoding is done immediately after recording finishes. While this behavior saves a lot of CPU, you can revert to the old one by specifying the <b>--on-the-fly-encoding</b> option.</p>
<p>The default behavior of recording is to mark areas that have changed (as determined by the X Damage extension) and update the frame. This behavior can be changed through the option <b>--full-shots</b> to produce a more accurate result or capture windows that do not generate X events on change, such as windows with accelerated 3D context, but this will notably increase the workload.</p>
<p><b>recordMyDesktop</b> doesn't have a user interface in the conventional sense. After startup, it can be controlled only through the following signals:</p>
<dl> 
<dt><b>SIGUSR1</b></dt> 
<dd>causes the program to pause if it's currently recording, and vice-versa.</dd> 
<dt><b>SIGTERM</b></dt> 
 
<dt><b>SIGINT</b></dt> 
<dd>cause normal termination of the recording.</dd> 
<dt><b>SIGABRT</b></dt> 
<dd>terminates the program and removes the output file.</dd>
</dl>
<p>These signals can also be delivered to the application through the configuration of keyboard shortcuts. See <b>--pause-shortcut</b> and <b>--stop-shortcut</b> in the <b>Miscellaneous</b> subsection of the <b>Options</b> section below.</p>
<p>For further manipulation of the end result, consult the <b>Options</b> and <b>Notes</b> sections below.</p> <h2>Options</h2>
<p>If <i>and only if</i> no options are specified, <b>recordMyDesktop</b> accepts a single operand which it interprets as an output filename.</p>
<p><b>recordMyDesktop</b> accepts many command-line options. The following discussion groups them into families.</p> <h3>General</h3>
<dl> 
<dt><b>-h or --help</b></dt> 
<dd>Print a summary of usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit.</dd> 
<dt><b>--print-config</b></dt> 
<dd>Print information about options selected during compilation and exit. Currently indicates whether Jack capture is enabled and if ALSA or OSS is used; may report more information in the future.</dd>
</dl> <h3>Image</h3>
<dl> 
<dt><b>--windowid</b><i> wid</i></dt> 
<dd>Record the region of the screen corresponding to the X window <i>wid</i> at the time <b>recordMyDesktop</b> starts. Recording a window doesn't track the window itself, but instead the region that it covers; if the window is moved, <b>recordMyDesktop</b> does not follow it. If the window is obscured by another, the obscuring window's contents within the recording region are captured. An X client's window ID can be obtained with the <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1) program; see the <b>Notes</b> section below.</dd> 
<dt><b>--display</b><i> x-display</i></dt> 
<dd>Connect to the X Window System display at <i>x-display</i>. By default, the value of the <b>DISPLAY</b> environment variable are used to the determine the display.</dd> 
<dt><b>-x</b><i> x-offset</i></dt> 
<dd>Restrict the recording region to start at <i>x-offset</i> pixels from the left edge of the screen or the X window ID designated with <b>--windowid.</b> The default is 0.</dd> 
<dt><b>-y</b><i> y-offset</i></dt> 
<dd>Restrict the recording region to start at <i>y-offset</i> pixels from the top edge of the screen or the X window ID designated with <b>--windowid.</b> The default is 0.</dd> 
<dt><b>--width</b><i> w</i></dt> 
<dd>Restrict the recording region to <i>w</i> pixels in width. The default is the full width of the screen or the X window ID designated with <b>--windowid.</b></dd> 
<dt><b>--height</b><i> h</i></dt> 
<dd>Restrict the recording region to <i>h</i> pixels in height. The default is the full height of the screen or the X window ID designated with <b>--windowid.</b></dd> 
<dt><b>--dummy-cursor</b><i> color</i></dt> 
<dd>Draw a dummy cursor instead of the normal one. The given <i>color</i> must be a string, either “<b>black</b>” or “<b>white</b>”.</dd> 
<dt><b>--no-cursor</b></dt> 
<dd>Disable drawing of the cursor.</dd> 
<dt><b>--no-shared</b></dt> 
<dd>Do not use the <a href="https://www.x.org/releases/X11R7.7/doc/xextproto/shm.html">MIT shared memory extension (MIT-SHM)</a>. <i>Use of this option is not recommended.</i></dd> 
<dt><b>--full-shots</b></dt> 
<dd>Take a full screenshot at every frame. <i>Use of this option is not recommended.</i></dd> 
<dt><b>--follow-mouse</b></dt> 
<dd>When this option is enabled, the capture area follows the mouse cursor. This is meaningful only when the selected area is a subset of the full screen. This option implies <b>--full-shots</b>.</dd> 
<dt><b>--quick-subsampling</b></dt> 
<dd>Sub-sample chroma planes by discarding extra pixels.</dd> 
<dt><b>--fps</b><i> n</i></dt> 
<dd>Attempt to capture <i>n</i> frames per second, where <i>n</i> is positive and may be an integral or floating-point number. The achievable frame rate is limited by your system's hardware and workload. The default is 15.</dd>
</dl> <h3>Sound</h3>
<dl> 
<dt><b>--channels</b><i> n</i></dt> 
<dd>Record up to <i>n</i> channels, where <i>n</i> is a positive integer. The default is 2 (stereo).</dd> 
<dt><b>--freq</b><i> n</i></dt> 
<dd>Record at a sample rate of <i>n</i> hertz, where <i>n</i> is a positive integer. The default is 22050 (22.05 kHz).</dd> 
<dt><b>--buffer-size</b><i> n</i></dt> 
<dd>Buffer <i>n</i> bytes of sound data when using the ALSA or OSS sound systems, where <i>n</i> is a positive integer. The default is 4096 (4 kiB).</dd> 
<dt><b>--ring-buffer-size</b><i> n</i></dt> 
<dd>Set the size of the JACK ring buffer in seconds, where <i>n</i> is a positive floating-point number. The default is 3.0.</dd>
<dd>The total size of the buffer in bytes can be expressed as a C language expression: <pre>ring_buffer_size * sample_rate * number_of_ports
        * sizeof(jack_default_audio_sample_t),
    </pre> where sizeof(jack_default_audio_sample_t) is normally 4.</dd></dl>
<dl> 
<dt><b>--device</b><i> sound-device</i></dt> 
<dd>Capture audio from <i>sound-device</i>. The default is <i>default</i> or <i>/dev/dsp</i>, depending on whether ALSA or OSS is used, respectively.</dd> 
<dt><b>--use-jack</b><i> port ...</i></dt> 
<dd>Record audio from the specified list of space-separated JACK ports. When using this option, all other audio-related options (except <b>--no-sound</b>) are ignored.</dd> 
<dt><b>--no-sound</b></dt> 
<dd>Do not record sound.</dd>
</dl> <h3>Encoding</h3>
<dl> 
<dt><b>--on-the-fly-encoding</b></dt> 
<dd>Encode the audio/video data while recording. The default is to defer encoding until after recording is complete.</dd> 
<dt><b>--v_quality</b><i> n</i></dt> 
<dd>Set the desired video quality to <i>n</i>, an integer between 0 and 63 inclusive; higher is better. The default is 63. See the <b>Notes</b> section below.</dd> 
<dt><b>--v_bitrate</b><i> n</i></dt> 
<dd>Set the desired bit rate of the encoded video to <i>n</i> bits per second. The accepted range of <i>n</i> is between 0 and 200,000,000 inclusive; the default is 0. (The thousands separator is shown here for clarity; do not use it in the option argument.)</dd> 
<dt><b>--s_quality</b><i> n</i></dt> 
<dd>Set the desired audio quality to <i>n</i>, an integer between -1 and 10 inclusive; higher is better. The default is 10.</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>--rescue</b><i> path-to-data</i></dt> 
<dd>Encode cache data from a previous session into an Ogg Theora file. The filename will be the one that was chosen initially. Any other option specified with this one will be implicitly ignored and <b>recordMyDesktop</b> will exit after the end of the encoding. This option was added in <b>recordMyDesktop</b> 0.3.7 and it will not work with cache files produced from earlier versions. When using this option, note that <b>recordMyDesktop</b>'s cache is not safe with respect to data type sizes and endianness. To locate the cached data, see the <b>--workdir</b> option below.</dd> 
<dt><b>--no-wm-check</b></dt> 
<dd>When a 3D compositing window manager is detected, the program will function as if the <b>--full-shots</b> option had been specified. This option disables the check.</dd> 
<dt><b>--no-frame</b></dt> 
<dd>Normally, a frame is drawn around the recording region to assist the user to identify what does and doesn't get captured. When the <b>--follow-mouse</b> is given, this frame will also follow the pointer around. However, the frame might cause problems for drag-and-drop operations. If you do not wish this frame to appear, use this option.</dd> 
<dt><b>--pause-shortcut</b><i> mod</i><b>+</b><i>key</i></dt> 
<dd>Designate a key combination to toggle the pause state of the recording. <i>mod</i> can be any combination of the following modifier keys: Control, Shift, and Mod1 to Mod5. The modifiers can be separated by any character (<i>except a space</i>) or none at all. <i>key</i> can be any key defined in <i>/usr/include/X11/keysymdef.h</i>. Omit the XK_ prefixes to the key names found in that file. The list of modifiers must be separated from the key with a plus sign “+”. The default is <b>Control+Mod1+p</b>. (Mod1 usually corresponds to the left Alt key).</dd> 
<dt><b>--stop-shortcut</b><i> mod</i><b>+</b><i>key</i></dt> 
<dd>Designate a key combination to stop the recording. For details, see <b>--pause-shortcut</b> above. The default is <b>Control+Mod1+s</b>.</dd> 
<dt><b>--compress-cache</b></dt> 
<dd>Image data are cached with a light compression.</dd> 
<dt><b>--workdir</b><i> dir</i></dt> 
<dd><b>recordMyDesktop</b> creates a temporary directiory in <i>dir</i> to cache intermediate files. The default is read from the environment variable <b>TMPDIR</b> if set, otherwise <i>/tmp</i> is used.</dd> 
<dt><b>--delay</b><i> n[</i><b>H</b><i>|</i><b>h</b><i>|</i><b>M</b><i>|</i><b>m</b><i>]</i></dt> 
<dd>Wait <i>n</i> units of time (seconds, if not specified) before starting the recording, where <i>n</i> is a non-negative integral or floating-point value. An optional suffix of <b>H</b> or <b>h</b>, <b>M</b> or <b>m</b>; indicates time units of hours or minutes, respectively. The default is no delay.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>If the output filename already exists, delete it. The default is to refuse to overwrite, interpolating a numeric discriminator into the filename instead (see the <b>Files</b> section below).</dd> 
<dt><b>-o</b><i> filename</i></dt> 
<dd>Write the encoded video to <i>filename</i>. The default is <i>out.ogv</i>.</dd>
</dl> <h2>Exit Status</h2>
<p>An exit status of 0 means success per the usual Unix conventions.</p>
<p>A non-zero exit status means that an error occurred; these are accompanied by diagnostic messages to the standard error. Furthermore, several exceptional conditions are distinguished by exit status.</p>
<dl> 
<dt>1</dt> 
<dd>Argument parsing failed or argument input was nonsensical.</dd> 
<dt>2</dt> 
<dd>Encoder initialization failed (Vorbis or Theora).</dd> 
<dt>3</dt> 
<dd>Could not open or configure sound device.</dd> 
<dt>4</dt> 
<dd>XDamage extension is not present.</dd> 
<dt>5</dt> 
<dd>MIT-SHM extension is not present.</dd> 
<dt>6</dt> 
<dd>XFixes extension is not present.</dd> 
<dt>7</dt> 
<dd><b><a href="/docs/linux/man/3-xinitthreads/">XInitThreads</a></b>(3) failed.</dd> 
<dt>8</dt> 
<dd>The <b>DISPLAY</b> environment variable is not set and no <b>--display</b> option was specified.</dd> 
<dt>9</dt> 
<dd>Could not connect to the X server.</dd> 
<dt>10</dt> 
<dd>The color depth of the root window is not 32, 24, or 16 bits per pixel.</dd> 
<dt>11</dt> 
<dd>The recording window specification was invalid.</dd> 
<dt>12</dt> 
<dd>Could not attach shared memory to process.</dd> 
<dt>13</dt> 
<dd>Could not open file for writing.</dd>
</dl> <h2>Environment</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>specifies the X server to connect to. For typical use cases, this variable is already set correctly in the environment and corresponds to the X display the user is already interacting with (in other words, <b>recordMyDesktop</b> “does the right thing”). See section <b>Display Names</b> in <b><a href="/docs/linux/man/7-x/">X</a></b>(7) for more information.</dd>
</dl> <h2>Files</h2>
<p><b>recordMyDesktop</b> adds the suffix <i>.ogv</i> to any output filename that does not already possess one (in any letter case).</p>
<p>If you try to save to a filename that already exists, a numeric discriminator of the form <i>-n</i> is interpolated into the filename before the <i>.ogv</i> suffix. The number <i>n</i> starts at 1 and is incremented if the filename with that discriminator exists already.</p>
<p>For example, when not specifying a name, if <i>out.ogv</i> exists, the new file will be <i>out-1.ogv</i>, and if that exists too, <i>out-2.ogv</i> is used, and so on <i>ad infinitum</i> (not really, more like <i>ad unsigned short</i>).</p> <h2>Notes</h2> <h3>Recoding using an X window ID</h3>
<p>When using the <b>--windowid</b> option, read carefully its description in the <b>Options</b> section above, as well as those of the <b>-x</b>, <b>-y</b>, <b>--width</b>, and <b>--height</b> options.</p>
<p>An easy way to find out the ID of a window is by using the <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1) program. Running a command like</p>
<p>$ <b>xwininfo | awk '/Window id:/ {print $4}'</b></p><p>will report only the window ID, which will be a hexadecimal integer in C literal format, like “0x4800005”. More conveniently, you can put all that in the command that launches <b>recordMyDesktop</b> like this:</p><p>$ <b>recordmydesktop --windowid $(xwininfo | awk '/Window id:/ {print $4}')</b></p> <h3>Tuning the video quality</h3>
<p>The lower the quality you select on a video recording (by using the <b>--v_quality</b> option), the more CPU performance you will require. So if you are also using the <b>--on-the-fly-encoding</b> option, it's better to start with default values and manipulate the end result with another program. An excellent converter is the <b><a href="/docs/linux/man/1-vlc/">vlc</a></b>(1) media player, which can perform a variety of transcoding operations, using either a graphical interface or the command line. <b>vlc</b> is a complex piece of software; you should consult its documentation before using it. An example follows which will resize a recording named <i>out.ogv</i> to 512×384.</p>
<p>$ <b>vlc -I dummy out.ogv vlc:quit --sout &quot;#transcode{ vcodec = theo, width = 512, height = 384 }:duplicate{ dst = std{ access = file, mux=ogg, dst = \&quot;out_512x384.ogv\&quot; }}&quot;</b></p>
<p>If you wish to change the video quality you can append the option <b>--sout-theora-quality=</b><i>n,</i> with <i>n</i> in the range [1,10]; for example,</p>
<p>$ <b>vlc -I dummy out.ogv vlc:quit --sout &quot;#transcode{ vcodec = theo, width = 512, height = 384 }:duplicate{ dst = std{ access = file, mux=ogg, dst = \&quot;out_512x384.ogv\&quot; }}&quot; --sout-theora-quality=3</b></p><p>produces a file of a video quality 18 (in a range of 0–63), appropriate for web publishing.</p><p>Another option is <b><a href="/docs/linux/man/1-ffmpeg2theora/">ffmpeg2theora</a></b>(1), which—despite its name—is also a Theora-to-Theora converter. Changing the quality of a recordng with it can be as simple as:</p>
<p>$ <b>ffmpeg2theora infile.ogv -v 3 -a 4 -o outfile.ogv</b></p><p>It can even perform resizing on the geometry of the recording, or change the overall duration.</p><h2>Bugs</h2>
<ul> <li>Does not record 3D windows if <b>--full-shots</b> isn't specified.</li> <li>Saving 65536 files with the same name will result in unpredictable behavior, which might manifest as an endless loop or a segmentation fault.</li>
</ul> <h2>Authors</h2>
<p>John Varouhakis</p> <h2>See Also</h2>
<p><b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-ffmpeg2theora/">ffmpeg2theora</a></b>(1), <b><a href="/docs/linux/man/1-jack_lsp/">jack_lsp</a></b>(1), <b><a href="/docs/linux/man/1-vlc/">vlc</a></b>(1), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)</p>
