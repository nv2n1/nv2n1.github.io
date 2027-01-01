---

title: "fswebcam(1)"
name: "fswebcam"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fswebcam/"
description: "fswebcam – Small and simple webcam for *nix."
---

<p>fswebcam – Small and simple webcam for *nix.</p> <h2>SYNOPSIS</h2>
<pre><code>fswebcam [&lt;options&gt;] &lt;filename&gt; [[&lt;options&gt;] &lt;filename&gt; ... ]</code></pre><h2>DESCRIPTION</h2>
<p>fswebcam is a small and simple webcam app for *nix. It can capture images from a number of different sources and perform simple manipulation on the captured image. The image can be saved as one or more PNG, JPEG or WEBP files.</p>
<p>The image can be sent to stdio using the filename &quot;-&quot;. The output filename is formatted by <b>strftime</b>.</p>
 <h2>CONFIGURATION</h2> <h3>Configuration File</h3>
<dl> 
<dt>Config files use the long version of options without the &quot;--&quot; prefix. Comments start with a # symbol at the beginning of the line.</dt> 

</dl> <h3>General Options</h3>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show a usage summary.  </dd> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>Load options from a file. You can load more than one config file, and can mix them with command-line arguments. <p>Note: This option can not be used from within a configuration file.</p>  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Hides all messages except errors.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print extra information during the capture process.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.  </dd> 
<dt><b>-l</b>, <b>--loop</b> <i>&lt;frequency&gt;</i></dt> 
<dd>Continually capture images. The time between images is specified in seconds.</dd>
<dd>Default behaviour is to capture a single image and exit.</dd> 
 
<dd><i>Note</i>: The time to capture the next image is calculated relative to the epoch, so an image will not be captured immediately when the program is first started.  </dd></dl>
<dl> 
<dt><b>--offset</b> <i>&lt;seconds&gt;</i></dt> 
<dd>Sets the offset to use when calculating when the next image is due in loop mode. Value can be positive or negative.  </dd> 
<dt><b>--count</b> <i>&lt;number&gt;</i></dt> 
<dd>Sets the number of times to capture an image in loop mode before exiting.</dd>
<dd>Default is 0, loop forever.  </dd></dl>
<dl> 
<dt><b>-b</b>, <b>--background</b></dt> 
<dd>Run in the background. In this mode <i>stdout</i> and console logging are unavailable.  </dd> 
<dt><b>--pid</b> <i>&lt;filename&gt;</i></dt> 
<dd>Saves the PID of the background process to the specified file. Ignored when not using background mode.  </dd> 
<dt><b>-L</b>, <b>--log</b> <i>[file/syslog:]&lt;filename&gt;</i></dt> 
<dd>Redirect log messages to a file or syslog. For example</dd>
<dd>--log output.log <br/> --log file:output.log <br/> --log syslog  </dd></dl>
<dl> 
<dt><b>--gmt</b></dt> 
<dd>Use GMT instead of the local timezone when formatting text with <b>strftime</b>.  </dd>
</dl> <h3>Capture Options</h3>
<dl> 
<dt><b>-d</b>, <b>--device</b> <i>[&lt;prefix&gt;:]&lt;device name&gt;</i></dt> 
<dd>Set the source or device to use. The source module is selected automatically unless specified in the prefix.</dd>
<dd>Default is <i>/dev/video0</i>.</dd> 
 
<dd>Available source modules, in order of preference:</dd> 
 
<dd>V4L2 - Capture images from a V4L2 compatible video device. <br/> V4L1 - Capture images from a V4L1 compatible video device. <br/> FILE - Capture an image from a JPEG or PNG image file. <br/> RAW - Reads images straight from a device or file. <br/> TEST - Draws colour bars.  </dd></dl>
<dl> 
<dt><b>-i</b>, <b>--input</b> <i>&lt;input number or name&gt;</i></dt> 
<dd>Set the input to use. You may select an input by either it's number or name.</dd>
<dd>Default is &quot;0&quot;.  </dd></dl>
<dl> 
<dt><b>--list-inputs</b></dt> 
<dd>List available inputs for the selected source or device.</dd>
<dd>fswebcam -d v4l2:/dev/video1 --list-inputs  </dd></dl>
<dl> 
<dt><b>-t</b>, <b>--tuner</b> <i>&lt;tuner number&gt;</i></dt> 
<dd>Set the tuner to use.  </dd> 
<dt><b>-f</b>, <b>--frequency</b> <i>&lt;frequency&gt;</i></dt> 
<dd>Set the frequency of the selected input or tuner. The value may be read as KHz or MHz depending on the input or tuner.  </dd> 
<dt><b>-p</b>, <b>--palette</b> <i>&lt;name&gt;</i></dt> 
<dd>Try to use the specified image format when capturing the image.</dd>
<dd>Default is to select one automatically.</dd> 
 
