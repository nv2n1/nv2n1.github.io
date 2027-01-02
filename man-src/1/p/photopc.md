---
title: "photopc(1)"
name: "photopc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-photopc/"
description: "photopc – utility to control digital cameras based on Sierra Imaging firmware"
---

<p>photopc – utility to control digital cameras based on Sierra Imaging firmware</p>
 <h2>SYNOPSIS</h2>
<pre><code>photopc [-h] [-V] [-v[v]] [-q] [-z] [-t] [-f timeformat] [-s &lt;speed&gt;] [-S &lt;pseudo-speed&gt;] [-l &lt;device&gt;] [command [params] ] ...</code></pre><h2>DESCRIPTION</h2>
<p>This is a command line tool to manipulate digital still cameras that use certain control protocol, namely Agfa ePhoto line, Epson PhotoPC line, Olympus D-xxxL line, Sanyo and Nikon (at least CoolPix 9xx) cameras. It can set camera parameters, download and erase pictures, e.t.c. It was originally developed for Epson PhotoPC 500, now the author uses it with Olympus D-600L, results with other models may vary.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>This option produces a help screen of all options and commands.  </dd> 
<dt><b>-V</b></dt> 
<dd>This option prints software revision information.  </dd> 
<dt><b>-v</b></dt> 
<dd>This option enables verbose output. Using two -v options increases the level of verbosity. This is primarily meant for debugging.  </dd> 
<dt><b>-q</b></dt> 
<dd>This option sets quiet mode. If it is not specified, the program will show running download progress indicator.  </dd> 
<dt><b>-z</b></dt> 
<dd>This option sets no time-zone processing mode. Use this option if the camera's clock is (should be) set up shifted by the local timezone offset.  </dd> 
<dt><b>-s speed</b></dt> 
<dd>This option permits setting the data rate to use when communicating with the camera. Valid rates are 9600, 19200, 38400, 57600 and 115200 (the default).  </dd> 
<dt><b>-S speed</b></dt> 
<dd>On some UNIX systems with some serial hardware/driver combinations you need to &quot;lie&quot; to the driver about the communication speed that you want to use at startup and during the session. Physical startup speed is always 19200. E.g., if on your system speeds up to 19200 are translated one to one, but in order to use 57600 baud you have to specify 50 baud, and you want to run at 57600, you'll need to specify <b>photopc -s57600 -S19200,50</b> <i>&lt;commands ...&gt;</i> <p>Another example: if your driver will use physical speed four times as high as you told it to set, and you want to run at default 115200 physical speed, specify <b>photopc -S4800,28800</b> <i>&lt;commands ...&gt;</i></p>  </dd> 
<dt><b>-t</b></dt> 
<dd>Set timestamp of generated files to the time of snapshot.  </dd> 
<dt><b>-f timeformat</b></dt> 
<dd>This option permits specifying the format for automatically generated image file names; the value is used as the format string for <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function. By default, names of the format &quot;MMDD_NNN.jpg&quot; are generated, where MM is a month, DD is a day, and NNN is a count starting from 001. A good starting point for the timeformat value could be &quot;%Y_%m_%d-%H_%M_%S.jpg&quot;. If the format string contains context &quot;%%XXXd&quot; where XXX are digits, it is taken for the count, i.e. if the file with such name is present, next count is tried. If the format string does not contain &quot;%%XXXd&quot; part, the count field, if necessary, is appended at the end of the name. <p>A few single-character formats are used as shortcuts. &quot;x&quot; makes the name of seconds since the epoch in hexadecimal format (8 characters + &quot;.jpg&quot;), &quot;d&quot; - the same in decimal format (10 characters), &quot;1&quot; stands for default format &quot;%m%d_%%03d.jpg&quot;, &quot;2&quot; stands for &quot;%y%m%d%%02d.jpg&quot;, &quot;3&quot; stands for &quot;%Y_%m_%d-%H_%M_%S.jpg&quot; and 4 stands for &quot;%Y/%m/%d/%H_%M_%S.jpg&quot;. The program attempts to create intermediate directories if necessary (and possible).</p>  </dd> 
<dt><b>-l device</b></dt> 
<dd>This allows specifying the serial device to use for communicating with the camera. The default is <i>/dev/photopc</i> (which is typically created as a (symbolic) link to the real device, e.g. /dev/ttyS0) in UNIX, and <i>COM1:</i> in DOS and Windows. Note that the program does not use UUCP style locks so you need to be certain that no other program, such as uugetty, uucico or mouse manager, is trying to access the same device. Another note: on some systems (notably Linux) terminal settings are kept across usage of the serial port by different programs. <b>photopc</b> may have troubles if, say, hardware flow control was kept turned on. Try &quot;stty -F /dev/ttyXX sane&quot; if you suspect that you are bitten by this.  </dd>
</dl> <h2>COMMANDS</h2>
<p>After the options, one or more commands can be given in the command line.</p>
<p>Some commands accept <b>frame-list</b> as a parameter. Frame list is a comma-separated list of tokens (no whitespace allowed), each of the tokens being a word <b>all</b>, or a single number, or two numbers separated by a dash (-), or a number followed by a dash and a word <b>last</b> (without whitespace).</p>

