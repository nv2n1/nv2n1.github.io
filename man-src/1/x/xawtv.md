---

title: "xawtv(1)"
name: "xawtv"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xawtv/"
description: "xawtv – a X11 program for watching TV"
---

<p>xawtv – a X11 program for watching TV</p> <h2>SYNOPSIS</h2>
<pre><code>xawtv [ options ] [ station name ]</code></pre><h2>DESCRIPTION</h2>
<p><b>xawtv</b> is a X11 application for watching TV with your unix box. It uses the Athena widgets.</p> <h2>OPTIONS</h2>
<p>All command line options also have a Resource, so you can put them into your .Xdefaults file too.</p>
<dl> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>Print a short description of all command line options.</dd> 
<dt><b>-hwscan</b></dt> 
<dd>Print a list of available devices.</dd> 
<dt><b>-f</b>, <b>-fullscreen</b></dt> 
<dd>startup in fullscreen mode. <br/> Resource: xawtv.fullscreen (bool).</dd> 
<dt><b>-n</b>, <b>-noconf</b></dt> 
<dd>don't read the config file ($HOME/.xawtv). <br/> Resource: xawtv.readconfig (bool).</dd> 
<dt><b>-o</b>, <b>-outfile</b> base</dt> 
<dd>set basestring for the snapshot output files. The filename will be &quot;base-timestamp-nr.ext&quot;. <br/> Resource: xawtv.basename (string).</dd> 
<dt><b>-c</b>, <b>-device</b> device</dt> 
<dd>set video4linux device (default is /dev/video0). This option also disables Xvideo support. <br/> Resource: xawtv.device (string).</dd> 
<dt><b>-D</b>, <b>-driver</b> name</dt> 
<dd>set video4linux driver (default is &quot;libv4l&quot;). This option also disables Xvideo support. <br/> Resource: xawtv.driver (string).</dd> 
<dt><b>-C</b>, <b>-dspdev</b> device</dt> 
<dd>set audio device (default is /dev/dsp). <br/> Resource: xawtv.dspdev (string).</dd> 
<dt><b>-vbidev</b> device</dt> 
<dd>set vbi device (default is /dev/vbi0). <br/> Resource: xawtv.vbidev (string).</dd> 
<dt><b>-c</b>, <b>-xvport</b> number</dt> 
<dd>set Xvideo port (defaults to the first usable if Xvideo is available). This option also enables Xvideo support. <br/> Resource: xawtv.xvport (int).</dd> 
<dt><b>-joydev</b> device</dt> 
<dd>joystick device to use for controlling xawtv. <br/> Resource: xawtv.joydev (string).</dd> 
<dt><b>-v</b>, <b>-debug</b> level</dt> 
<dd>Be verbose, <b>level</b> may be 0 (default), 1 or 2. It exists just for debugging and trouble-shooting. <br/> Resource: xawtv.debug (int).</dd> 
<dt><b>-remote</b></dt> 
<dd>X11 display is remote. This basically disables overlay mode, you might need this if xawtv fails to autodetect a remote X11 display. <br/> Resource: xawtv.remote (bool).</dd> 
<dt><b>-b</b>, <b>-bpp</b> n</dt> 
<dd>force xawtv into <b>n</b> bpp color depth. Works for switching between 15/16 and 24/32 bpp. This gets just passed through to <a href="/docs/linux/man/8-v4l-conf/">v4l-conf</a>(8). <br/> Resource: xawtv.bpp (int).</dd> 
<dt><b>-shift</b> n</dt> 
<dd>Shift the video display by <b>n</b> bytes. Try this if your video display isn't within the xawtv window, some older matrox cards show this problem. This gets passed through to <a href="/docs/linux/man/8-v4l-conf/">v4l-conf</a>(8) too. <br/> Resource: xawtv.shift (int).</dd> 
<dt><b>-fb</b></dt> 
<dd>Use the framebuffer device to determine the video framebuffer address (instead of the DGA extension). Yet another pass through argument. <br/> Resource: xawtv.fbdev (bool).</dd> 
<dt><b>-xv/-noxv </b></dt> 
<dd>enable/disable the usage of the Xvideo extension altogether, i.e. -noxv has the same effect as both -noxv-video and -noxv-image switches (see below). <br/> Resource: xawtv.xv (bool).</dd> 
<dt><b>-xv-video/-noxv-video </b></dt> 
<dd>enable/disable the usage of the Xvideo extension for video overlay (i.e. XvPutVideo). overlay mode uses this. default is on. <br/> Resource: xawtv.xvVideo (bool).</dd> 
<dt><b>-xv-image/-noxv-image </b></dt> 
<dd>enable/disable the usage of the Xvideo extension for image scaling (i.e. XvPutImage). grabdisplay mode uses this. default is on. <br/> Resource: xawtv.xvImage (bool).</dd> 
<dt><b>-vm/-novm</b></dt> 
<dd>enable/disable the usage of the VidMode extension, default is off. If there is a fullscreen video mode configured in the config file, the vidmode extension will be enabled automatically. <br/> Resource: xawtv.vidmode (bool).</dd> 
<dt><b>-dga/-nodga</b></dt> 
<dd>enable/disable the usage of the DGA extension, default is on. <br/> Resource: xawtv.dga (bool).</dd> 
<dt><b>-parallel</b> n</dt> 
<dd>use n compression threads (default: one). <br/> Resource: xawtv.parallel (int).</dd>
</dl>
<p>The usual toolkit options like <b>-geometry</b> are supported too.</p> <h2>SUPPORTED HARDWARE / INTERFACES</h2>
<dl> 
<dt><b>v4l2</b></dt> 
<dd>video4linux two - modern standard linux video capture API</dd> 
<dt><b>libv4l</b></dt> 
<dd>work through the libv4l library, which provides an additional thin layer on top of video4linux2 devices for support of more wide range of devices' pixel formats (often required for webcams etc.) It is default for Xawtv on Linux systems.</dd> 
<dt><b>bktr</b></dt> 
<dd>FreeBSD / OpenBSD driver for bt848/878 grabber cards.</dd> 
<dt><b>Xvideo</b></dt> 
<dd>X11 Extension for video devices. Note that the Xvideo extension does support overlay only, you can't capture images/movies if the Xvideo extension is used. On the other hand this is the only way to scaled video overlay (i.e. fullscreen without black borders @ 1024x748) if both hardware and xfree86 driver support it. See README.xfree4 for more details and hints on how to setup Xvideo.</dd>
</dl> <h2>GETTING STARTED</h2>
<p>Just start xawtv. Then verify the settings in the options menu (right mouse button) and adjust the settings (TV norm, Video source, frequency table). With the cursor keys you can control the tuner and look for TV Stations. Other useful hotkeys are listed below.</p>
<p>The hotkey 'E' will show the channel editor where you can create/edit entries your TV stations. Don't forget to click on &quot;save&quot; to write a config file. You can also create/edit a config file with any text editor, see <a href="/docs/linux/man/5-xawtvrc/">xawtvrc</a>(5) for a description of the config file syntax. There are a number of config options which can only be set by editing the config file.</p>
<p>You can also check out scantv. That's a command line tool which will perform a channel scan and write out a xawtv config file with all channels it has found.</p> <h3>Mouse functions</h3>
<p>The left mouse button will popup a menu with all TV stations found in the config file. The middle button switches to the next station. The right button brings up a window with a lot of options and control functions.</p> <h3>Keyboard Shortcuts</h3>
<pre>V            <i>V</i>ideo (Capture) on/off
A            <i>A</i>udio on/off
F            <i>F</i>ullscreen on/off
G            <i>G</i>rab picture (full size, ppm)
J            Grab picture (full size, <i>j</i>peg)
Ctrl+G       <i>G</i>rab picture (window size, ppm)
Ctrl+J       Grab picture (window size, <i>j</i>peg)
O            Popup <i>O</i>ptions Window
C            Popup <i>C</i>hannels Window
E            Popup Channel <i>E</i>ditor
R            Popup AVI <i>R</i>ecording Window
Z            Channel Hopper (<i>z</i>apping, tune in every
	     station a few seconds)
