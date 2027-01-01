---

title: "gphoto2(1)"
name: "gphoto2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gphoto2/"
description: "gphoto2 – command-line gphoto2 client"
---

<p>gphoto2 – command-line gphoto2 client</p> <h2>SYNOPSIS</h2>
<pre><code>gphoto2 [--debug] [--debug-logfile FILENAME] [--debug-loglevel LEVEL] [[-q] | [--quiet]] [[-v] | [--verbose]] [[-h] | [--help]] [--usage]
[--hook-script FILENAME]
[--list-cameras] [--list-ports] [--stdout] [--stdout-size] [--parsable]
[--auto-detect] [--port PATH] [--speed SPEED] [--camera MODEL]
[--filename FILENAME] [--filenumber FILENUMBER]
[--usbid USBIDS]
[[-a] | [--abilities]]
[[--folder FOLDER] | [-f FOLDER]] [[[-R] | [--recurse]] | [--no-recurse]]
[[-l] | [--list-folders]]
[[-L] | [--list-files]] [[-m NAME] | [--mkdir NAME]]
[[-r NAME] | [--rmdir NAME]] [[-n] | [--num-files]]
[[-p RANGE or NAME] | [--get-file RANGE or NAME]] [[-P] | [--get-all-files]]
[[-t RANGE or NAME] | [--get-thumbnail RANGE or NAME]]
[[-T] | [--get-all-thumbnails]]
[--get-raw-data RANGE or NAME] [--get-all-raw-data]
[--get-audio-data RANGE or NAME] [--get-all-audio-data]
[--get-exif RANGE or NAME] [--get-all-exif]
[--get-metadata RANGE or NAME] [--get-all-metadata] [--upload-metadata FILENAME]
[--force-overwrite]
[--new]
[[-d RANGE or NAME] | [--delete-file RANGE or NAME]] [[-D] | [--delete-all-files]]
[[-u FILENAME] | [--upload-file FILENAME]] [--config]
[--list-config] [--list-all-config]
[--get-config CONFIGENTRY] [--set-config CONFIGENTRY=CONFIGVALUE] [--set-config-index CONFIGENTRY=CONFIGINDEX] [--set-config-value CONFIGENTRY=CONFIGVALUE] [--reset]
[--capture-preview] [--show-preview]
[[-F COUNT] | [--frames COUNT]] [[-I SECONDS] | [--interval SECONDS]]
[--reset-interval]
[--capture-image] [--trigger-capture] [--capture-movie SECONDS or COUNT] [--capture-sound]
[--capture-tethered SECONDS, COUNT or STRING]
[--wait-event SECONDS, COUNT or STRING] [--wait-event-and-download SECONDS, COUNT or STRING]
[--keep] [--no-keep]
[--reverse]
[--show-info RANGE or NAME]
[--show-exif RANGE or NAME]
[--storage-info]
[--summary]
[--manual]
[--about]
[--shell]</code></pre><h2>DESCRIPTION</h2>
<p><a href="/docs/linux/man/3-libgphoto2/">libgphoto2</a>(3) is a cross-platform digital camera library, and <a href="/docs/linux/man/1-gphoto2/">gphoto2</a>(1) is a command-line client for it.</p>
<p>Where an option takes a <i>RANGE</i> of files, thumbnails, or other data, they are numbered beginning at 1. A range is a comma-separated list of numbers or spans (“<i>first</i>-<i>last</i>”). Ranges are XOR (exclusive or), so that “1-5,3,7” is equivalent to “1,2,4,5,7”.</p>
<p><b>--debug</b></p>
<p>Turn on debugging output. Debugging output is written to stderr by default, or to the filename given to the <b>--debug-logfile</b> option.</p>
<p><b>--debug-logfile</b> <i>FILENAME</i> (since 2.3.0)</p>
<p>The logfile to write the debugging info to, if <b>--debug</b> is given.</p>
<p><b>--debug-loglevel</b> <i>LEVEL</i> (since 2.5.5)</p>
<p>The verbosity of debug logging. Possible values with incrementing verbosity are: <b>error</b>, <b>debug</b>, <b>data</b>, <b>all</b>. Default is <b>all</b>.</p>
<p><b>--hook-script</b> <i>FILENAME</i> (new after 2.3.0)</p>
<p>Execute the hook script <i>FILENAME</i> every time a certain event happens within <b>gphoto2</b>. The hook script reads the environment variable <b>ACTION</b>. It must ignore <b>ACTION</b> values unknown to it.</p><p><b>ACTION</b>=init</p>
<p><b>gphoto2</b> has just been initialized. If the hook script returns with a non-zero exit code now, <b>gphoto2</b> will abort.</p>
<p><b>ACTION</b>=start</p>
<p><b>gphoto2</b> has just finished parsing the command line and is about to start executing the commands given on the command line.</p>
<p><b>ACTION</b>=download</p>
<p><b>gphoto2</b> has just downloaded a file to the computer, storing it in the file indicated by the environment variable <b>ARGUMENT</b>.</p>
<p><b>ACTION</b>=stop</p>
<p><b>gphoto2</b> is about to finish. Do your final cleanups here.</p>
<p>All other environment variables are passed to the hook script unchanged. You can make use of that to pass data to the hook script.</p>
<p>Hook script may be specified in the ~/.gphoto/settings file as <b>gphoto2=hook-script=</b><i>filename</i>.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet output (default=verbose).</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Display version and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display options and short description.</p>
<p><b>--usage</b></p>
<p>Display a short usage message.</p>
<p><b>--list-cameras</b></p>
<p>List supported camera models.</p>
<p><b>--list-ports</b></p>
<p>List supported port devices.</p>
<p><b>--stdout</b></p>
<p>Send file to stdout.</p>
<p><b>--stdout-size</b></p>
<p>Print filesize before data.</p>
<p><b>--parsable</b></p>
<p>Outputs the filelist in a line based format that could be passed into a shellscript or other filter.</p>
<p><b>--auto-detect</b></p>
<p>List auto-detected cameras and the ports to which they are connected.</p>
<p><b>--port</b> <i>PATH</i></p>
<p>Specify port device. The <b>--list-ports</b> prints a list of valid, usable ports. In case of multiple USB cameras, the <b>--auto-detect</b> shows you the specific port each camera is connected to.</p>
<p><b>--speed</b> <i>SPEED</i></p>
<p>Specify serial transfer speed.</p>
<p><b>--camera</b> <i>MODEL</i></p>
<p>Specify camera model. The <b>--list-cameras</b> option prints a list of all explicitly supported cameras.</p><p>Most model names contain spaces: remember to enclose the name in quotes so that the shell knows it is one parameter. For example: <b></b><b>--camera</b><b> &quot;Kodak DC240&quot;</b>.</p>
<p>Note that if you specify <b></b><b>--camera</b>, you must also specify <b></b><b>--port</b>. Otherwise the <b></b><b>--camera</b> option will be silently ignored.</p> <p><b>--filename</b> <i>FILENAME</i></p>
<p>When downloading files from the camera, specify the file name or file name pattern to use when storing the downloaded file on the local disk. When uploading a file to the camera, specify the filename to store the uploaded file as on the camera.</p><p>The <b>--filename</b> option accepts %a, %A, %b, %B, %d, %H, %k, %I, %l, %j, %m, %M, %S, %y, %%, (see <a href="/docs/linux/man/1-date/">date</a>(1)) and, in addition, %n for the number, %C for the filename suffix, %f for the filename without suffix, %F for the foldername, %: for the complete filename in lowercase.</p>
<p>Note that %: is still in alpha stage, and the actual character or syntax may still be changed. E.g. it might be possible to use %#f and %#C for lower case versions, and %^f and %^C for upper case versions.</p>
<p>%n is the only conversion specifier to accept a padding character and width: %03n will pad with zeros to width 3 (e.g. print the number 7 as “007”). Leaving out the padding character (e.g. %3n) will use an implementation specific default padding character which may or may not be suitable for use in file names.</p>
<p>Default value for this option can be specified in the ~/.gphoto/settings file as <b>gphoto2=filename=value</b>.</p> <p><b>--filenumber</b> <i>FILENUMBER</i></p>
<p>If you specify the filename using the <b>--filename</b> option and use the %n pattern, this pattern usually starts at 1. For incremental usage, you can use <b>--filenumber</b> to have it start at another number FILENUMBER.</p>
<p><b>--usbid</b> <i></i><i>USBIDS</i></p>
<p>(Expert only) Override USB IDs. <i> </i><i></i><i>USBIDS</i> must be of the form <i> </i><i></i><i>DetectedVendorID</i><i>:</i><i></i><i>DetectedProductID</i><i>=</i> <i></i><i></i><i>TreatAsVendorID</i><i>:</i><i></i><i>TreatAsProductID</i> to treat any USB device detected as <i></i><i>DetectedVendorID</i><i>:</i><i></i><i>DetectedProductID</i> as <i></i><i>TreatAsVendorID</i><i>:</i><i></i><i>TreatAsProductID</i> instead. All the VendorIDs and ProductIDs should be hexadecimal numbers beginning in C notation, i.e. beginning with '0x'.</p><p>Example: <b>--usbid </b><b></b><i>0x4a9:0x306b=0x4a9:0x306c</i></p> <p><b>-a</b>, <b>--abilities</b></p>
<p>Display the camera and driver abilities specified in the libgphoto2 driver. This all does not query the camera, it uses data provided by the library. Use <b>--summary</b> to query an overview of the camera.</p>
<p><b>-f</b>, <b>--folder</b> <i>FOLDER</i></p>
<p>Specify camera folder (default=&quot;/&quot;).</p>
<p><b>-R</b>, <b>--recurse</b></p>
<p>Recursion (default for download).</p>
<p><b>--no-recurse</b></p>
<p>No recursion (default for deletion).</p>
<p><b>-l</b>, <b>--list-folders</b></p>
<p>List folders in folder.</p>
<p><b>-L</b>, <b>--list-files</b></p>
<p>List files in folder.</p>
<p><b>-m</b>, <b>--mkdir</b> <i>NAME</i></p>
<p>Create a directory.</p>
<p><b>-r</b>, <b>--rmdir</b> <i>NAME</i></p>
<p>Remove a directory.</p>
<p><b>-n</b>, <b>--num-files</b></p>
<p>Display number of files.</p>
<p><b>-p</b>, <b>--get-file</b> <i>RANGE</i></p>
<p>Get files given in range.</p>
<p><b>-P</b>, <b>--get-all-files</b></p>
<p>Get all files from folder.</p>
<p><b>-t</b>, <b>--get-thumbnail</b> <i>RANGE</i></p>
<p>Get thumbnails given in range.</p>
<p><b>-T</b>, <b>--get-all-thumbnails</b></p>
<p>Get all thumbnails from folder.</p>
<p><b>--get-raw-data</b> <i>RANGE</i></p>
<p>Get raw data given in range.</p>
<p><b>--get-all-raw-data</b></p>
<p>Get all raw data from folder.</p>
<p><b>--get-audio-data</b> <i>RANGE</i></p>
<p>Get audio data given in range.</p>
<p><b>--get-all-audio-data</b></p>
<p>Get all audio data from folder.</p>
<p><b>--get-exif</b> <i>RANGE</i></p>
<p>Get Exif given in range.</p>
<p><b>--get-all-exif</b></p>
<p>Get all Exif from folder.</p>
<p><b>--upload-metadata</b> <i>FILENAME</i></p>
<p>Upload meta data for the specific file, taken from a file prefix with meta_ .</p>
<p><b>--get-metadata</b> <i>RANGE</i></p>
<p>Get meta data given in range.</p>
<p><b>--get-all-metadata</b></p>
<p>Get all meta data from folder.</p>
<p><b>--force-overwrite</b></p>
<p>Overwrite files without asking.</p>
<p><b>--skip-existing</b></p>
<p>Skip files if they exist already on the local directory.</p>
<p><b>--new</b></p>
<p>Only get not already downloaded files. This option depends on camera support of flagging already downloaded images and is not available for all drivers.</p>
<p><b>-d</b>, <b>--delete-file</b> <i>RANGE</i></p>
<p>Delete files given in range.</p>
<p><b>-D</b>, <b>--delete-all-files</b></p>
<p>Delete all files in folder (defaults to <b>--no-recurse</b>).</p>
<p><b>-u</b>, <b>--upload-file</b> <i>FILENAME</i></p>
<p>Upload a file to camera.</p>
<p><b>--capture-preview</b></p>
<p>Capture a quick preview.</p>
<p><b>-B</b><b>--bulb</b> <i>SECONDS</i></p>
<p>Do a bulb capture for the specified amount of seconds.</p>
<p><b>--show-preview</b></p>
<p>Capture a quick preview and displays it in the terminal using Ascii Art (if aalib was used during build).</p>
<p><b>-F </b><b></b><i>COUNT</i>, <b>--frames </b><b></b><i>COUNT</i></p>
<p>Number of frames to capture in one run. Default is infinite number of frames.</p>
<p><b>-I </b><b></b><i>SECONDS</i>, <b>--interval </b><b></b><i>SECONDS</i></p>
<p>Time between capture of multiple frames.</p><p>(Since 2.4) If SIGUSR1 signal is received, a picture is taken immediately without waiting for the end of the current interval period (see the section called “SIGNALS”). A value of -1 will let gphoto2 wait forever, i.e. until a signal arrives. See also <b>--reset-interval</b>.</p> <p><b>--reset-interval</b></p>
<p>Setting this option will reset the time interval to the value given by the <b>-I|--interval</b> option when a SIGUSR1 signal is received in time-lapse mode.</p>
<p><b>--capture-image</b></p>
<p>Capture an image and keep it on the camera.</p>
<p><b>--capture-image-and-download</b></p>
<p>Capture an image and download it immediately to the computer.</p>
<p><b>--trigger-capture</b></p>
<p>Triggers the capture an image and return. If you want to get the image downloaded, see --wait-event-and-download.</p><p>This feature is only available for some camera brands and drivers.</p> <p><b>--reverse</b></p>
<p>When doing file operations like --get-all-files, -P or -T it reverts the order of files to download.</p>
<p><b>--keep</b></p>
<p>When doing --capture-image-and-download or interval capture, this option will keep the images on the memory card of the camera.</p>
<p><b>--no-keep</b></p>
<p>When doing --capture-image-and-download or interval capture, this option will not keep the images on the memory card of the camera after downloading them during capture. (default)</p>
<p><b>--keep-raw</b></p>
<p>When doing --capture-image-and-download or interval capture, this option will keep the RAW images on the memory card of the camera, but still download the JPEG images. This is useful when doing dual mode capture and you want to review the JPEGs already during capture.</p>
<p><b>--capture-movie </b><b></b><i>SECONDS</i></p>
<p>Capture a movie. If the camera supports previews, this will capture a stream of previews (motion-jpeg) as fast as the camera can.</p><p>If not argument is specified, it will capture preview frames until you press Ctrl-C. Arguments that can be specified are either seconds of capture or number of preview frames.</p> <p><b>--capture-sound</b></p>
<p>Capture an audio clip. No driver supports this at this time.</p>
<p><b>--capture-tethered </b><b></b><i>SECONDS, MILLISECONDS, COUNT or MATCHSTRING</i></p>
<p>Lets gphoto2 wait for notifications from the camera that an object was added. This is useful for tethered capture, where pressing the shutter on the camera immediately transfer the image to the machine for processing.</p><p>Together with the <b>--hook-script</b> to immediately postprocess or display the images this can help a studio workflow.</p>
<p>This option requires support in the driver and by the camera, currently newer Canon EOS and Nikon DLSR work.</p> <p><b>--wait-event </b><b></b><i>SECONDS, MILLISECONDS, COUNT or MATCHSTRING</i>, <b>--wait-event-and-download </b><b></b><i>SECONDS, MILLISECONDS, COUNT or MATCHSTRING</i></p>
<p>Lets gphoto2 wait for notifications from the camera for various events. This is useful for seeing what the camera does and waiting for objects to be added. The objects are kept on camera in the “--wait-event” version, with “--wait-event-and-download” they are downloaded.</p><p>--wait-event-and-download is equivalent to --capture-tethered.</p>
<p>The time to wait can be either specified as full seconds with a &quot;s&quot; suffix, a number of milliseconds with a &quot;ms&quot; suffix, as a number of events (just a number), or a sub-string to match. If nothing happens, a timeout is generated after 1 second, so a “wait-event=5” will take at most 5 seconds. A “--wait-event=5s” will take exactly 5 second.</p>
<p>It is also possible to wait for MATCHSTRING, for things like CAPTURECOMPLETE, FILEADDED, TIMEOUT or other events printed out.</p>
<p>If no argument is given, the wait time is 1 million events (basically forever).</p>
<p>In the download variant this can be used together with the <b>--hook-script</b> to immediately postprocess or display the images this can help a studio workflow.</p>
<p>This option requires support in the driver and by the camera.</p>
<p>If gphoto2 receives a SIGUSR1 during the wait, it will immediately take a picture (similar to “--capture-image”), and depending on mode either leave it on camera or download it. (Since 2.5.28)</p>
<p>If gphoto2 receives a SIGUSR2 during the wait, it will safely end the tethering. (Since 2.5.25)</p> <p><b>--show-info</b> <i>RANGE</i></p>
<p>Show information for a single or multiple images, like width, height, size and/or the capture time</p>
<p><b>--config</b></p>
<p>Starts a ncurses based text configuration menu. gphoto2 needs to built against CDK for this feature.</p>
<p><b>--list-config</b></p>
<p>List all configuration entries.</p>
<p><b>--list-all-config</b></p>
<p>List all configuration entries and their values and choices.</p><p>This command is a combination of <b>--list-config</b> and calling <b>--get-config</b> on all the entries.</p> <p><b>--get-config</b> <i>CONFIGENTRY</i></p>
<p>Get the specified configuration entry.</p><p>This command will list the type, the current value and also the available options of this configuration value.</p> <p><b>--set-config</b> <i>CONFIGENTRY=CONFIGVALUE</i></p>
<p>Set the specified configuration entry. For lists of choices of values this setting first looks up CONFIGVALUE as value and then as index into the choice list. Since this is not fully clear, you can use <b>--set-config-index</b> or <b>--set-config-value</b> to be more clear what is searched for.</p><p>Look at the output of <b>--get-config</b> to see what values are possible to set here.</p> <p><b>--set-config-index</b> <i>CONFIGENTRY=CONFIGINDEX</i></p>
<p>Set the specified configuration entry by specifying the index into the list of choices for the configuration value. This of course only works for configuration settings that offer list of choices.</p><p>Look at the output of <b>--get-config</b> to see what indices are possible to set here.</p> <p><b>--set-config-value</b> <i>CONFIGENTRY=CONFIGVALUE</i></p>
<p>Set the specified configuration entry by specifying its new value. For lists of choices the value is looked up and set.</p><p>Look at the output of <b>--get-config</b> to see what values are possible to set here.</p> <p><b>--reset</b></p>
<p>Resets the specified (or autodetected) USB port.</p><p>This command resets the USB port of either the first auto-detected camera, or the port specified with <b>--port usb:XXX,YYY</b>. This option is useful if somehow the protocol talking to the camera locked up and simulates plugging out and in the camera.</p> <p><b>--storage-info</b></p>
<p>Display information about the camera's storage media.</p>
<p><b>--summary</b></p>
<p>Summary of camera status.</p>
<p><b>--manual</b></p>
<p>Camera driver manual.</p>
<p><b>--about</b></p>
<p>About the camera driver.</p>
<p><b>--shell</b></p>
<p>Start the gphoto2 shell, an interactive environment. See SHELL MODEfor a detailed description.</p> <h2>SHELL MODE</h2>
<p>The following commands are available:</p>
<p>cd <i>DIRECTORY</i></p>
<p>Change to the specified directory on the camera.</p>
<p>ls</p>
<p>List the contents of the current directory on the camera.</p>
<p>lcd <i>DIRECTORY</i></p>
<p>Change to the specified directory on the local machine.</p>
<p>get <i>FILENAME</i></p>
<p>Download the specified file to the current directory.</p>
<p>put <i>FILENAME</i></p>
<p>Upload the specified file from the current system directory to the cameras current directory.</p>
<p>get-thumbnail <i>FILENAME</i></p>
<p>Download the specified thumbnail to the current directory.</p>
<p>get-raw <i>FILENAME</i></p>
<p>Download the specified raw data to the current directory.</p>
<p>get-exif <i>FILENAME</i></p>
<p>Download the specified Exif data to the current directory.</p>
<p>show-info <i>FILENAME</i></p>
<p>Show information of the specified file.</p>
<p>delete <i>FILENAME</i></p>
<p>Delete the specified file or directory.</p>
<p>mkdir <i>DIRECTORY</i></p>
<p>Creates a directory named “DIRECTORY”.</p>
<p>rmdir <i>DIRECTORY</i></p>
<p>Removes a directory named “DIRECTORY”.</p>
<p>show-exif <i>FILENAME</i></p>
<p>Show EXIF information (only if compiled with EXIF support).</p>
<p>capture-image</p>
<p>Captures a single image and keeps it on the camera.</p>
<p>capture-image-and-download</p>
<p>Captures a single image and downloads it from the camera.</p>
<p>capture-preview</p>
<p>Captures a preview image and downloads it from the camera.</p>
<p>list-config</p>
<p>Lists all configuration values.</p>
<p>get-config <i>NAME</i></p>
<p>Gets the configuration specified by “NAME”.</p>
<p>set-config <i>NAME=VALUE</i></p>
<p>Sets the configuration specified by “NAME” to “VALUE”.</p>
<p>set-config-value <i>NAME=VALUE</i></p>
<p>Sets the configuration specified by “NAME” to “VALUE”.</p>
<p>set-config-index <i>NAME=VALUE</i></p>
<p>Sets the configuration specified by “NAME” to the “INDEX” into the list of choices. Works only for Menu or Radio button entries.</p>
<p>wait-event <i>COUNT or SECONDS</i></p>
<p>Waits for events from the camera for the specified time in SECONDS (if suffixed with s) or the COUNT of events from the camera, where every seconds a timeout event happens. Newly added images are kept on the camera.</p><p>Default is 1 event.</p> <p>wait-event-and-download <i>COUNT or SECONDS</i>, capture-tethered <i>COUNT or SECONDS</i></p>
<p>Waits for events from the camera for the specified time in SECONDS (if suffixed with s) or the COUNT of events from the camera, where every seconds a timeout event happens. Newly added images are downloaded from the camera.</p><p>Default is 1 event.</p> <p>help, ?</p>
<p>Displays command usage.</p>
<p>exit, quit, q</p>
<p>Exit the gphoto2 shell.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>CAMLIBS</b></p>
<p>If set, defines the directory where the libgphoto2 library looks for its camera drivers (camlibs). You only need to set this with non-standard installations.</p>
<p><b>IOLIBS</b></p>
<p>If set, defines the directory where the libgphoto2_port library looks for its I/O drivers (iolibs). You only need to set this with non-standard installations.</p>
<p><b>LD_DEBUG</b></p>
<p>Set this to <i>all</i> to receive lots of debug information regarding library loading on <b>ld</b> based systems.</p>
<p><b>USB_DEBUG</b></p>
<p>If set, defines the numeric debug level with which the libusb library will print messages. In order to get some debug output, set it to <i>1</i>.</p> <h2>SIGNALS</h2>
<p>SIGUSR1 (since 2.4)</p>
<p>In time-lapse capture and in tethering or wait-event mode, receiving a SIGUSR1 signal makes gphoto2 take a picture immediately.</p><p>If the <b>--reset-interval</b> option is given, the time counter is reset to the value given by the <b>-I|--interval</b> option. Note that the camera will need some time (from 50ms to a few seconds) to actually capture the image.</p> <p>SIGUSR2 (since 2.5.26)</p>
<p>In tethering or wait-event mode, receiving a SIGUSR2 signal ends the tethering or wait-event mode. This is useful if you do not know the end before hand, but still want to safely exit the waiting.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgphoto2/">libgphoto2</a>(3), <b>The gPhoto2 Manual</b>[1],</p>
<p><b>The gphoto.org website</b>[2], <b>Digital Camera Support for UNIX, Linux and BSD</b>[3]</p> <h2>EXAMPLES</h2>
<p><b>gphoto2 </b><b></b><b>--list-ports</b></p>
<p>Shows what kinds of ports (USB and serial) you have.</p>
<p><b>gphoto2 </b><b></b><b>--auto-detect</b></p>
<p>Shows what camera(s) you have connected.</p>
<p><b>gphoto2 </b><b></b><b>--list-files</b></p>
<p>List files on camera.</p>
<p><b>gphoto2 </b><b></b><b>--get-file</b><b> </b><b></b><i>7-13</i></p>
<p>Get files number 7 through 13 from the list output by <b></b><b>gphoto2</b><b> </b><b></b><b>--list-files</b>.</p>
<p><b>gphoto2 </b><b></b><b>--capture-image</b><b> </b><b></b><b>--interval</b><b> </b><b></b><i>60</i><b> </b><b></b><b>--hook-script</b><b> </b><b></b><i>/usr/share/doc/gphoto2/test-hook.sh</i></p>
<p>Capture one image every 60 seconds from now to eternity. The example hook script will be called after each captured image has been stored on the computer.</p>
<p>To track down errors, you can add the <b>--debug</b> parameter to the <b>gphoto2</b> command line and, if dealing with USB problems, setting the environment variable <b>USB_DEBUG</b><i>=1</i>.</p> <h2>AUTHORS</h2>
<p><b>Tim Waugh</b></p>
<p>Author.</p>
<p><b>Hans Ulrich Niedermann, current maintainer</b> &lt;gp@n-dimensional.de&gt;</p>
<p>Author.</p>
<p><b>Michael J. Rensing</b></p>
<p>Author.</p>
<p><b>Marcus Meissner</b> &lt;marcus@jet.franken.de&gt;</p>
<p>Author.</p>
<p><b>Miscellanous Contributors.</b></p>
<p><b>The gPhoto2 Team</b></p>
<p>Author.</p>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Original man page author.</p>
<p><b>Hans Ulrich Niedermann</b> &lt;gp@n-dimensional.de&gt;</p>
<p>Current man page editor.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The gPhoto2 Manual</dd>
</dl>
<p>http://www.gphoto.org/doc/manual/</p>
<dl> 
<dt> 2.</dt> 
<dd>The gphoto.org website</dd>
</dl>
<p>http://www.gphoto.org/</p>
<dl> 
<dt> 3.</dt> 
<dd>Digital Camera Support for UNIX, Linux and BSD</dd>
</dl>
<p>http://www.teaser.fr/~hfiguiere/linux/digicam.html</p>
