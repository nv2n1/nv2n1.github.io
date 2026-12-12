---

title: "gphoto2(1)"
name: "gphoto2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gphoto2/"
description: "gphoto2 – command-line gphoto2 client"
---

<p> gphoto2 &#8211; command-line gphoto2 client </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gphoto2</code> [&#8211;debug] [&#8211;debug-logfile&nbsp;<i>FILENAME</i>] [[-q] | [&#8211;quiet]] [[-v] | [&#8211;verbose]] [[-h] | [&#8211;help]]</dt>
<dd> [&#8211;hook-script&nbsp;<i>FILENAME</i>]</dd>
<dd> [&#8211;list-cameras] [&#8211;list-ports] [&#8211;stdout] [&#8211;stdout-size]</dd>
<dd> [&#8211;auto-detect] [&#8211;port&nbsp;<i>PATH</i>] [&#8211;speed&nbsp;<i>SPEED</i>] [&#8211;camera&nbsp;<i>MODEL</i>]</dd>
<dd> [&#8211;filename&nbsp;<i>FILENAME</i>]</dd>
<dd> [&#8211;usbid&nbsp;<i>USBIDS</i>]</dd>
<dd> [[-a] | [&#8211;abilities]]</dd>
<dd> [[&#8211;folder&nbsp;<i>FOLDER</i>] | [-f&nbsp;<i>FOLDER</i>]] [[[-R] | [&#8211;recurse]] | [&#8211;no-recurse]]</dd>
<dd> [[-l] | [&#8211;list-folders]]</dd>
<dd> [[-L] | [&#8211;list-files]] [[-m&nbsp;<i>NAME</i>] | [&#8211;mkdir&nbsp;<i>NAME</i>]]</dd>
<dd> [[-r&nbsp;<i>NAME</i>] | [&#8211;rmdir&nbsp;<i>NAME</i>]] [[-n] | [&#8211;num-files]]</dd>
<dd> [[-p&nbsp;<i>RANGE</i>] | [&#8211;get-file&nbsp;<i>RANGE</i>]] [[-P] | [&#8211;get-all-files]]</dd>
<dd> [[-t&nbsp;<i>RANGE</i>] | [&#8211;get-thumbnail&nbsp;<i>RANGE</i>]]</dd>
<dd> [[-T] | [&#8211;get-all-thumbnails]]</dd>
<dd> [&#8211;get-raw-data&nbsp;<i>RANGE</i>] [&#8211;get-all-raw-data]</dd>
<dd> [&#8211;get-audio-data&nbsp;<i>RANGE</i>] [&#8211;get-all-audio-data]</dd>
<dd> [&#8211;force-overwrite]</dd>
<dd> [&#8211;new]</dd>
<dd> [[-d&nbsp;<i>RANGE</i>] | [&#8211;delete-file&nbsp;<i>RANGE</i>]] [[-D] | [&#8211;delete-all-files]]</dd>
<dd> [[-u&nbsp;<i>FILENAME</i>] | [&#8211;upload-file&nbsp;<i>FILENAME</i>]] [&#8211;config]</dd>
<dd> [&#8211;list-config]</dd>
<dd> [&#8211;get-config&nbsp;<i>CONFIGENTRY</i>] [&#8211;set-config&nbsp;<i>CONFIGENTRY=CONFIGVALUE</i>] [&#8211;set-config-index&nbsp;<i>CONFIGENTRY=CONFIGINDEX</i>] [&#8211;set-config-value&nbsp;<i>CONFIGENTRY=CONFIGVALUE</i>]</dd>
<dd> [&#8211;capture-preview]</dd>
<dd> [[-F&nbsp;<i>COUNT</i>] | [&#8211;frames&nbsp;<i>COUNT</i>]] [[-I&nbsp;<i>SECONDS</i>] | [&#8211;interval&nbsp;<i>SECONDS</i>]]</dd>
<dd> [&#8211;reset-interval]</dd>
<dd> [&#8211;capture-image] [&#8211;capture-movie] [&#8211;capture-sound]</dd>
<dd> [&#8211;capture-tethered&nbsp;<i>SECONDS or COUNT</i>]</dd>
<dd> [&#8211;wait-event&nbsp;<i>SECONDS or COUNT</i>] [&#8211;wait-event-and-download&nbsp;<i>SECONDS or COUNT</i>]</dd>
<dd> [&#8211;show-info&nbsp;<i>RANGE</i>]</dd>
<dd> [&#8211;show-exif&nbsp;<i>RANGE</i>]</dd>
<dd> [&#8211;storage-info] [&#8211;summary] [&#8211;manual] [&#8211;about] [&#8211;shell]</dd></dl>
<h2>DESCRIPTION</h2>
<dd><a href="/docs/linux/man/3-libgphoto2/">libgphoto2</a>(3) is a cross-platform digital camera library, and <a href="/docs/linux/man/1-gphoto2/">gphoto2</a>(1) is a command-line client for it. </dd>
<p> Where an option takes a <i>RANGE</i> of files, thumbnails, or other data, they are numbered beginning at 1. A range is a comma-separated list of numbers or spans (lq<i>first</i>&#8211;<i>last</i>rq). Ranges are XOR (exclusive or), so that lq1-5,3,7rq is equivalent to lq1,2,4,5,7rq. </p>
<p> <code>--debug</code></p>
<dl>
<dd> Turn on debugging output. Debugging output is written to stderr by default, or to the filename given to the <code>--debug-logfile</code> option.</dd></dl>
<p> <code>--debug-logfile</code> <i>FILENAME</i> (since 2.3.0)</p>
<dl>
<dd> The logfile to write the debugging info to, if <code>--debug</code> is given.</dd></dl>
<p> <code>--hook-script</code> <i>FILENAME</i> (new after 2.3.0)</p>
<dl>
<dd> Execute the hook script <i>FILENAME</i> every time a certain event happens within <code>gphoto2</code>. The hook script reads the environment variable <code>ACTION</code>. It must ignore <code>ACTION</code> values unknown to it. </dd>
<p> <code>ACTION</code>=init</p>
<dl>
<dd>
<p> <code>gphoto2</code> has just been initialized. If the hook script returns with a non-zero exit code now, <code>gphoto2</code> will abort.</dd></dl>
<p> <code>ACTION</code>=start</p>
<dl>
<dd>
<p> <code>gphoto2</code> has just finished parsing the command line and is about to start executing the commands given on the command line.</dd></dl>
<p> <code>ACTION</code>=download</p>
<dl>
<dd>
<p> <code>gphoto2</code> has just downloaded a file to the computer, storing it in the file indicated by the environment variable <code>ARGUMENT</code>.</dd></dl>
<p> <code>ACTION</code>=stop</p>
<dl>
<dd>
<p> <code>gphoto2</code> is about to finish. Do your final cleanups here.</dd></dl>
<p> All other environment variables are passed to the hook script unchanged. You can make use of that to pass data to the hook script. </p>
<p> Hook script may be specified in the <i>~/.gphoto/settings</i> file as <code>gphoto2=hook-script=</code><i>filename</i>.</dl>
<p> <code>-q</code>, <code>--quiet</code></p>
<dl>
<dd> Quiet output (default=verbose).</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Display version and exit.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Display a short usage message.</dd></dl>
<p> <code>--list-cameras</code></p>
<dl>
<dd> List supported camera models.</dd></dl>
<p> <code>--list-ports</code></p>
<dl>
<dd> List supported port devices.</dd></dl>
<p> <code>--stdout</code></p>
<dl>
<dd> Send file to stdout.</dd></dl>
<p> <code>--stdout-size</code></p>
<dl>
<dd> Print filesize before data.</dd></dl>
<p> <code>--auto-detect</code></p>
<dl>
<dd> List auto-detected cameras and the ports to which they are connected.</dd></dl>
<p> <code>--port</code> <i>PATH</i></p>
<dl>
<dd> Specify port device. The <code>--list-ports</code> prints a list of valid, usable ports. In case of multiple USB cameras, the <code>--auto-detect</code> shows you the specific port each camera is connected to.</dd></dl>
<p> <code>--speed</code> <i>SPEED</i></p>
<dl>
<dd> Specify serial transfer speed.</dd></dl>
<p> <code>--camera</code> <i>MODEL</i></p>
<dl>
<dd> Specify camera model. The <code>--list-cameras</code> option prints a list of all explicitly supported cameras. </dd>
<p> Most model names contain spaces: remember to enclose the name in quotes so that the shell knows it is one parameter. For example: <code>--camera</code><code> &quot;Kodak DC240&quot;</code>. </p>
<p> Note that if you specify <code>--camera</code>, you must also specify <code>--port</code>. Otherwise the <code>--camera</code> option will be silently ignored.</dl>
<p> <code>--filename</code> <i>FILENAME</i></p>
<dl>
<dd> When downloading files from the camera, specify the file name or file name pattern to use when storing the downloaded file on the local disk. When uploading a file to the camera, specify the filename to store the uploaded file as on the camera. </dd>
<p> The <code>--filename</code> option accepts %a, %A, %b, %B, %d, %H, %k, %I, %l, %j, %m, %M, %S, %y, %%, (see <a href="/docs/linux/man/1-date/">date</a>(1)) and, in addition, %n for the number, %C for the filename suffix, %f for the filename without suffix, %: for the complete filename in lowercase. </p>
<p> Note that %: is still in alpha stage, and the actual character or syntax may still be changed. E.g. it might be possible to use %#f and %#C for lower case versions, and %^f and %^C for upper case versions. </p>
<p> %n is the only conversion specifier to accept a padding character and width: %03n will pad with zeros to width 3 (e.g. print the number 7 as lq007rq). Leaving out the padding character (e.g. %3n) will use an implementation specific default padding character which may or may not be suitable for use in file names. </p>
<p> Default value for this option can be specified in the <i>~/.gphoto/settings</i> file as <code>gphoto2=filename=value</code>.</dl>
<p> <code>--usbid</code> <i>USBIDS</i></p>
<dl>
<dd> (Expert only) Override USB IDs. <i> </i><i>USBIDS</i>must be of the form <i> </i><i>DetectedVendorID</i><i>:</i><i>DetectedProductID</i><i>=</i><i>TreatAsVendorID</i><i>:</i><i>TreatAsProductID</i> to treat any USB device detected as <i>DetectedVendorID</i><i>:</i><i>DetectedProductID</i> as <i>TreatAsVendorID</i><i>:</i><i>TreatAsProductID</i> instead. All the VendorIDs and ProductIDs should be hexadecimal numbers beginning in C notation, i.e. beginning with &#8216;0x&#8217;. </dd>
<p> Example: <code>--usbid </code><i>0x4a9:0x306b=0x4a9:0x306c</i></dl>
<p> <code>-a</code>, <code>--abilities</code></p>
<dl>
<dd> Display camera abilities.</dd></dl>
<p> <code>-f</code>, <code>--folder</code> <i>FOLDER</i></p>
<dl>
<dd> Specify camera folder (default=&quot;/&quot;).</dd></dl>
<p> <code>-R</code>, <code>--recurse</code></p>
<dl>
<dd> Recursion (default for download).</dd></dl>
<p> <code>--no-recurse</code></p>
<dl>
<dd> No recursion (default for deletion).</dd></dl>
<p> <code>-l</code>, <code>--list-folders</code></p>
<dl>
<dd> List folders in folder.</dd></dl>
<p> <code>-L</code>, <code>--list-files</code></p>
<dl>
<dd> List files in folder.</dd></dl>
<p> <code>-m</code>, <code>--mkdir</code> <i>NAME</i></p>
<dl>
<dd> Create a directory.</dd></dl>
<p> <code>-r</code>, <code>--rmdir</code> <i>NAME</i></p>
<dl>
<dd> Remove a directory.</dd></dl>
<p> <code>-n</code>, <code>--num-files</code></p>
<dl>
<dd> Display number of files.</dd></dl>
<p> <code>-p</code>, <code>--get-file</code> <i>RANGE</i></p>
<dl>
<dd> Get files given in range.</dd></dl>
<p> <code>-P</code>, <code>--get-all-files</code></p>
<dl>
<dd> Get all files from folder.</dd></dl>
<p> <code>-t</code>, <code>--get-thumbnail</code> <i>RANGE</i></p>
<dl>
<dd> Get thumbnails given in range.</dd></dl>
<p> <code>-T</code>, <code>--get-all-thumbnails</code></p>
<dl>
<dd> Get all thumbnails from folder.</dd></dl>
<p> <code>--get-raw-data</code> <i>RANGE</i></p>
<dl>
<dd> Get raw data given in range.</dd></dl>
<p> <code>--get-all-raw-data</code></p>
<dl>
<dd> Get all raw data from folder.</dd></dl>
<p> <code>--get-audio-data</code> <i>RANGE</i></p>
<dl>
<dd> Get audio data given in range.</dd></dl>
<p> <code>--get-all-audio-data</code></p>
<dl>
<dd> Get all audio data from folder.</dd></dl>
<p> <code>--force-overwrite</code></p>
<dl>
<dd> Overwrite files without asking.</dd></dl>
<p> <code>--new</code></p>
<dl>
<dd> Only get not already downloaded files. This option depends on camera support of flagging already downloaded images and is not available for all drivers.</dd></dl>
<p> <code>-d</code>, <code>--delete-file</code> <i>RANGE</i></p>
<dl>
<dd> Delete files given in range.</dd></dl>
<p> <code>-D</code>, <code>--delete-all-files</code></p>
<dl>
<dd> Delete all files in folder.</dd></dl>
<p> <code>-u</code>, <code>--upload-file</code> <i>FILENAME</i></p>
<dl>
<dd> Upload a file to camera.</dd></dl>
<p> <code>--capture-preview</code></p>
<dl>
<dd> Capture a quick preview.</dd></dl>
<p> <code>-F </code><i>COUNT</i>, <code>--frames </code><i>COUNT</i></p>
<dl>
<dd> Number of frames to capture in one run. Default is infinite number of frames.</dd></dl>
<p> <code>-I </code><i>SECONDS</i>, <code>--interval </code><i>SECONDS</i></p>
<dl>
<dd> Time between capture of multiple frames. </dd>
<p> (Since 2.4) If SIGUSR1 signal is received, a picture is taken immediately without waiting for the end of the current interval period (see the section called lqSIGNALSrq). A value of -1 will let gphoto2 wait forever, i.e. until a signal arrives. See also <code>--reset-interval</code> (since 2.4).</dl>
<p> <code>--reset-interval</code> (since 2.4)</p>
<dl>
<dd> Setting this option will reset the time interval to the value given by the <code>-I|--interval</code> option when a SIGUSR1 signal is received in time-lapse mode.</dd></dl>
<p> <code>--capture-image</code></p>
<dl>
<dd> Capture an image and keep it on the camera.</dd></dl>
<p> <code>--capture-image-and-download</code></p>
<dl>
<dd> Capture an image and download it immediately to the computer.</dd></dl>
<p> <code>--capture-movie</code></p>
<dl>
<dd> Capture a movie. (No driver supports this at this time.)</dd></dl>
<p> <code>--capture-sound</code></p>
<dl>
<dd> Capture an audio clip.</dd></dl>
<p> <code>--capture-tethered</code></p>
<dl>
<dd> Lets gphoto2 wait for notifications from the camera that an object was added. This is useful for tethered capture, where pressing the shutter on the camera immediately transfer the image to the machine for processing. </dd>
<p> Together with the <code>--hook-script</code> to immediately postprocess or display the images this can help a studio workflow. </p>
<p> This option requires support in the driver and by the camera, currently newer Canon EOS and Nikon DSC are known to work.</dl>
<p> <code>--wait-event </code><i>SECONDS or COUNT</i>, <code>--wait-event-and-download </code><i>SECONDS or COUNT</i></p>
<dl>
<dd> Lets gphoto2 wait for notifications from the camera for various things. This is useful for seeing what the camera does and waiting for objects to be added. The objects are kept on camera in the lq&#8211;wait-eventrq version, with lq&#8211;wait-event-and-downloadrq they are downloaded. </dd>
<p> &#8211;wait-event-and-download is equivalent to &#8211;capture-tethered. </p>
<p> The time to wait can be either specified as full seconds with a &quot;s&quot; suffix, or as a number of events (just a number). If nothing happens, a timeout is generated after 1 second, so a lqwait-event=5rq will take at most 5 seconds. A lq&#8211;wait-event=5srq will take exactly 5 second. </p>
<p> If no argument is given, the wait time is 1 million events (basically forever). </p>
<p> In the download variant this can be used together with the <code>--hook-script</code> to immediately postprocess or display the images this can help a studio workflow. </p>
<p> This option requires support in the driver and by the camera, currently newer Canon EOS and Nikon DSC are known to work.</dl>
<p> <code>--show-info</code> <i>RANGE</i></p>
<dl>
<dd> Show info.</dd></dl>
<p> <code>--list-config</code></p>
<dl>
<dd> List all configuration entries.</dd></dl>
<p> <code>--get-config</code> <i>CONFIGENTRY</i></p>
<dl>
<dd> Get the specified configuration entry. </dd>
<p> This command will list the type, the current value and also the available options of this configuration value.</dl>
<p> <code>--set-config</code> <i>CONFIGENTRY=CONFIGVALUE</i></p>
<dl>
<dd> Set the specified configuration entry. For lists of choices of values this setting first looks up CONFIGVALUE as value and then as index into the choice list. Since this is not fully clear, you can use <code>--set-config-index</code> or <code>--set-config-value</code> to be more clear what is searched for. </dd>
<p> Look at the output of <code>--get-config</code> to see what values are possible to set here.</dl>
<p> <code>--set-config-index</code> <i>CONFIGENTRY=CONFIGINDEX</i></p>
<dl>
<dd> Set the specified configuration entry by specifying the index into the list of choices for the configuration value. This of course only works for configuration settings that offer list of choices. </dd>
<p> Look at the output of <code>--get-config</code> to see what indices are possible to set here.</dl>
<p> <code>--set-config-value</code> <i>CONFIGENTRY=CONFIGVALUE</i></p>
<dl>
<dd> Set the specified configuration entry by specifying its new value. For lists of choices the value is looked up and set. </dd>
<p> Look at the output of <code>--get-config</code> to see what indices are possible to set here.</dl>
<p> <code>--storage-info</code></p>
<dl>
<dd> Display information about the camera&#8217;s storage media.</dd></dl>
<p> <code>--summary</code></p>
<dl>
<dd> Summary of camera status.</dd></dl>
<p> <code>--manual</code></p>
<dl>
<dd> Camera driver manual.</dd></dl>
<p> <code>--about</code></p>
<dl>
<dd> About the camera driver.</dd></dl>
<p> <code>--shell</code></p>
<dl>
<dd> Start the gphoto2 shell, an interactive environment. See SHELL MODEfor a detailed description.</dd></dl>
<h2>SHELL MODE</h2>
<p> The following commands are available: </p>
<p> cd</p>
<dl>
<dd> Change to a directory on the camera.</dd></dl>
<p> ls</p>
<dl>
<dd> List the contents of the current directory on the camera.</dd></dl>
<p> lcd</p>
<dl>
<dd> Change to a directory on the local machine.</dd></dl>
<p> get</p>
<dl>
<dd> Download the file to the current directory.</dd></dl>
<p> get-thumbnail</p>
<dl>
<dd> Download the thumbnail to the current directory.</dd></dl>
<p> get-raw</p>
<dl>
<dd> Download raw data to the current directory.</dd></dl>
<p> show-info</p>
<dl>
<dd> Show information.</dd></dl>
<p> delete</p>
<dl>
<dd> Delete a file or directory.</dd></dl>
<p> mkdir <i>DIRECTORY</i></p>
<dl>
<dd> Creates a directory named lqDIRECTORYrq.</dd></dl>
<p> rmdir <i>DIRECTORY</i></p>
<dl>
<dd> Removes a directory named lqDIRECTORYrq.</dd></dl>
<p> show-exif</p>
<dl>
<dd> Show EXIF information (only if compiled with EXIF support).</dd></dl>
<p> capture-image</p>
<dl>
<dd> Captures a single image and keeps it on the camera.</dd></dl>
<p> capture-image-and-download</p>
<dl>
<dd> Captures a single image and downloads it from the camera.</dd></dl>
<p> list-config</p>
<dl>
<dd> Lists all configuration values.</dd></dl>
<p> get-config <i>NAME</i></p>
<dl>
<dd> Gets the configuration specified by lqNAMErq.</dd></dl>
<p> set-config <i>NAME=VALUE</i></p>
<dl>
<dd> Sets the configuration specified by lqNAMErq to lqVALUErq.</dd></dl>
<p> set-config-value <i>NAME=VALUE</i></p>
<dl>
<dd> Sets the configuration specified by lqNAMErq to lqVALUErq.</dd></dl>
<p> set-config-index <i>NAME=VALUE</i></p>
<dl>
<dd> Sets the configuration specified by lqNAMErq to the lqINDEXrq into the list of choices. Works only for Menu or Radio button entries.</dd></dl>
<p> wait-event <i>COUNT or SECONDS</i></p>
<dl>
<dd> Waits for events from the camera for the specified time in SECONDS (if suffixed with s) or the COUNT of events from the camera, where every seconds a timeout event happens. Newly added images are kept on the camera. </dd>
<p> Default is 1 event.</dl>
<p> wait-event-and-download <i>COUNT or SECONDS</i>, capture-tethered <i>COUNT or SECONDS</i></p>
<dl>
<dd> Waits for events from the camera for the specified time in SECONDS (if suffixed with s) or the COUNT of events from the camera, where every seconds a timeout event happens. Newly added images are downloaded from the camera. </dd>
<p> Default is 1 event.</dl>
<p> help, ?</p>
<dl>
<dd> Displays command usage.</dd></dl>
<p> exit, quit, q</p>
<dl>
<dd> Exit the gphoto2 shell.</dd></dl>
<h2>ENVIRONMENT VARIABLES</h2>
<p> <code>CAMLIBS</code></p>
<dl>
<dd> If set, defines the directory where the libgphoto2 library looks for its camera drivers (camlibs). You only need to set this on OS/2 systems and broken/test installations.</dd></dl>
<p> <code>IOLIBS</code></p>
<dl>
<dd> If set, defines the directory where the libgphoto2_port library looks for its I/O drivers (iolibs). You only need to set this on OS/2 systems and broken/test installations.</dd></dl>
<p> <code>LD_DEBUG</code></p>
<dl>
<dd> Set this to <i>all</i> to receive lots of debug information regarding library loading on <code>ld</code> based systems.</dd></dl>
<p> <code>USB_DEBUG</code></p>
<dl>
<dd> If set, defines the numeric debug level with which the libusb library will print messages. In order to get some debug output, set it to <i>1</i>.</dd></dl>
<h2>SIGNALS</h2>
<p> SIGUSR1 (since 2.4)</p>
<dl>
<dd> In time-lapse capture mode, receiving a SIGUSR1 signal makes gphoto2 take a picture immediately. </dd>
<p> If the <code>--reset-interval</code> option is given, the time counter is reset to the value given by the <code>-I|--interval</code> option. Note that the camera will need some time (from 50ms to a few seconds) to actually capture the image.</dl>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/3-libgphoto2/">libgphoto2</a>(3), <i>The gPhoto2 Manual</i>[1], </p>
<p> <i>The gphoto.org website</i>[2], <i>Digital Camera Support for UNIX, Linux and BSD</i>[3]</p>
<h2>EXAMPLES</h2>
<p> <code>gphoto2 </code><code>--list-ports</code></p>
<dl>
<dd> Shows what kinds of ports (USB and serial) you have.</dd></dl>
<p> <code>gphoto2 </code><code>--auto-detect</code></p>
<dl>
<dd> Shows what camera(s) you have connected.</dd></dl>
<p> <code>gphoto2 </code><code>--list-files</code></p>
<dl>
<dd> List files on camera.</dd></dl>
<p> <code>gphoto2 </code><code>--get-file</code><i>7-13</i></p>
<dl>
<dd> Get files number 7 through 13 from the list output by <code>gphoto2</code><code>--list-files</code>.</dd></dl>
<p> <code>gphoto2 </code><code>--capture-image</code><code>--interval</code><i>60</i><code>--hook-script</code><i>/usr/share/doc/gphoto2/test-hook.sh</i></p>
<dl>
<dd> Capture one image every 60 seconds from now to eternity. The example hook script will be called after each captured image has been stored on the computer.</dd></dl>
<p> To track down errors, you can add the <code>--debug</code> parameter to the <code>gphoto2</code> command line and, if dealing with USB problems, setting the environment variable <code>USB_DEBUG</code><i>=1</i>.</p>
<h2>AUTHORS</h2>
<p> <code>Tim Waugh</code> </p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Hans Ulrich Niedermann, current maintainer</code> &lt;gp [at] n-dimensional.de&gt; </p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Michael J. Rensing</code> </p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Miscellanous Contributors.</code> </p>
<p> <code>The gPhoto2 Team</code> </p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Tim Waugh</code> &lt;twaugh [at] redhat.com&gt; </p>
<dl>
<dd> Original man page author.</dd></dl>
<p> <code>Hans Ulrich Niedermann</code> &lt;gp [at] n-dimensional.de&gt; </p>
<dl>
<dd> Current man page editor.</dd></dl>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> The gPhoto2 Manual</dd>
<dl>
<dd> <a rel="nofollow" href="http://www.gphoto.org/doc/manual/">http://www.gphoto.org/doc/manual/</a></dd></dl>
<dt> 2.</dt>
<dd> The gphoto.org website</dd>
<dl>
<dd> <a rel="nofollow" href="http://www.gphoto.org/">http://www.gphoto.org/</a></dd></dl>
<dt> 3.</dt>
<dd> Digital Camera Support for UNIX, Linux and BSD</dd>
<dl>
<dd> <a rel="nofollow" href="http://www.teaser.fr/~hfiguiere/linux/digicam.html">http://www.teaser.fr/~hfiguiere/linux/digicam.html</a></dd></dl>
</dl>