Ctrl+Z       Fast Channel Hopping (grab the images for the
	     Channel Buttons)
up/down      tune up/down one channel
left/right   fine tuning
pgup/pgdown  station up/down (the ones you have in the config file)
space        next station (same as pgup)
backspace    previously tuned station
Ctrl+up      scan for next station
F5-F12       adjust bright/hue/contrast/color
ESC,Q        <i>Q</i>uit
+/-          Volume up/down (keypad)
Enter        mute (keypad)</pre> <h2>BUGS</h2>
<p><b>Bug reports with images attached go to /dev/null unseen.</b></p>
<p>xawtv depends on a correct driver configuration. If you can't tune TV stations even if the settings in the options window are correct it is very likely a driver issue.</p>
<p>The mono/stereo display is <b>not</b> reliable due to v4l API restrictions. The API can not report back the current audio mode, but a list of the currently available modes. xawtv just does a guess based on that, assuming the driver uses the best available mode. Depending on your hardware this might not be true. If in doubt whenever stereo <b>really</b> works, please tune in MTV and listen, don't trust what xawtv says.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-xawtvrc/">xawtvrc</a>(5), <a href="/docs/linux/man/1-fbtv/">fbtv</a>(1), <a href="/docs/linux/man/8-v4l-conf/">v4l-conf</a>(8), <a href="/docs/linux/man/1-scantv/">scantv</a>(1) <br/> http://bytesex.org/xawtv/ (homepage)</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@bytesex.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2001 Gerd Knorr &lt;kraxel@bytesex.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>MISC</h2>
<p>You are the 4711th visitor of this page.</p>