<dd>Supported formats:</dd> 
 
<dd>PNG <br/> JPEG <br/> MJPEG <br/> S561 <br/> RGB32 <br/> RGB24 <br/> BGR32 <br/> BGR24 <br/> YUYV <br/> UYVY <br/> YUV420P <br/> BAYER <br/> SBGGR8 <br/> SRGGB8 <br/> SGBRG8 <br/> SGRBG8 <br/> RGB565 <br/> RGB555 <br/> Y16 <br/> GREY  </dd></dl>
<dl> 
<dt><b>-r</b>, <b>--resolution</b> <i>&lt;dimensions&gt;</i></dt> 
<dd>Set the image resolution of the source or device. The actual resolution used may differ if the source or device cannot capture at the specified resolution.</dd>
<dd>Default is &quot;384x288&quot;.  </dd></dl>
<dl> 
<dt><b>--fps</b> <i>&lt;frames per second&gt;</i></dt> 
<dd>Sets the frame rate of the capture device. This currently only works with certain V4L2 devices.</dd>
<dd>Default is &quot;0&quot;, let the device decide.  </dd></dl>
<dl> 
<dt><b>-F</b>, <b>--frames</b> <i>&lt;number&gt;</i></dt> 
<dd>Set the number of frames to capture. More frames mean less noise in the final image, however capture times will be longer and moving objects may appear blurred.</dd>
<dd>Default is &quot;1&quot;.  </dd></dl>
<dl> 
<dt><b>-S</b>, <b>--skip</b> <i>&lt;number&gt;</i></dt> 
<dd>Set the number of frames to skip. These frames will be captured but won't be use. Use this option if your camera sends some bad or corrupt frames when it first starts capturing.</dd>
<dd>Default is &quot;0&quot;.  </dd></dl>
<dl> 
<dt><b>-D</b>, <b>--delay</b> <i>&lt;delay&gt;</i></dt> 
<dd>Inserts a delay after the source or device has been opened and initialised, and before the capture begins. Some devices need this delay to let the image settle after a setting has changed. The delay time is specified in seconds.  </dd> 
<dt><b>-T</b>, <b>--timeout</b> <i>&lt;seconds&gt;</i></dt> 
<dd>Adjusts the timeout period in seconds for frame capture. This should be increased for exposures longer than 10 seconds.</dd>
<dd>Default is &quot;10&quot;.  </dd></dl>
<dl> 
<dt><b>-R</b>, <b>--read</b></dt> 
<dd>Use read() to capture images. This can be slower but more stable with some devices.</dd>
<dd>Default is to use mmap(), falling back on read() if mmap() is unavailable.  </dd></dl>
<dl> 
<dt><b>-s</b>, <b>--set</b> <i>&lt;name=value&gt;</i><i></i></dt> 
<dd>Set a control. These are used by the source modules to control image or device parameters. Numeric values can be expressed as a percentage of there maximum range or a literal value, for example:</dd>
<dd>--set brightness=50% --set framerate=5</dd> 
 
<dd>Non-numeric controls are also supported:</dd> 
 
<dd>--set lights=on</dd> 
 
<dd>V4L2 features a type of control called a 'button'. These controls do not take any value, but trigger an action. For example:</dd> 
 
<dd>--set &quot;Restore Factory Settings&quot;</dd> 
 
<dd>Control names and values are not case sensitive.</dd> 
 
<dd><i>Note</i>: Available controls will vary depending in the source module and devices used. For more information see the <b>--list-controls</b> option.  </dd></dl>
<dl> 
<dt><b>--list-controls</b></dt> 
<dd>List available controls and their current values for the selected source module and device. For example:</dd>
<dd>fswebcam -d v4l2:/dev/video2 --list-controls  </dd></dl> <h3>Output Options</h3>
<dl> 
<dt>These options are performed in the order they appear on the command line, only effecting images output later on the command line. For example:</dt> 

