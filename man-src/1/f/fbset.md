---
title: "fbset(1)"
name: "fbset"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbset/"
description: "fbset – show and modify frame buffer device settings"
---

<p>fbset – show and modify frame buffer device settings</p> <h2>SYNOPSIS</h2>
<pre><code>fbset [options] [mode]</code></pre><h2>DESCRIPTION</h2>
<p><b>fbset</b> is a system utility to show or change the settings of the frame buffer device. The frame buffer device provides a simple and unique interface to access different kinds of graphic displays.</p>
<p>Frame buffer devices are accessed via special device nodes located in the /dev directory. The naming scheme for these nodes is always <i><b>fb</b></i><b>&lt;</b><i><b>n</b></i><b>&gt;,</b> <b>where</b> <i>n</i> is the number of the used frame buffer device.</p>
<p><b>fbset</b> uses an own video mode database located in /etc/fb.modes. An unlimited number of video modes can be defined in this database. For further information see <b>fb.modes</b>(5).</p> <h2>OPTIONS</h2>
<p>If no option is given, <b>fbset</b> will display the current frame buffer settings.</p>
<p>General options:</p> <dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>display an usage information</dd> 
<dt><b>--test</b></dt> 
<dd>don't change, just test whether the mode is valid</dd> 
<dt><b>--show</b>, <b>-s</b></dt> 
<dd>display the video mode settings. This is default if no further option or only a frame buffer device via <b>-fb</b> is given</dd> 
<dt><b>--info</b>, <b>-i</b></dt> 
<dd>display all available frame buffer information</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>display information what <b>fbset</b> is currently doing</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>display the version information about <b>fbset</b></dd> 
<dt><b>--xfree86</b>, <b>-x</b></dt> 
<dd>display the timing information as it's needed by XFree86</dd>
</dl> <p>Frame buffer device nodes:</p> <dl> 
<dt><b>--all</b>, <b>-a</b></dt> 
<dd>change all virtual consoles on this device</dd> 
<dt><b>-fb</b> &lt;<b><i>device</i></b><i>&gt;</i></dt> 
<dd><i>device</i> gives the frame buffer device node. If no device via <b>-fb</b> is given, <i>/dev/fb0</i> is used</dd>
</dl> <p>Video mode database:</p> <dl> 
<dt><b>-db</b> &lt;<b><i>file</i></b><i>&gt;</i></dt> 
<dd>set an alternative video mode database file (default is <i>/etc/fb.modes</i>), see also <b>fb.modes</b>(5)</dd>
</dl> <p>Display bitfield colors:</p> <dl> 
<dt><b>-rgba</b> &lt;<b><i>red</i></b><i>,</i><b><i></i><i>green</i></b><i>,</i><b><i></i><i>blue</i></b><i>,</i><b><i></i><i>alpha</i></b><i>&gt;</i></dt> 
<dd>each in length or length/offset color format</dd>
</dl> <p>Display geometry:</p> <dl> 
<dt><b>-xres</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set visible horizontal resolution (in pixels)</dd> 
<dt><b>-yres</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set visible vertical resolution (in pixels)</dd> 
<dt><b>-vxres</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set virtual horizontal resolution (in pixels)</dd> 
<dt><b>-vyres</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set virtual vertical resolution (in pixels)</dd> 
<dt><b>-depth</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set display depth (in bits per pixel)</dd> 
<dt><b>-nonstd</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>select nonstandard video mode</dd> 
<dt><b>--geometry</b>, <b>-g</b> ...</dt> 
<dd>set all geometry parameters at once in the order &lt;<i>xres</i>&gt; &lt;<i>yres</i>&gt; &lt;<i>vxres</i>&gt; &lt;<i>vyres</i>&gt; &lt;<i>depth</i>&gt;, e.g. <b>-g</b> <i>640 400 640 400 4</i></dd> 
<dt><b>-match</b>      </dt> 
<dd>make the physical resolution match the virtual resolution</dd>
</dl> <p>Display timings:</p> <dl> 
<dt><b>-pixclock</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set the length of one pixel (in picoseconds). Note that the frame buffer device may only support some pixel lengths</dd> 
<dt><b>-left</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set left margin (in pixels)</dd> 
<dt><b>-right</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set right margin (in pixels)</dd> 
<dt><b>-upper</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set upper margin (in pixel lines)</dd> 
<dt><b>-lower</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set lower margin (in pixel lines)</dd> 
<dt><b>-hslen</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set horizontal sync length (in pixels)</dd> 
<dt><b>-vslen</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set vertical sync length (in pixel lines)</dd> 
<dt><b>--timings</b>, <b>-t</b> ...</dt> 
<dd>set all timing parameters at once in the order &lt;<i>pixclock</i>&gt; &lt;<i>left</i>&gt; &lt;<i>right</i>&gt; &lt;<i>upper</i>&gt; &lt;<i>lower</i>&gt; &lt;<i>hslen</i>&gt; &lt;<i>vslen</i>&gt;, e.g. <b>-t</b> <i>35242 64 96 35 12 112 2</i></dd>
</dl> <p>Display flags:</p> <dl> 
<dt><i><b>-accel</b></i><b> {</b><i><b>false</b></i><b>|</b><i><b>true</b></i><b>}</b></dt> 
<dd>set hardware text acceleration enable</dd> 
<dt><i><b>-hsync</b></i><b> {</b><i><b>low</b></i><b>|</b><i><b>high</b></i><b>}</b></dt> 
<dd>set the horizontal sync polarity</dd> 
<dt><i><b>-vsync</b></i><b> {</b><i><b>low</b></i><b>|</b><i><b>high</b></i><b>}</b></dt> 
<dd>set the vertical sync polarity</dd> 
<dt><i><b>-csync</b></i><b> {</b><i><b>low</b></i><b>|</b><i><b>high</b></i><b>}</b></dt> 
<dd>set the composite sync polarity</dd> 
<dt><i><b>-gsync</b></i><b> {</b><i><b>false</b></i><b>|</b><i><b>true</b></i><b>}</b></dt> 
<dd>set synch on green</dd> 
<dt><i><b>-extsync</b></i><b> {</b><i><b>false</b></i><b>|</b><i><b>true</b></i><b>}</b></dt> 
<dd>enable or disable external resync. If enabled the sync timings are not generated by the frame buffer device and must be provided externally instead. Note that this option may not be supported by every frame buffer device</dd> 
<dt><i><b>-sync</b></i><b> &lt;</b><i><b></b><i>value</i></i><i>&gt;</i></dt> 
<dd>set custom sync flags. If specified, this value is bitwise or-ed to the other sync flags. This is useful for drivers that use custom sync flags</dd> 
<dt><i><b>-bcast</b></i><b> {</b><i><b>false</b></i><b>|</b><i><b>true</b></i><b>}</b></dt> 
<dd>enable or disable broadcast modes. If enabled the frame buffer generates the exact timings for several broadcast modes (e.g. PAL or NTSC). Note that this option may not be supported by every frame buffer device</dd> 
<dt><i><b>-laced</b></i><b> {</b><i><b>false</b></i><b>|</b><i><b>true</b></i><b>}</b></dt> 
<dd>enable or disable interlace. If enabled the display will be split in two frames, each frame contains only even and odd lines respectively. These two frames will be displayed alternating, this way twice the lines can be displayed and the vertical frequency for the monitor stays the same, but the visible vertical frequency gets halved</dd> 
<dt><i><b>-double</b></i><b> {</b><i><b>false</b></i><b>|</b><i><b>true</b></i><b>}</b></dt> 
<dd>enable or disable doublescan. If enabled every line will be displayed twice and this way the horizontal frequency can easily be doubled, so that the same resolution can be displayed on different monitors, even if the horizontal frequency specification differs. Note that this option may not be supported by every frame buffer device</dd>
</dl> <p>Display positioning:</p> <dl> 
<dt><i><b>-move</b></i><b> {</b><i><b>left</b></i><b>|</b><i><b>right</b></i><b>|</b><i><b>up</b></i><b>|</b><i><b>down</b></i><b>}</b></dt> 
<dd>move the visible part of the display in the specified direction</dd> 
<dt><b>-step</b> &lt;<b><i>value</i></b><i>&gt;</i></dt> 
<dd>set step size for display positioning (in pixels or pixel lines), if <b>-step</b> is not given display will be moved 8 pixels horizontally or 2 pixel lines vertically</dd>
</dl> <h2>EXAMPLE</h2>
<p>To set the used video mode for <b>X</b> insert the following in rc.local:</p> <p><b>fbset</b> -fb <i>/dev/fb0</i> 640x480-60</p>
<p>and make the used frame buffer device known to <b>X</b>:</p><p><b>export</b> FRAMEBUFFER=<i>/dev/fb0</i></p> <h2>FILES</h2>
<p><i>/dev/fb*</i> <br/> <i>/etc/fb.modes</i></p> <h2>SEE ALSO</h2>
<p><b>fb.modes</b>(5), <b><a href="/docs/linux/man/4-fbdev/">fbdev</a></b>(4), <b>/usr/share/doc/fbset/FAQ.gz</b></p> <h2>AUTHORS</h2>
<dl> 
<dt>Geert Uytterhoeven &lt;Geert.Uytterhoeven@cs.kuleuven.ac.be&gt;</dt> 
 
<dt>Roman Zippel &lt;zippel@fh-brandenburg.de&gt;</dt> 
<dd>man files</dd>
</dl>