<dl> 
<dt><b>query</b></dt> 
<dd>Display all current camera settings.  </dd> 
<dt><b>count</b></dt> 
<dd>Output the number of pictures stored in the camera. This is intended for use in shell scripts.  </dd> 
<dt><b>list</b></dt> 
<dd>List information about frames stored in the camera. Fields displayed are: frame number, size of image file, protection state, resolution mode, timestamp and filename if available. Faster than <b>llist</b> but may not work with some (older) models. <p>WARNING: this command changes current directory on models that support directory tree on the flash media.</p>  </dd> 
<dt><b>llist</b></dt> 
<dd>List more information about frames stored in the camera. Fields displayed are: frame number, protection state, size of image file, resolution mode, flash, shutter and timestamp. Slower than <b>list</b> and does not work with models that use <i>Exif</i> file format. <p>WARNING: this command changes current directory on models that support directory tree on the flash media.</p>  </dd> 
<dt><b>cd &lt;path&gt;</b></dt> 
<dd>On the models that support multiple directories on the flash media, change current directory as specified. <p>The program chdir's to the first non-empty folder at the beginning. So, your first <b>cd</b> command <i>must</i> specify full path starting with a slash. If it where unix you could also <b>cd</b><i> ../something</i> but here we do not have a way to move up one level.</p>  </dd> 
<dt><b>protect &lt;frame-list&gt; On | Off</b></dt> 
<dd>Change &quot;protected&quot; status of frames. Frame numbering starts at 1. The command will fail if the frame number is omitted, not numeric, or does not correspond to a stored frame. &quot;Protected&quot; frames cannot be erased with &quot;erase&quot; and &quot;eraseall&quot; commands or with the &quot;erase&quot; button on the camera.  </dd> 
<dt><b>erase &lt;frame-list&gt;</b></dt> 
<dd>Erase frames. Frame numbering starts at 1. The command will fail if the frame number is omitted, not numeric, or does not correspond to a stored frame. <p>To avoid unexpected results, list of frames specified for this command is sorted and processed in reverse order.</p>  </dd> 
<dt><b>eraseall</b></dt> 
<dd>Erase all stored frames.  </dd> 
<dt><b>eraselast</b></dt> 
<dd>Erase most recently taken frame.  </dd> 
<dt><b>snapshot</b></dt> 
<dd>Take a picture.  </dd> 
<dt><b>off</b></dt> 
<dd>Switch off the camera. This command only has this effect on some models (notably Olympus D-600L). On other models, it just terminates the session immediately (otherwise the camera would be active several seconds after the last command). On models with big timeout, such as Photopc 600, it may be wise to always issue &quot;off&quot; at the end of command row, to decrease power consumption. <p>All commands going after &quot;off&quot; are ignored.</p>  </dd> 
<dt><b>image &lt;frame-list&gt; &lt;file-or-dir-name&gt;</b></dt> 
<dd>Download an image or series of images from the camera to disk file(s) on the host computer. Frame numbering starts at 1. The command will fail if the frame number is omitted, not numeric, or does not correspond to a stored frame. Files are stored in JPEG (JFIF or Exif) format. Image file also contains a thumbnail portion, and set of parameters like the shutter speed, date and time, I.D. string and more. Directory must be specified if frame list is requested. If directory name is specified, downloaded file(s) will get unique names starting with month and date of snapshot, unless -f option is used, in which case unique names according to <b>-f</b> option setting.  </dd> 
<dt><b>thumbnail &lt;frame-list&gt; &lt;file-or-dir-name&gt;</b></dt> 
<dd>Download a thumbnail image or series of thumbnails from the camera to disk file(s) on the host computer. Frame numbering starts at 1. The command will fail if the frame number is omitted, not numeric, or does not correspond to a stored frame. Files are stored in JPEG (JFIF or Exif) format. If the camera does not keep files in <i>EXIF</i> format, then the thumbnail file also contains a set of parameters like the shutter speed, date and time, I.D. string and more. Directory must be specified if frame list is requested. If directory name is specified, downloaded file(s) will get unique names according to <b>-f</b> option setting.  </dd> 
<dt><b>audio &lt;frame-list&gt; &lt;file-or-dir-name&gt;</b></dt> 
<dd>Download an audio notice file or series of files from the camera to disk file(s) on the host computer. Frame numbering starts at 1. The command will fail if the frame number is omitted, not numeric, or does not correspond to a stored frame. Files are stored with &quot;.wav&quot; extension but the format is <i>not</i> RIFF WAV format. It is compressed in some way, probably with some variation of ADPCM. The program stores the raw data as provided by the camera, it is not playable as a normal <i>.wav</i> file. Directory must be specified if frame list is requested. If directory name is specified, downloaded file(s) will get unique names according to <b>-f</b> option setting.  </dd> 
<dt><b>preview &lt;file-name&gt;</b></dt> 
<dd>take a `preview' snapshot and save image as a &lt;file-name&gt;. File is in JPEG (JFIF or Exif) format, and does not contain any additional data, just plain (very low resolution) image.  </dd> 
<dt><b>upload &lt;file-name&gt;</b></dt> 
<dd>Upload image file into the camera. This command is not enabled in LOWMEMORY version (i.e. under MS/DOS). <p><b>WARNING!</b> You cannot upload arbitrary JPEG file. Depending on the camera model, such attempt may result in the image not uploaded, not viewable, or even the camera &quot;hung&quot; needing to remove the batteries to make it work again. File previously downloaded from the same camera model is always uploadable. Otherwise, your milage may vary. <b>photopc</b> program does not perform any checks, so it's up to the user to provide the file in proper format.</p>  </dd> 
<dt><b>mode Record | Play | Thumbnail</b></dt> 
<dd>Set specified operation mode on certain models.  </dd> 
<dt><b>resolution Hi | Lo | Ext | &lt;number&gt;</b></dt> 
<dd>Set the camera to high, low or extended resolution mode. Exact meaning of the modes is model-dependant and may specify different image dimensions and/or JPEG compression rate.  </dd> 
<dt><b>clock</b></dt> 
<dd>Set the camera's internal real-time clock using the current date and time from the host computer. Time of taking a snapshot is included inside the JPEG files produced. Note that the models which display the time on the LCD will then display GMT rather than local time. With <b>-z</b> option, time shifted by the timezone offset is set, and the LCD will display local time. Using unshifted (GMT) time in the camera seems a proper way to go.  </dd> 
<dt><b>shutter &lt;speed&gt;</b></dt> 
<dd>Set the camera shutter speed. Units can be specified in microseconds or in traditional form like &quot;1/250&quot;. Valid interval depends on the model. If a value outside the interval is specified, the camera will set the speed to the nearest margin of the valid interval. Special speed value <b>auto</b> will set automatic shutter. Note that this only works while the camera is connected to the host, and automatically turns the flash off. While disconnected, shutter speed is always set automatically.  </dd> 
<dt><b>aperture Auto | Lo | Med | Hi</b></dt> 
<dd>Set the lense aperture on models that support it.  </dd> 
<dt><b>flash Auto | Force | Off | AntiRedeye | SlowSync</b></dt> 
<dd>Set the camera flash mode.  </dd> 
<dt><b>id &lt;string&gt;</b></dt> 
<dd>Set the camera identifier string that is included inside the JPEG files produced. Only few models support this.  </dd> 
<dt><b>autoshut-host &lt;seconds&gt;</b></dt> 
<dd>Automatically shut off the camera after that many seconds of inactivity while connected to the computer (on the host).  </dd> 
<dt><b>autoshut-field &lt;seconds&gt;</b></dt> 
<dd>Automatically shut off the camera after that many seconds of inactivity while disconnected from the computer (in the field).  </dd> 
<dt><b>lcd-autoshut &lt;seconds&gt;</b></dt> 
<dd>Automatically shut off the LCD monitor after that many seconds of inactivity.  </dd> 
<dt><b>lcd-brightness &lt;value&gt;</b></dt> 
<dd>Set LCD brightness to the value (valid values are 1 to 7).  </dd> 
<dt><b>focus Macro | Normal | Infinity</b></dt> 
<dd>Set the lens focusing mode. As far as I can tell, on fixed focus models macro only means force minimum aperture, not change the focal length. Only has effect in the same invocation with &quot;snapshot&quot; command.  </dd> 
<dt><b>adjust Normal | Contrast+ | Contrast- | Brightness+ | Brightness-</b></dt> 
<dd>Set adjustment of picture brightness/contrast.  </dd> 
<dt><b>metering Center-weighted | Spot | Matrix</b></dt> 
<dd>Set auto exposure metering mode.  </dd> 
<dt><b>whitebalance Normal | Sunny | Incandescent | Fluorescent | Flash | Preset | Cloudy</b></dt> 
<dd>Set white balance.  </dd> 
<dt><b>color On | Off</b></dt> 
<dd>Set color or B/W mode.  </dd> 
<dt><b>dzoom On | Off | &lt;number&gt;</b></dt> 
<dd>Set digital zoom on or off. Note that it <i>may</i> only work if low resolution was set prior to turning on digital zoom, and only have effect in the same invocation with &quot;snapshot&quot; command. Numeric values have model-dependant meaning.  </dd> 
<dt><b>zoom &lt;mm&gt;</b></dt> 
<dd>Set optical zoom value on models that support it.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>% photopc query</p>
<p>% photopc -f &quot;image%H:%M:%S&quot; eraseall snapshot image 1 .</p>
 <h2>OTHER NOTES</h2>
<p>The latest version of this tool can be found at http://photopc.sourceforge.net/</p>
<p>Trademarks are properties of their respective owners.</p>
 <h2>KNOWN BUGS</h2>
<p>On some models, powersaving timeouts are measured not in seconds but in 1/10 sec units. The program reports them as in seconds.</p>
<p>Llist command relies on the format of thumbnail image that does not contain necessary information on some models (e.g. Nikon CP 900), this command does not work for these models. List command, on the contrary, do not display useful data on models that do not return it in the register 47 (e.g. Agfa 780).</p>
<p>The program is known to have some timing problems talking to Nikon CP900 when the camera is &quot;napping&quot; in powersaving mode. Until the problem is solved, a workaround is to run the program this way:</p>
<p><b>$ photopc &amp;&amp; photopc</b> <i>&lt;command list&gt;</i></p>
<p>Nikon seem to have some other problems too, especially when doing &quot;actions&quot; (e.g. snapshots, erase).</p>
<p>Another Nikon problem: if 32Mb (or bigger?) memry card is inserted, the program cannot get the number of frames taken, and if &quot;all&quot; or &quot;NN-last&quot; range is specified for downloading, the program fails. Specify explicit range of frames. Also, with any card, number of frames taken is not updated immediately after the &quot;snapshot&quot; command (the same has been reported for other models). If you find how to find the correct number of frames, please let me know.</p>
 <h2>COPYRIGHT</h2>
<p>The program is copyrighted by Eugene G. Crosser &lt;crosser@average.org&gt; and freely distributable. See README file for detailes. DOS and Windows support copyright Bruce D. Lightner &lt;lightner@lightner.net&gt;</p>
 <h2>CREDITS</h2>
<p>The man page was originally written by Jeff Tranter &lt;jeff_tranter@pobox.com&gt;, who also contributed a few bugfixes. Some information about the serial protocol obtained from Jun-ichiro &quot;itojun&quot; Itoh &lt;itojun@itojun.org&gt;, Thierry Bousch &lt;bousch%linotte.uucp@topo.math.u-psud.fr&gt; and other contributors.</p>
 <h2>SEE ALSO</h2>
<p>epinfo(1), <a href="/docs/linux/man/3-strftime/">strftime</a>(3), protocol description (protocol.htm in the source distribution).</p>