<dd>fswebcam -r 640x480 output1.jpeg --scale 320x240 output2.jpeg</dd> 
 
<dd>Will create two images, &quot;output1.jpeg&quot; containing a full resolution copy of the captured image and &quot;output2.jpeg&quot; containing the same captured image but scaled to half the size.  </dd></dl>
<dl> 
<dt><b>--no-banner</b></dt> 
<dd>Disable the banner.  </dd> 
<dt><b>--top-banner</b></dt> 
<dd>Position the banner at the top of the image.  </dd> 
<dt><b>--bottom-banner</b></dt> 
<dd>Position the banner at the bottom of the image.</dd>
<dd>This is the default.  </dd></dl>
<dl> 
<dt><b>--banner-colour</b> <i>&lt;#AARRGGBB&gt;</i></dt> 
<dd>Set the colour of the banner. Uses the web-style hexadecimal format (#RRGGBB) to describe the colour, and can support an alpha channel (#AARRGGBB). Examples:</dd>
<dd>&quot;#FF0000&quot; is pure red. <br/> &quot;#80000000&quot; is semi-transparent black. <br/> &quot;#FF000000&quot; is invisible (alpha channel is at maximum). <br/> Default is &quot;#40263A93&quot;.  </dd></dl>
<dl> 
<dt><b>--line-colour</b> <i>&lt;#AARRGGBB&gt;</i></dt> 
<dd>Set the colour of the divider line. See <b>--banner-colour</b> for more information.</dd>
<dd>Default is &quot;#00FF0000&quot;.  </dd></dl>
<dl> 
<dt><b>--text-colour</b> <i>&lt;#AARRGGBB&gt;</i></dt> 
<dd>Set the colour of the text. See <b>--banner-colour</b> for more information.</dd>
<dd>Default is &quot;#00FFFFFF&quot;.  </dd></dl>
<dl> 
<dt><b>--font</b> <i>&lt;[file or font name]:[font size]&gt;</i></dt> 
<dd>Set the font used in the banner. If no path is specified the path in the GDFONTPATH environment variable is searched for the font. Fontconfig names may also be used if the GD library has support.</dd>
<dd>If no font size is specified the default of &quot;10&quot; will be used.</dd> 
 
<dd>Default is &quot;sans:10&quot;.  </dd></dl>
<dl> 
<dt><b>--no-shadow</b></dt> 
<dd>Disable the text shadow.  </dd> 
<dt><b>--shadow</b></dt> 
<dd>Enable the text shadow.</dd>
<dd>This is the default behaviour.  </dd></dl>
<dl> 
<dt><b>--title</b> <i>&lt;text&gt;</i></dt> 
<dd>Set the main text, located in the top left of the banner.  </dd> 
<dt><b>--no-title</b></dt> 
<dd>Clear the main text.  </dd> 
<dt><b>--subtitle</b> <i>&lt;text&gt;</i></dt> 
<dd>Set the sub-title text, located in the bottom left of the banner.  </dd> 
<dt><b>--no-subtitle</b></dt> 
<dd>Clear the sub-title text.  </dd> 
<dt><b>--timestamp</b> <i>&lt;text&gt;</i></dt> 
<dd>Set the timestamp text, located in the top right of the banner. This string is formatted by <b>strftime</b>.</dd>
<dd>Default is &quot;%Y-%m-%d %H:%M (%Z)&quot;.  </dd></dl>
<dl> 
<dt><b>--no-timestamp</b></dt> 
<dd>Clear the timestamp text.  </dd> 
<dt><b>--info</b> <i>&lt;text&gt;</i></dt> 
<dd>Set the info text, located in the bottom right of the banner.  </dd> 
<dt><b>--no-info</b></dt> 
<dd>Clear the info text.  </dd> 
<dt><b>--underlay</b> <i>&lt;filename&gt;</i></dt> 
<dd>Load a PNG image and overlay it on the image, below the banner. The image is aligned to the top left.</dd>
<dd><i>Note</i>: The underlay is only applied when saving an image and is not modified by any of the image options or effects.  </dd></dl>
<dl> 
<dt><b>--no-underlay</b></dt> 
<dd>Clear the underlay image.  </dd> 
<dt><b>--overlay</b> <i>&lt;filename&gt;</i></dt> 
<dd>Load a PNG image and overlay on the image, above the banner. The image is aligned to the top left.</dd>
<dd><i>Note</i>: The overlay is only applied when saving an image and is not modified by any of the image options or effects.  </dd></dl>
<dl> 
<dt><b>--no-overlay</b></dt> 
<dd>Remove the overlay image.  </dd> 
<dt><b>--jpeg</b> <i>&lt;factor&gt;</i></dt> 
<dd>Set JPEG as the output image format. The compression factor is a value between 0 and 95, or -1 for automatic.</dd>
<dd>This is the default format, with a factor of &quot;-1&quot;.  </dd></dl>
<dl> 
<dt><b>--png</b> <i>&lt;factor&gt;</i></dt> 
<dd>Set PNG as the output image format. The compression factor can be a value between 0 and 9, or -1 for automatic.  </dd> 
<dt><b>--webp</b> <i>&lt;factor&gt;</i></dt> 
<dd>Set WEBP as the output image format. The compression factor is a value between 0 and 100, or -1 for automatic.</dd>
<dd>Requires WEBP support in libgd.  </dd></dl>
<dl> 
<dt><b>--save</b> <i>&lt;filename&gt;</i></dt> 
<dd>Saves the image to the specified filename. <p>Note: This isn't necessary on the command-line where a filename alone is enough to save an image.</p>  </dd> 
<dt><b>--revert</b></dt> 
<dd>Revert to the original captured image and resolution. This undoes all previous effects on the image. <p>Note: This only reverts the image itself, and not options such as font, colours and overlay.</p>  </dd> 
<dt><b>--flip</b> <i>&lt;direction[,direction]&gt;</i><i></i></dt> 
<dd>Flips the image. Direction can be (h)orizontal or (v)ertical. Example:</dd>
<dd>--flip h Flips the image horizontally. <br/> --flip h,v Flips the image both horizontally and vertically.  </dd></dl>
<dl> 
<dt><b>--crop</b> <i>&lt;dimensions[,offset]&gt;</i></dt> 
<dd>Crop the image. With no offset the cropped area will be the center of the image. Example:</dd>
<dd>--crop 320x240 Crops the center 320x240 area of the image. <br/> --crop 10x10,0x0 Crops the 10x10 area at the top left corner of the image.  </dd></dl>
<dl> 
<dt><b>--scale</b> &lt;dimensions&gt;</dt> 
<dd>Scale the image.</dd>
<dd>Example: &quot;--scale 640x480&quot; scales the image up or down to 640x480.</dd> 
 
<dd><i>Note:</i> The aspect ratio of the image is not maintained.  </dd></dl>
<dl> 
<dt><b>--rotate</b> <i>&lt;angle&gt;</i></dt> 
<dd>Rotate the image in right angles (90, 180 and 270 degrees).</dd>
<dd><i>Note:</i> Rotating the image 90 or 270 degrees will swap the dimensions.  </dd></dl>
<dl> 
<dt><b>--deinterlace</b></dt> 
<dd>Apply a simple deinterlacer to the image.  </dd> 
<dt><b>--invert</b></dt> 
<dd>Invert all the colours in the image, creating a negative.  </dd> 
<dt><b>--greyscale</b></dt> 
<dd>Remove all colour from the image.  </dd> 
<dt><b>--swapchannels</b> &lt;c1c2&gt;</dt> 
<dd>Swap colour channels c1 and c2. Valid channels are R, G and B -- for Red, Green and Blue channels respectively. <p>Example: &quot;--swapchannels RB&quot; will swap the red and blue channels.</p>  </dd> 
<dt><b>--exec</b> &lt;command&gt;</dt> 
<dd>Executes the specified command and waits for it to complete before continuing. The command line is formatted by <b>strftime</b>.  </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>This causes fswebcam to reload it's configuration.  </dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Causes fswebcam to capture an image immediately without waiting on the timer in loop mode.  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>The spacing between letters may be incorrect. This is an issue with the GD library.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to &lt;phil@sanslogic.co.uk&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b></b> <b><a href="/docs/linux/man/1-ncftpput/">ncftpput</a>(1), <a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> <b></b></p>
 <h2>AUTHOR</h2>
<p>Written by Philip Heron &lt;phil@sanslogic.co.uk&gt;.</p>
