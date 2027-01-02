---
title: "tvtime.xml(5)"
name: "tvtime-xml"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tvtime-xml/"
description: "tvtime.xml – tvtime configuration file"
---

<p>tvtime.xml – tvtime configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>~/.tvtime/tvtime.xml
/etc/tvtime/tvtime.xml</code></pre><h2>DESCRIPTION</h2>
<p>The <i>tvtime.xml</i> file is the main configuration file for <b>tvtime</b>. It contains all of the default settings and key bindings. The <i>tvtime.xml</i> file is updated by <b>tvtime</b> at runtime, to store settings across sessions. For this reason, you should not edit the <i>tvtime.xml</i> file while <b>tvtime</b> is running, as your changes may be overwritten.</p>
<p>The global syntax is as follows:</p>
<p> <br/> &lt;?xml version=&quot;1.0&quot;?&gt; <br/> &lt;!DOCTYPE tvtime PUBLIC &quot;-//tvtime//DTD tvtime 1.0//EN&quot; <br/> &quot;http://tvtime.sourceforge.net/DTD/tvtime1.dtd&quot;&gt; <br/> &lt;tvtime xmlns=&quot;http://tvtime.sourceforge.net/DTD/&quot;&gt; <br/> &lt;/tvtime&gt;</p>
<p>You can find the DTD and other information about the XML configuration files at <a href="http://tvtime.sourceforge.net/DTD/">http://tvtime.sourceforge.net/DTD/</a></p>
 <h2>OPTIONS</h2>
<p><b>tvtime</b> supports a multitude of options. The &lt;option&gt; tag should be contained within a &lt;tvtime&gt; tag.</p>
<p>The following is a list of options and their default values, along with a description of what the option does.</p>

