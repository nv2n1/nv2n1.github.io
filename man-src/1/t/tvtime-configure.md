---
title: "tvtime-configure(1)"
name: "tvtime-configure"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tvtime-configure/"
description: "tvtime-configure – change settings in the tvtime configuration file"
---

<p>tvtime-configure – change settings in the <b>tvtime</b> configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>tvtime-configure [ OPTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>tvtime-configure</b> allows a user to set configuration settings for <b>tvtime</b> without starting the application. This is useful for installation programs such as debconf to let them configure tvtime without having to write a parser for the configuration file. The command line options are a subset of those for <b>tvtime</b> itself.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --widescreen</b></dt> 
<dd>This option starts <b>tvtime</b> in 16:9 aspect ratio mode.  </dd> 
<dt><b>-A, --nowidescreen</b></dt> 
<dd>This option starts <b>tvtime</b> in 4:3 aspect ratio mode.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage information.  </dd> 
<dt><b>-m, --fullscreen</b></dt> 
<dd>Start <b>tvtime</b> in fullscreen mode.  </dd> 
<dt><b>-M, --window</b></dt> 
<dd>Start <b>tvtime</b> in windowed mode.  </dd> 
<dt><b>-p, --fspos=POS</b></dt> 
<dd>Set the fullscreen window position. Use this if you have a projector to help <b>tvtime</b> fit properly onto your screen. <table> <tr> <td>•</td> <td>top</td> </tr> <tr> <td>•</td> <td>bottom</td> </tr> <tr> <td>•</td> <td>centre (default)</td> </tr> </table>  </dd> 
<dt><b>-F, --configfile=FILE</b></dt> 
<dd>Additional config file to load settings from.  </dd> 
<dt><b>-H, --height=HEIGHT</b></dt> 
<dd>Sets the height of the output window to start up at in scanlines. The default output window size is <i>576</i> scanlines.  </dd> 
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
<dd>The channels you are receiving with the tuner (defaults to <i>us-cable</i>). Valid values are: <table> <tr> <td>•</td> <td>us-cable</td> </tr> <tr> <td>•</td> <td>us-broadcast</td> </tr> <tr> <td>•</td> <td>japan-cable</td> </tr> <tr> <td>•</td> <td>japan-broadcast</td> </tr> <tr> <td>•</td> <td>europe</td> </tr> <tr> <td>•</td> <td>australia</td> </tr> <tr> <td>•</td> <td>australia-optus</td> </tr> <tr> <td>•</td> <td>newzealand</td> </tr> <tr> <td>•</td> <td>france</td> </tr> <tr> <td>•</td> <td>russia</td> </tr> </table>  </dd> 
<dt><b>-R, --priority=PRI</b></dt> 
<dd>Sets the process priority (see <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1)) that tvtime should be run at.  </dd> 
<dt><b>-t, --xmltv=FILE</b></dt> 
<dd>Reads XMLTV listings from the given file to display on the OSD. Channels are looked up based on their name, and <b>tvtime</b> will display the show title, sub-title and show description on the OSD.  </dd> 
<dt><b>-l, --xmltvlanguage=LANG</b></dt> 
<dd>Use XMLTV data in given language, if available. Languages are represented by their two-letter language code (for example, &quot;de&quot; for German). The default language used in the file will be used if this is unset or set to &quot;none&quot;  </dd> 
<dt><b>-x, --mixer=DEVICE[:CH]</b></dt> 
<dd>The mixer device and channel for the volume controls. (defaults to <i>/dev/mixer:line</i>). Valid channels are: <table> <tr> <td>•</td> <td>vol</td> </tr> <tr> <td>•</td> <td>bass</td> </tr> <tr> <td>•</td> <td>treble</td> </tr> <tr> <td>•</td> <td>synth</td> </tr> <tr> <td>•</td> <td>pcm</td> </tr> <tr> <td>•</td> <td>speaker</td> </tr> <tr> <td>•</td> <td>line</td> </tr> <tr> <td>•</td> <td>mic</td> </tr> <tr> <td>•</td> <td>cd</td> </tr> <tr> <td>•</td> <td>mix</td> </tr> <tr> <td>•</td> <td>pcm2</td> </tr> <tr> <td>•</td> <td>rec</td> </tr> <tr> <td>•</td> <td>igain</td> </tr> <tr> <td>•</td> <td>ogain</td> </tr> <tr> <td>•</td> <td>line1</td> </tr> <tr> <td>•</td> <td>line2</td> </tr> <tr> <td>•</td> <td>line3</td> </tr> <tr> <td>•</td> <td>dig1</td> </tr> <tr> <td>•</td> <td>dig2</td> </tr> <tr> <td>•</td> <td>dig3</td> </tr> <tr> <td>•</td> <td>phin</td> </tr> <tr> <td>•</td> <td>phout</td> </tr> <tr> <td>•</td> <td>video</td> </tr> <tr> <td>•</td> <td>radio</td> </tr> <tr> <td>•</td> <td>monitor</td> </tr> </table>   </dd>
</dl> <h2>AUTHORS</h2>
<p>Billy Biggs.</p>
 <h2>SEE ALSO</h2>
<p><b>tvtime</b>(1), <i>tvtime.xml</i>(5),</p>
