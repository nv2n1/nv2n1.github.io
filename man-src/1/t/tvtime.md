---
title: "tvtime(1)"
name: "tvtime"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tvtime/"
description: "tvtime – a high quality television application"
---

<p>tvtime – a high quality television application</p>
 <h2>SYNOPSIS</h2>
<pre><code>tvtime [ OPTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>tvtime</b> is a high quality television application for use with video capture cards. <b>tvtime</b> processes the input from a capture card and displays it on a computer monitor or projector.</p>
<p><b>tvtime</b> supports:</p>

<ul> <li>Deinterlaced output at full interlaced rate of 59.94 frames per second for NTSC source, or 50 frames per second for PAL sources. This gives smoothness of motion and high visual quality.  </li> <li>Multiple deinterlacing algorithms for finding the optimal mode for the video content and available processor speed.  </li> <li>16:9 aspect ratio mode for the highest available resolution when processing input from an external DVD player or digital satellite receiver.  </li> <li>A super-slick on-screen-display for the complete television experience, with a featureful menu system.  </li>
</ul> <h2>USAGE</h2>
<p>Here are the core set of key bindings you want to learn for using tvtime:</p>
 <dl> 
<dt><i>Escape or q</i></dt> 
<dd>Quit</dd> 
<dt><i>F1 or tab</i></dt> 
<dd>Show menu</dd> 
<dt><i>up/down</i></dt> 
<dd>Change channels</dd> 
<dt><i>0-9 and Enter</i></dt> 
<dd>Change channels</dd> 
<dt><i>Backspace</i></dt> 
<dd>Jump to previous channel</dd> 
<dt><i>i</i></dt> 
<dd>Change input</dd> 
<dt><i>m</i></dt> 
<dd>Mute</dd> 
<dt><i>+/- or left/right</i></dt> 
<dd>Volume control</dd> 
<dt><i>f</i></dt> 
<dd>Fullscreen</dd> 
<dt><i>s</i></dt> 
<dd>Take a screenshot</dd> 
<dt><i>Enter</i></dt> 
<dd>Display info</dd> 
<dt><i>d</i></dt> 
<dd>Display debug statistics</dd>
</dl> <p>Here are some advanced keys. These features are all configurable via the menu, but some of these may be useful if you use the features often:</p>
 <dl> 
<dt><i>e</i></dt> 
<dd>Toggle audio mode (stereo/mono/SAP)</dd> 
<dt><i>v</i></dt> 
<dd>Toggle always-on-top with supporting window managers</dd> 
<dt><i>F5/F6/F7</i></dt> 
<dd>Picture settings</dd> 
<dt><i>Space</i></dt> 
<dd>Restore default picture settings</dd> 
<dt><i>/</i></dt> 
<dd>Resize the window to match the content inside it (after applying a matte or switching to 16:9 mode)</dd> 
<dt><i>c</i></dt> 
<dd>Toggle closed caption decoding (NTSC only)</dd>
</dl>  <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --widescreen</b></dt> 
<dd>This option starts <b>tvtime</b> in 16:9 aspect ratio mode.  </dd> 
<dt><b>-A, --nowidescreen</b></dt> 
<dd>This option starts <b>tvtime</b> in 4:3 aspect ratio mode.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage information.  </dd> 
<dt><b>-k, --slave</b></dt> 
<dd>Disables keyboard input in <b>tvtime</b> for slave mode. Slave mode was added for integration with PVR applications like <b>freevo</b> or <b>mythtv</b>, so that <b>freevo</b> can handle keyboard input while <b>tvtime</b> is running. In slave mode, keystrokes are ignored but they are printed to standard output, and commands are read from standard input in the same syntax as <b>tvtime-command</b>.  </dd> 
<dt><b>-m, --fullscreen</b></dt> 
<dd>Start <b>tvtime</b> in fullscreen mode.  </dd> 
<dt><b>-M, --window</b></dt> 
<dd>Start <b>tvtime</b> in windowed mode.  </dd> 
<dt><b>-s, --showdrops</b></dt> 
<dd>Print frame skip information (for debugging).  </dd> 
<dt><b>-S, --saveoptions</b></dt> 
<dd>Save command line options to the config file. This will save the V4L device, VBI device, input number, norm, frequency, startup fullscreen setting, aspect ratio, verbose mode, and output window height.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>The verbose setting indicates that we should print full informational and warning messages to standard error while running <b>tvtime</b>. Otherwise, only critical errors will be printed to the output.  </dd> 
<dt><b>-F, --configfile=FILE</b></dt> 
<dd>Additional config file to load settings from.  </dd> 
<dt><b>-g, --geometry=GEOMETRY</b></dt> 
<dd>Sets the geometry of the window, for example, 400x300 for a window 400 pixels wide and 300 pixels tall. A width value of 0 signifies that the appropriate width for the given height will be used. For 4:3 content on a square pixel display, this defaults to a 768×<i>576</i> window.  </dd> 
<dt><b>-I, --inputwidth=SAMPLING</b></dt> 
<dd>V4L input scanline sampling (defaults to <i>720</i>. This sets how many pixels per scanline to request from the capture card. A higher setting gives better quality, while a lower setting means we do less work, and so <b>tvtime</b> will run faster. If you have a slower CPU (like, less than 500Mhz or so), maybe values of <i>480</i> or <i>400</i> might suit you best. For best quality, choose a high value like <i>720</i> or <i>768</i>. Many capture cards cannot sample higher than <i>768</i> pixels per scanline.  </dd> 
<dt><b>-d, --device=NAME</b></dt> 
<dd>video4linux device to use (defaults to <i>/dev/video0</i>).  </dd> 
<dt><b>-b, --vbidevice=DEVICE</b></dt> 
<dd>VBI device to use (defaults to <i>/dev/vbi0</i>).  </dd> 
<dt><b>-i, --input=INPUTNUM</b></dt> 
<dd>video4linux input number (defaults to <i>0</i>). Cards commonly have a bunch of sources, for example, on my WinTV card, <i>source 0</i> is my tuner and <i>source 1</i> is the composite input.  </dd> 
<dt><b>-c, --channel=CHANNEL</b></dt> 
<dd>On startup, <b>tvtime</b> will tune to the given channel. Otherwise, the channels from the config file will be used.  </dd> 
<dt><b>-n, --norm=NORM</b></dt> 
<dd>The mode to set the tuner to (defaults to <i>NTSC</i>). Valid modes are: <table> <tr> <td>•</td> <td>NTSC</td> </tr> <tr> <td>•</td> <td>PAL</td> </tr> <tr> <td>•</td> <td>SECAM</td> </tr> <tr> <td>•</td> <td>PAL-NC</td> </tr> <tr> <td>•</td> <td>PAL-M</td> </tr> <tr> <td>•</td> <td>PAL-N</td> </tr> <tr> <td>•</td> <td>NTSC-JP</td> </tr> </table>  </dd> 
<dt><b>-f, --frequencies=NAME</b></dt> 
<dd>The channels you are receiving with the tuner (defaults to <i>us-cable</i>). Valid values are: <table> <tr> <td>•</td> <td>us-cable</td> </tr> <tr> <td>•</td> <td>us-broadcast</td> </tr> <tr> <td>•</td> <td>japan-cable</td> </tr> <tr> <td>•</td> <td>japan-broadcast</td> </tr> <tr> <td>•</td> <td>europe</td> </tr> <tr> <td>•</td> <td>australia</td> </tr> <tr> <td>•</td> <td>australia-optus</td> </tr> <tr> <td>•</td> <td>newzealand</td> </tr> <tr> <td>•</td> <td>france</td> </tr> <tr> <td>•</td> <td>russia</td> </tr> <tr> <td>•</td> <td>custom (first run 'tvtime-scanner')</td> </tr> </table>  </dd> 
<dt><b>-t, --xmltv=FILE</b></dt> 
<dd>Reads XMLTV listings from the given file to display on the OSD. Channels are looked up based on their name, and <b>tvtime</b> will display the show title, sub-title and show description on the OSD.  </dd> 
<dt><b>-l, --xmltvlanguage=LANG</b></dt> 
<dd>Use XMLTV data in given language, if available. Languages are represented by their two-letter language code (for example, &quot;de&quot; for German). The default language used in the file will be used if this is unset or set to &quot;none&quot;   </dd> 
<dt><b>-X, --display=DISPLAY</b></dt> 
<dd>Uses the given X display to connect to.  </dd> 
<dt><b>-x, --mixer=DEVICE[:CH]</b></dt> 
<dd>The mixer device and channel for the volume controls. (defaults to <i>/dev/mixer:line</i>). Valid channels are: <table> <tr> <td>•</td> <td>vol</td> </tr> <tr> <td>•</td> <td>bass</td> </tr> <tr> <td>•</td> <td>treble</td> </tr> <tr> <td>•</td> <td>synth</td> </tr> <tr> <td>•</td> <td>pcm</td> </tr> <tr> <td>•</td> <td>speaker</td> </tr> <tr> <td>•</td> <td>line</td> </tr> <tr> <td>•</td> <td>mic</td> </tr> <tr> <td>•</td> <td>cd</td> </tr> <tr> <td>•</td> <td>mix</td> </tr> <tr> <td>•</td> <td>pcm2</td> </tr> <tr> <td>•</td> <td>rec</td> </tr> <tr> <td>•</td> <td>igain</td> </tr> <tr> <td>•</td> <td>ogain</td> </tr> <tr> <td>•</td> <td>line1</td> </tr> <tr> <td>•</td> <td>line2</td> </tr> <tr> <td>•</td> <td>line3</td> </tr> <tr> <td>•</td> <td>dig1</td> </tr> <tr> <td>•</td> <td>dig2</td> </tr> <tr> <td>•</td> <td>dig3</td> </tr> <tr> <td>•</td> <td>phin</td> </tr> <tr> <td>•</td> <td>phout</td> </tr> <tr> <td>•</td> <td>video</td> </tr> <tr> <td>•</td> <td>radio</td> </tr> <tr> <td>•</td> <td>monitor</td> </tr> </table>   </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/tvtime/tvtime.xml</i> <br/> <i>$HOME/.tvtime/tvtime.xml</i> <br/> <i>$HOME/.tvtime/stationlist.xml</i> <br/> <i>/var/run/tvtime/TV-*/tvtimefifo</i></p>
 <h2>AUTHORS</h2>
<p>Billy Biggs, Doug Bell, Alexander S. Belov, Achim Schneider, David I. Lehn, Paul Jara, Robert Högberg, Craig Dooley, Bart Dorsey, Nicolas Boos, Simon Law, Mark Trolley, Joachim Koenig, Stewart Allen, Justin A, Brian Goines, Krister Lagerstrom.</p>
 <h2>SEE ALSO</h2>
<p><b>tvtime-command</b>(1), <b>tvtime-configure</b>(1), <b>tvtime-scanner</b>(1), <i>tvtime.xml</i>(5), <i>stationlist.xml</i>(5).</p>