<dl> 
<dt>&lt;option name=&quot;Verbose&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>The verbose setting indicates that we should print full informational and warning messages to stderr while running <b>tvtime</b>. Otherwise, only fatal errors will be printed to the output.  </dd> 
<dt>&lt;option name=&quot;V4LDevice&quot; value=&quot;/dev/video0&quot;/&gt;</dt> 
<dd>This sets the default capture device to use.  </dd> 
<dt>&lt;option name=&quot;V4LInput&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>This sets the default capture card input to be opened by <b>tvtime</b>. For example, for my WinTV card has the tuner as source <i>0</i>, and its composite input as source <i>1</i>. Sources can be changed at runtime using the <b>toggle_input</b> command, which is key command “i” by default.  </dd> 
<dt>&lt;option name=&quot;Norm&quot; value=&quot;NTSC&quot;/&gt;</dt> 
<dd>This sets the default TV norm. Valid options are: <table> <tr> <td>•</td> <td>NTSC</td> </tr> <tr> <td>•</td> <td>NTSC-JP</td> </tr> <tr> <td>•</td> <td>SECAM</td> </tr> <tr> <td>•</td> <td>PAL</td> </tr> <tr> <td>•</td> <td>PAL-Nc</td> </tr> <tr> <td>•</td> <td>PAL-M</td> </tr> <tr> <td>•</td> <td>PAL-N</td> </tr> <tr> <td>•</td> <td>PAL-60</td> </tr> </table>  </dd> 
<dt>&lt;option name=&quot;SaveAndRestorePictureSettings&quot; value=&quot;1&quot;/&gt;</dt> 
<dd>This option indicates whether <b>tvtime</b> should enable its own saving and restoring of picture settings, both on startup and per channel change.  </dd> 
<dt>&lt;option name=&quot;AudioMode&quot; value=&quot;stereo&quot;/&gt;</dt> 
<dd><b>This option saves the last used audio mode. This will be used to</b> remember which audio mode to select when the application is next started. Valid options here are &quot;mono&quot;, &quot;stereo&quot;, &quot;lang1&quot;, &quot;lang2&quot; or &quot;sap&quot;.  </dd> 
<dt>&lt;option name=&quot;AudioBoost&quot; value=&quot;-1&quot;/&gt;</dt> 
<dd><b>This option sets the audio boost. This is a percentage for how</b> much to set the volume coming out of the capture card. By default, tvtime does not set the audio at all. However, because the volume sometimes does not have a sane default, or is reset by other applications, you can use this value to have it always set to your favorite volume. Use -1 to have tvtime not touch the volume.  </dd> 
<dt>&lt;option name=&quot;ShowCC&quot; value=&quot;0&quot;/&gt;</dt> 
<dd><b>This option saves the state of closed caption decoding. Closed</b> captions are an NTSC-specific text version of the audio for the hearing impaired.  </dd> 
<dt>&lt;option name=&quot;ColourInvert&quot; value=&quot;0&quot;/&gt;</dt> 
<dd><b>This value saves the on-off state of the colour invert filter across</b> sessions.  </dd> 
<dt>&lt;option name=&quot;MirrorInput&quot; value=&quot;0&quot;/&gt;</dt> 
<dd><b>This value saves the on-off state of the mirror filter across sessions.</b>  </dd> 
<dt>&lt;option name=&quot;Frequencies&quot; value=&quot;US-Cable&quot;/&gt;</dt> 
<dd>This sets the default frequency table to use for any tuners found. Possibilities are: <table> <tr> <td>•</td> <td>us-cable</td> </tr> <tr> <td>•</td> <td>us-broadcast</td> </tr> <tr> <td>•</td> <td>japan-cable</td> </tr> <tr> <td>•</td> <td>japan-broadcast</td> </tr> <tr> <td>•</td> <td>europe</td> </tr> <tr> <td>•</td> <td>australia</td> </tr> <tr> <td>•</td> <td>australia-optus</td> </tr> <tr> <td>•</td> <td>newzealand</td> </tr> <tr> <td>•</td> <td>france</td> </tr> <tr> <td>•</td> <td>russia</td> </tr> </table>  </dd> 
<dt>&lt;option name=&quot;NTSCCableMode&quot; value=&quot;Standard&quot;/&gt;</dt> 
<dd>There are two special NTSC cable standards in the US: IRC and HRC. In IRC, channels 5 and 6 are on different frequencies, and HRC mode shifts all frequencies up by 1.25MHz (and is also weird on channels 5 and 6). Use this option to set the cable mode to <i>Standard</i>, <i>IRC</i>, or <i>HRC</i>. It is very rare that you will see cable systems that use IRC or HRC cable.   </dd> 
<dt>&lt;option name=&quot;CheckForSignal&quot; value=&quot;1&quot;/&gt;</dt> 
<dd>Toggle whether <b>tvtime</b> should check if there is a signal present when changing channels etc. If your card doesn't suck, you shouldn't need to shut this off. Disabling this feature will also disable the channel scanner.  </dd> 
<dt>&lt;option name=&quot;InputWidth&quot; value=&quot;720&quot;/&gt;</dt> 
<dd>This sets how many pixels per scanline to request from the capture card. A higher setting gives better quality, while a lower setting means we do less work, and so <b>tvtime</b> will run faster. If you have a slower CPU (like, less than 500Mhz or so), maybe values of <i>480</i> or <i>400</i> might suit you best. For best quality, choose a high value like <i>720</i> or <i>768</i>. Most capture cards cannot sample higher than <i>768</i> pixels per scanline.  </dd> 
<dt>&lt;option name=&quot;XMLTVFile&quot; value=&quot;none&quot;/&gt;</dt> 
<dd>Set this to a filename to get show listings from an xmltv file. Set to &quot;none&quot; if you do not wish to use xmltv.  </dd> 
<dt>&lt;option name=&quot;XMLTVLanguage&quot; value=&quot;none&quot;/&gt;</dt> 
<dd>Set this to a two-letter language code to set the language to use for entries in the XMLTV file (for example, use &quot;de&quot; for German). Set to &quot;none&quot; if you wish to use the default language of the file.  </dd> 
<dt>&lt;option name=&quot;UseXDS&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>Set this to <i>1</i> to enable XDS channel information decoding. This option is specific to NTSC regions. XDS is used to send information about the channel including the network name and call letters, and sometimes information about the current show.  </dd> 
<dt>&lt;option name=&quot;VBIDevice&quot; value=&quot;/dev/vbi0&quot;/&gt;</dt> 
<dd>This sets which device to use for VBI decoding.  </dd> 
<dt>&lt;option name=&quot;MixerDevice&quot; value=&quot;/dev/mixer:line&quot;/&gt;</dt> 
<dd>This sets the mixer device and channel to use. The format is device name:channel name for OSS mixer (e.g., &quot;/dev/mixer:Line&quot;) or device/channel for ALSA (e.g., &quot;hw:0/CD&quot;). <p>Valid OSS channels are:</p> <p><i>vol</i>, <i>bass</i>, <i>treble</i>, <i>synth</i>, <i>pcm</i>, <i>speaker</i>, <i>line</i>, <i>mic</i>, <i>cd</i>, <i>mix</i>, <i>pcm2</i>, <i>rec</i>, <i>igain</i>, <i>ogain</i>, <i>line1</i>, <i>line2</i>, <i>line3</i>, <i>dig1</i>, <i>dig2</i>, <i>dig3</i>, <i>phin</i>, <i>phout</i>, <i>video</i>, <i>radio</i>, <i>monitor</i></p>  </dd> 
<dt>&lt;option name=&quot;SquarePixels&quot; value=&quot;1&quot;/&gt;</dt> 
<dd>Disabling this option tells tvtime to use the X server DPI to determine pixel shape. By default, tvtime assumes pixels are square. Set this to 0 if you have a 4:3 monitor but run it at 1280x1024 and want tvtime to do the right thing.  </dd> 
<dt>&lt;option name=&quot;Widescreen&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>This option enables 16:9 aspect ratio mode by default on startup.  </dd> 
<dt>&lt;option name=&quot;WindowGeometry&quot; value=&quot;0x576&quot;/&gt;</dt> 
<dd>Sets the geometry of the window. A width value of 0 signifies that the appropriate width for the given height will be used. For 4:3 content on a square pixel display, this defaults to a 768×<i>576</i> window.  </dd> 
<dt>&lt;option name=&quot;Overscan&quot; value=&quot;0.0&quot;/&gt;</dt> 
<dd>This sets the percent of the sides to leave to the overscan, that is, don't show them at all. Safe action area on a television is 10% in the overscan, but that's a bit restrictive. If you want <b>tvtime</b> to look like a TV, a good value would be about 6–8%. The value is in percent, so for 8%, use <i>8.0</i>.  </dd> 
<dt>&lt;option name=&quot;Fullscreen&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>Set this to <i>1</i> to have <b>tvtime</b> start in fullscreen mode. This setting is set at runtime so that when you quit <b>tvtime</b> in fullscreen, starting it again will start back in fullscreen mode.  </dd> 
<dt>&lt;option name=&quot;AlwaysOnTop&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>Set this to <i>1</i> to have <b>tvtime</b> start in always-on-top mode under supporting window managers. This setting is set at runtime so that when you quit <b>tvtime</b> in always-on-top mode, starting it again will start back in always-on-top mode.  </dd> 
<dt>&lt;option name=&quot;FullscreenPosition&quot; value=&quot;Centre&quot;/&gt;</dt> 
<dd>Sets the position of the output when in fullscreen mode: <i>top,</i> <i>bottom</i> or <i>centre.</i> When set to <i>top,</i> <b>tvtime</b> in fullscreen will place its output at the top of the screen. Use if you have a projector to help <b>tvtime</b> fit properly onto your screen.  </dd> 
<dt>&lt;option name=&quot;FramerateMode&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>This sets the framerate of the output from <b>tvtime</b>.</dd>
</dl> <dl> 
<dt><i>0</i></dt> 
<dd>Full framerate mode, every field is deinterlaced. 59.94fps for NTSC, 50fps for PAL.  </dd> 
<dt><i>1</i></dt> 
<dd>Half framerate mode, deinterlace every top field to a frame (TFF). 29.97fps for NTSC, 25fps for PAL.  </dd> 
<dt><i>2</i></dt> 
<dd>Half framerate mode, deinterlace every bottom field to a frame (BFF). 29.97fps for NTSC, 25fps for PAL.</dd>
<dd>The two half framerate modes are useful for progressive content from video game consoles. Use weave and select either TFF or BFF, whichever does not exhibit interlace effects.  </dd></dl>
<dl> 
<dt>&lt;option name=&quot;QuietScreenshots&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>When this option is turned on, screenshots will not announce themselves on the OSD. This is useful if you intend to take a lot of screenshots, and don't want the text to interrupt your TV watching or appear in other screenshots.  </dd> 
<dt>&lt;option name=&quot;ProcessPriority&quot; value=&quot;-10&quot;/&gt;</dt> 
<dd>Sets the default process priority. By default, <b>tvtime</b> tries to set itself at a priority of <i>–10</i> which higher than normal applications. Acceptable values are from <i>–20</i> to <i>20</i>, with lower values meaning higher priority.  </dd> 
<dt>&lt;option name=&quot;TimeFormat&quot; value=&quot;%X&quot;/&gt;</dt> 
<dd>Sets the time format to be used in the <b>tvtime</b> on-screen display. The format is a string in the same format as <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). The default is to use the time format of your locale.  </dd> 
<dt>&lt;option name=&quot;ScreenShotDir&quot; value=&quot;~&quot;/&gt;</dt> 
<dd>This is the default directory in which screenshots are placed. The default is to save them into the user's home directory.  </dd> 
<dt>&lt;option name=&quot;ChannelTextFG&quot; value=&quot;0xFFFFFF00&quot;/&gt;</dt> 
 
