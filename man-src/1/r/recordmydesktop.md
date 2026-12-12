---

title: "recordmydesktop(1)"
name: "recordmydesktop"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recordmydesktop/"
description: "recordMyDesktop – record desktop sessions to an Ogg-Theora-Vorbis file."
---

<p> recordMyDesktop &#8211; record desktop sessions to an Ogg-Theora-Vorbis file. </p>
<h2>SYNOPSIS</h2>
<p> <code>recordmydesktop</code> [ <code>Options</code> ]^ <code>filename</code> </p>
<h2>DESCRIPTION</h2>
<p>&nbsp;&nbsp;recordMyDesktop produces a file(default out.ogv)&nbsp;that contains a video and audio recording<br/>
 of a linux desktop session. The default behavior of recording is to mark areas that have changed(through libxdamage)<br/>
 and update the frame. This behavior can be changed (option <code>--full-shots</code> ) to produce a more accurate result<br/>
 or capture windows that do not generate events on change(windows with accelerated 3d context)<br/>
 but this will notably increase the workload.<br/>
 recordMyDesktop doesn&#8217;t have a commandline interface.<br/>
 After startup, it can be controled only through the following signals: </p>
<p> <code>SIGUSR1</code> causes the program to pause if it&#8217;s currently recording, and vice-versa.<br/>
 <code>SIGTERM</code> causes normal termination of the recording.<br/>
 <code>SIGINT</code> also causes normal termination.<br/>
 <code>SIGABRT</code> terminates the program and removes the specified output file. </p>
<p> This signals can also be delivered on the application, with the use of shortcuts.<br/>
 See <code>--pause-shortcut</code> and <code>--stop-shortcut</code> , on the <code>Misc.</code> section of <code>Options</code> bellow. </p>
<p>&nbsp; </p>
<p>&nbsp; </p>
<p>&nbsp; A typical scenario of recording can be a command as simple as:<br/>
 <code>~$ recordmydesktop</code><br/>
 which will produce a fullscreen recording named out.ogv<br/>
 while a command like:<br/>
 <code>~$ recordmydesktop foo.ogv</code><br/>
 will write output to foo.ogv </p>
<p> Since version 0.3, encoding will happen right after the recording finishes.<br/>
 While this behavior saves a lot of CPU, you can revert to the old one by entering the &#8211;on-the-fly-encoding switch. </p>
<p> To specify a region for recording you can type this:<br/>
 <code>~$ recordmydesktop -x X_pos -y Y_pos --width WIDTH --height HEIGHT -o foo.ogv</code><br/>
 where X_pos and Y_pos specify the offset in pixels from the upper left<br/>
 corner of your screen and WIDTH and HEIGHT the size of the window to be recorded(again in pixels).<br/>
 If the area extends beyond your current resolution, you will be notified appropriately and nothing will happen.<br/>
 Notice also, that if any option is entered you have to specify the output file with the -o switch.<br/>
 If you try to save under a filename that already exists, the name will be post-fixed with a number (incremented if that name exists already) </p>
<p> <code>To normally end a recording you can press ctl-c.</code><br/>
 (which will send a <code>SIGINT</code> to the program). </p>
<p> For further manipulation of the end result look at the <code>OPTIONS</code> and <code>NOTES</code> sections. </p>
<h2>EXIT STATUS</h2>
<p> 0 is success<br/>
 Non-zero means an error occurred, which is printed in stderr. </p>
<p> The following error codes indicate the nature of the error:<br/>
 1 Error while parsing the arguments.<br/>
 2 Initializing the encoder failed(either vorbis or theora).<br/>
 3 Could not open/configure sound card.<br/>
 4 Xdamage extension not present.<br/>
 5 Shared memory extension not present.<br/>
 6 Xfixes extension not present.<br/>
 7 XInitThreads failed.<br/>
 8 No $DISPLAY environment variable and none specified as argument.<br/>
 9 Cannot connect to Xserver.<br/>
 10 Color depth is not 32, 24 or 16bpp.<br/>
 11 Improper window specification.<br/>
 12 Cannot attach shared memory to proccess.<br/>
 13 Cannot open file for writting.<br/>
 14 Cannot load the Jack library ( <code>UNUSED SINCE 0.3.8</code> ).<br/>
 15 Cannot create new client.<br/>
 16 Cannot activate client.<br/>
 17 Port registration/connection failure. </p>