<dt>&lt;option name=&quot;OtherTextFG&quot; value=&quot;0xFFF5DEB3&quot;/&gt;</dt> 
<dd>These options set the ARGB colours used for the text in the on-screen display. The default for the channel name is “yellow” (<i>0xffffff00</i>), and the default for the surrounding text is “wheat” (<i>0xfff5deb3</i>). The colour format can be hexadecimal or decimal. If the alpha channel is not specified the default is “opaque” (<i>255</i>).  </dd>
</dl> <dl> 
<dt>Examples:</dt> 
<dd><i>0xffaadd</i>, <i>0xff0000ff</i>, <i>0xff</i>, <i>0xffff</i>, <i>255 255 0</i>, <i>0</i>, <i>16777215</i>.</dd>
</dl> 
<dl> 
<dt>&lt;option name=&quot;UnmuteVolume&quot; value=&quot;-1&quot;/&gt;</dt> 
<dd>This setting saves the volume before muting across tvtime sessions. You should not ever need to set this yourself.  </dd> 
<dt>&lt;option name=&quot;Muted&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>This setting saves whether or not tvtime was muted when it was last exited. You should not ever need to set this yourself.  </dd> 
<dt>&lt;option name=&quot;MuteOnExit&quot; value=&quot;0&quot;/&gt;</dt> 
<dd>This setting controls whether tvtime should mute its mixer device on exit. Use this to work around noisy capture cards.  </dd> 
<dt>&lt;option name=&quot;ShowTaglines&quot; value=&quot;1&quot;/&gt;</dt> 
<dd>This setting controls whether tvtime should show the silly taglines in the window title bar. Set to 0 to shut them off.  </dd> 
<dt>&lt;option name=&quot;PrevChannel&quot; value=&quot;2&quot;/&gt;</dt> 
<dd>This setting is saved at runtime to remember the previous channel.  </dd> 
<dt>&lt;option name=&quot;Channel&quot; value=&quot;2&quot;/&gt;</dt> 
<dd>This setting is saved at runtime to remember the current channel.  </dd> 
<dt>&lt;option name=&quot;DeinterlaceMethod&quot; value=&quot;AdaptiveAdvanced&quot;/&gt;</dt> 
<dd>This setting is saved at runtime to remember the deinterlacer used. <p>Supported deinterlacers are:</p> </dd>
</dl> <dl> 
<dt><i>TelevisionFull</i></dt> 
<dd>Television: Full Resolution</dd> 
<dt><i>TelevisionHalf</i></dt> 
<dd>Television: Half Resolution</dd> 
<dt><i>BlurVertical</i></dt> 
<dd>Blur: Vertical</dd> 
<dt><i>BlurTemporal</i></dt> 
<dd>Blur: Temporal</dd> 
<dt><i>AdaptiveSearch</i></dt> 
<dd>Motion Adaptive: Motion Search</dd> 
<dt><i>AdaptiveAdvanced</i></dt> 
<dd>Motion Adaptive: Advanced Detection</dd> 
<dt><i>AdaptiveSimple</i></dt> 
<dd>Motion Adaptive: Simple Detection</dd> 
<dt><i>ProgressiveTFF</i></dt> 
<dd>Progressive: Top Field First</dd> 
<dt><i>ProgressiveBFF</i></dt> 
<dd>Progressive: Bottom Field First</dd>
</dl>  <h2>BINDINGS</h2>
<p>Key presses and mouse button clicks can be mapped to <b>tvtime</b> commands. For a description of each command, see <b>tvtime-command</b>(1).</p>
<p>Multiple keys and mouse buttons may be bound to the same command. For convenience, <b>tvtime</b> supplies aliases for special keys. The special keys known to <b>tvtime</b> are:</p>
<p><i>Up</i>, <i>Down</i>, <i>Left</i>, <i>Right</i>, <i>Insert</i>, <i>Home</i>, <i>End</i>,R <i>PageUp</i>, <i>PageDown</i>, <i>F1</i>, <i>F2</i>, <i>F3</i>, <i>F4</i>, <i>F5</i>, <i>F6</i>, <i>F7</i>, <i>F8</i>, <i>F9</i>, <i>F10</i>, <i>F11</i>, <i>F12</i>, <i>F13</i>, <i>F14</i>, <i>F15</i>, <i>Backspace</i>, <i>Escape</i>, <i>Enter</i>, <i>Print</i>, <i>Menu</i></p>
<p>An example key binding would be for the command <i>CHANNEL_INC</i>. In this case, we have two keys (<i>Up</i> and <i>k</i>) bound to the command as well as a mouse button (<i>4</i>).</p>
<p> <br/> &lt;bind command=&quot;channel_inc&quot;&gt; <br/> &lt;keyboard key=&quot;up&quot;/&gt; <br/> &lt;keyboard key=&quot;k&quot;/&gt; <br/> &lt;mouse button=&quot;4&quot;/&gt; <br/> &lt;/bind&gt;</p>
<p>Some commands can take arguments, for example, the <i>SCREENSHOT</i> command can take an argument for the filename. Arguments can be given to a key binding as follows:</p>
<p> <br/> &lt;bind command=&quot;screenshot&quot; argument=&quot;/tmp/last-screenshot.png&quot;&gt; <br/> &lt;keyboard key=&quot;s&quot;/&gt; <br/> &lt;/bind&gt;</p>
 <h2>AUTHOR</h2>
<p>Billy Biggs.</p>
 <h2>SEE ALSO</h2>
<p><b>tvtime</b>(1), <b>tvtime-configure</b>(1), <b>tvtime-command</b>(1), <b>tvtime-scanner</b>(1), <i>stationlist.xml</i>(5).</p>