<h2>OPTIONS</h2>
<p> <code>Generic Options:</code> </p>
<dl>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;-h or --help</code></dt>
<dd>
&nbsp;Print help summary and exit. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--version</code></dt>
<dd>
&nbsp;Print program version and exit. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--print-config</code></dt>
<dd>
&nbsp;Print info about options selected during compilation and exit.
</dd></dl>
<p> <code>Image Options:</code> </p>
<dl>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--windowid id_of_window</code></dt>
<dd>
&nbsp;id of window to be recorded. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--display DISPLAY</code></dt>
<dd>
&nbsp;Display to connect to. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;-x X</code></dt>
<dd>
&nbsp;Offset in x direction. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;-y Y</code></dt>
<dd>
&nbsp;Offset in y direction. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--width N</code></dt>
<dd>
&nbsp;Width of recorded window. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--height N</code></dt>
<dd>
&nbsp;Height of recorded window. </dd>
<dt><code><br/>
 </code></dt>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--dummy-cursor color</code></dt>
<dd>
&nbsp;Draw a dummy cursor, instead of the normal one.Value of color can be&nbsp;&quot;black&quot;&nbsp;or&nbsp;&quot;white&quot;. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--no-cursor</code></dt>
<dd>
&nbsp;Disable drawing of the cursor. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--no-shared</code></dt>
<dd>
&nbsp;Disable usage of MIT-shared memory extension <code>(Not Recommended).</code> </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--full-shots</code></dt>
<dd>
&nbsp;Take full screenshot at every frame(Not recomended!). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--follow-mouse</code></dt>
<dd>
&nbsp;When this option is enabled, the capture area follows the mouse cursor. This<br/>
&nbsp;is meaningfull only when the selected area is a subset of the full screen.<br/>
&nbsp;This option auto-enables &#8211;full-shots. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--quick-subsampling</code></dt>
<dd>
&nbsp;Do subsampling of the chroma planes by discarding extra pixels. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--fps N(number&gt;0.0)</code></dt>
<dd>
&nbsp;A positive number denoting desired framerate. </dd>
</dl>
<p> <code>Sound Options:</code> </p>
<dl>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--channels N(number&gt;0)</code></dt>
<dd>
&nbsp;A positive number denoting desired sound channels in recording. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--freq N(number&gt;0)</code></dt>
<dd>
&nbsp;A positive number denoting desired sound frequency. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--buffer-size N(number&gt;0)</code></dt>
<dd>
&nbsp;A positive number denoting the desired sound buffer size(in frames, when using ALSA or OSS). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--ring-buffer-size N(float number&gt;0)</code></dt>
<dd>
&nbsp;A float number denoting the desired ring buffer size&nbsp;(in seconds,when using JACK only).<br/>
&nbsp;The overall size of the buffer in bytes will be:<br/>
&nbsp;ring_buffer_size&nbsp;*&nbsp;samplerate&nbsp;*&nbsp;number_of_ports&nbsp;*&nbsp;sizeof(jack_default_audio_sample_t),<br/>
&nbsp;where sizeof(jack_default_audio_sample_t)&nbsp;is normally 4. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--device SOUND_DEVICE</code></dt>
<dd>
&nbsp;Sound device(default hw:0,0 or&nbsp;/dev/dsp, depending on whether ALSA or OSS is used). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--use-jack port1 port2&#8230; portn</code></dt>
<dd>
&nbsp;Record audio from the specified list of <code>space-separated</code> jack ports.<br/>
&nbsp;When using this option, all the rest audio related ones(except &#8211;no-sound)&nbsp;are not taken into account. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--no-sound</code></dt>
<dd>
&nbsp;Do not record sound.
</dd></dl>
<p> <code>Encoding Options:</code> </p>
<dl>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--on-the-fly-encoding</code></dt>
<dd>
&nbsp;Encode the audio-video data, while recording. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--v_quality n</code></dt>
<dd>
&nbsp;A number from 0 to 63 for desired encoded video quality(default 63). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--v_bitrate n</code></dt>
<dd>
&nbsp;A number from 45000 to 2000000 for desired encoded video bitrate(default 45000). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--s_quality n</code></dt>
<dd>
&nbsp;Desired audio quality(-1 to 10).
</dd></dl>
<p> <code>Misc Options:</code> </p>
<dl>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--rescue path_to_data&nbsp;&nbsp;&nbsp;</code></dt>
<dd>
&nbsp;Encode cache data from a previous session, into an Ogg/Theora+Vorbis<br/>
&nbsp;file. The filename will be the one that was chosen initially.<br/>
&nbsp;Any other option specified with this one will be implicitly ignored<br/>
&nbsp;and recordMyDesktop will exit after the end of the encoding.<br/>
&nbsp;This option was added in recordMyDesktop 0.3.7 and it will not<br/>
&nbsp;work with cache files produced from earlier versions.<br/>
&nbsp;When using this option, remember that recordMyDesktop&#8217;s cache is&nbsp;<br/>
&nbsp;not safe, in respect to type-sizes and endianness. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--print-config</code></dt>
<dd>
&nbsp;Print compilation time options. Currently prints whether Jack capture is<br/>
&nbsp;enabled and if ALSA or OSS is used&nbsp;(may contain more information<br/>
&nbsp;in the future). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--no-wm-check</code></dt>
<dd>
&nbsp;When a 3d compositing window manager is detected the program will function as if the<br/>
&nbsp;&#8211;full-shots option has been specified. This option disables that<br/>
&nbsp;behavior alltogether. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--no-frame</code></dt>
<dd>
&nbsp;Normally, around the recording area, there is drawn a frame to assist<br/>
&nbsp;the user in identifying what does and what doesn&#8217;t get captured.<br/>
&nbsp;This frame will also follow around the mouse, when &#8211;follow-mouse<br/>
&nbsp;is used. The frame might cause problems for drag and drop. If you do<br/>
&nbsp;not wish this frame to appear, use this option. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--pause-shortcut MOD+KEY</code></dt>
<dd>
&nbsp;Shortcut that will be used for pausing or unpausing the recording.<br/>
&nbsp;MOD can be any combination of the following modifier keys:<br/>
&nbsp;Control, Shift and Mod1 to Mod5. The modifiers can be separated&nbsp;<br/>
&nbsp;with any character( <code>except SPACE</code> ) or none at all. KEY can be any key defined in<br/>
&nbsp;/usr/include/X11/keysymdef.h without the XK_&nbsp;prefix.<br/>
&nbsp;The list of modifiers must be separated from the key with a plus(&#8216;+&#8217;)<br/>
&nbsp;sign.<br/>
&nbsp;Default is Control+Mod1+p&nbsp;(Mod1 usually corresponds to left Alt).<br/>
&nbsp; </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--stop-shortcut MOD+KEY</code></dt>
<dd>
&nbsp;Shortcut that will be used to stop the recording.<br/>
&nbsp;For more, see -pause-shortcut above.<br/>
&nbsp;Default is Control+Mod1+s.&nbsp; </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--compress-cache</code></dt>
<dd>
&nbsp;Image data are cached with a light compression. </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--workdir DIR</code></dt>
<dd>
&nbsp;Location where a temporary directory will be created to hold project files(default&nbsp;/var/tmp). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--delay n[H|h|M|m]</code></dt>
<dd>
&nbsp;Number of secs(default),minutes or hours before capture starts(number can be float). </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;--overwrite</code></dt>
<dd>
&nbsp;If there is already a file with the same name, delete it.<br/>
&nbsp;Default action is to add a number postfix to the new file.<br/>
&nbsp;For example when not specifying a name, if out.ogv exists,<br/>
&nbsp;the new file will be out-1.ogv and if that exists too, out-2.ogv<br/>
&nbsp;and so on&nbsp;(no ad-infinitum though, more like ad-short-integer&#8230;) </dd>
<dt><code><br/>
&nbsp;&nbsp;&nbsp;&nbsp;-o filename</code></dt>
<dd>
&nbsp;Name of recorded video(default out.ogv). </dd>
</dl>
<p> If no other option is specified, filename can be given without the -o switch. </p>
<h2>USAGE</h2>
<dl>
<dt><code>recordmydesktop [OPTIONS]^filename</code></dt>
</dl>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>DISPLAY</code></dt>
<dd>
 Display environment variable, specifying X server to connect to.
</dd></dl>
<h2>NOTES</h2>
<p>&nbsp;Recording a window using the &#8211;windowid option, doesn&#8217;t track the window itself, but the region that it covers.<br/>
 Also when using that option the -x,-y,&#8211;width and &#8211;height options are relative to the specified window area.<br/>
 An easy way to find out the id of a window, is by using the <code>xwininfo</code> program.<br/>
 Running a command like :<br/>
 <code>xwininfo | awk &#8216;/Window id:/ {print $4}&#8217;</code><br/>
 will give you only the id of the window(which should look like this: 0x4800005)<br/>
 More conviniently you can put all that in the command that launches recordMyDesktop like this:<br/>
 <code>~$recordmydesktop --windowid $(xwininfo | awk &#8216;/Window id:/ {print $4}&#8217;)</code> </p>
<p>&nbsp;Also, the lower quality you select on a video recording&nbsp;( <code>-v_quality</code> option), the highest CPU-power that you will need.<br/>
 So <code>if you are doing the encoding on the fly</code> ,it&#8217;s better to start with default values and manipulate the end-result with another program. </p>
<p> An excellent converter is the <code>vlc</code> media player, which can perform a variety of transcoding<br/>
 operations, either using the graphical interface, or the commandline for more flexibility.<br/>
 vlc is a complex piece of software, so you should consult it&#8217;s documentation, before<br/>
 using it. </p>
<p> An example follows, which will resize a recording named out.ogv to 512&#215;384:<br/>
 <code>vlc -I dummy out.ogv vlc:quit --sout &quot;#transcode{ vcodec = theo, width = 512, height = 384 }:duplicate{ dst = std{ access = file, mux=ogg, dst = \&quot;out_512x384.ogv\&quot; }}&quot;</code> </p>
<p> If you wish to change the video quality you can append the <code>--sout-theora-quality=n,</code> with <code>n</code> in the range <code>[1,10]</code> e.g:<br/>
 <code>vlc -I dummy out.ogv vlc:quit --sout &quot;#transcode{ vcodec = theo, width = 512, height = 384 }:duplicate{ dst = std{ access = file, mux=ogg, dst = \&quot;out_512x384.ogv\&quot; }}&quot; --sout-theora-quality=3</code><br/>
 which will give a file of a video quality 18 (in a range of 0-63), thus appropriate for web-publishing. </p>
<p> Another option is <code>ffmpeg2theora</code> , which despite its name is also a theora to theora converter.<br/>
 Changing the quality of a recordng with it, can be as simple as :<br/>
 <code>ffmpeg2theora infile.ogv -v 3 -a 4 -o outfile.ogv</code><br/>
 It can even perform resizing on the size of the recording, or change the overall duration. </p>
<h2>BUGS</h2>
<p> Does not record 3d windows, if &#8211;full-shots isn&#8217;t specified.<br/>
 Saving 65536 files with the same name, will result in upredictable behavior,<br/>
 which might manifest as an endless loop, or a segmentation fault. </p>
<h2>AUTHORS</h2>
<p> John Varouhakis(johnvarouhakis [at] gmail.com) </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-xwininfo/">xwininfo</a>(1)</code><br/>
 <code><a href="/docs/linux/man/1-vlc/">vlc</a>(1)</code><br/>
 <code><a href="/docs/linux/man/1-ffmpeg2theora/">ffmpeg2theora</a>(1)</code><br/>
 <code><a href="/docs/linux/man/1-jack_lsp/">jack_lsp</a>(1)</code> </p>
