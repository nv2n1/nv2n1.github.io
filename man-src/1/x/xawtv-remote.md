---

title: "xawtv-remote(1)"
name: "xawtv-remote"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xawtv-remote/"
description: "xawtv-remote, v4lctl – control video4linux devices"
---

<p>xawtv-remote, v4lctl -- control video4linux devices</p> <h2>SYNOPSIS</h2>
<pre><code>xawtv-remote [ options ] command
v4lctl [ options ] command</code></pre><h2>DESCRIPTION</h2>
<p><b>xawtv-remote</b> and <b>v4lctl</b> can be used to control a video4linux driven TV card. <b>xawtv-remote</b> passes the command to a already running xawtv or motv instance using X11 properties. <b>v4lctl</b> sets the parameters directly.</p> <h2>OPTIONS</h2>
<p><b>xawtv-remote</b> knows the following options:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>print a short help text</dd> 
<dt><b>-d dpy</b></dt> 
<dd>Set the X11 display</dd> 
<dt><b>-i id</b></dt> 
<dd>Set the Window ID.</dd>
</dl>
<p><b>v4lctl</b> understands these options:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>print a short help text</dd> 
<dt><b>-c device</b></dt> 
<dd>Set video4linux device.</dd> 
<dt><b>-D driver</b></dt> 
<dd>Set video4linux driver.</dd> 
<dt><b>-v n</b></dt> 
<dd>Set debug level to <b>n</b>, where n = [0..2]</dd>
</dl> <h2>COMMANDS</h2>
<p>Both tools basically use the same set of commands. Some of them are useful for xawtv-remote only (fullscreen for example).</p>
<dl> 
<dt><b>setstation [ &lt;name&gt; | &lt;nr&gt; | next | prev | back ]</b></dt> 
<dd>Set the TV station. This selects on of the TV stations which are configured in the .xawtv config file. The argument can be the station name or a number (the first one listed in the config file is 0, ...). next/prev jumps to the next/previous station in the list, back to the previously selected one.</dd> 
<dt><b>setchannel [ &lt;name&gt; | next | prev ]</b></dt> 
<dd>Tune in some channel.</dd> 
<dt><b>setfreqtab &lt;table&gt;</b></dt> 
<dd>Set the frequency table. See the menu in xawtv for a list of valid choices.</dd> 
<dt><b>setnorm &lt;norm&gt;</b></dt> 
<dd>Set the TV norm (NTSC/PAL/SECAM).</dd> 
<dt><b>setinput [ &lt;input&gt; | next ]</b></dt> 
<dd>Set the video input (Television/Composite1/...)</dd> 
<dt><b>capture [ on | off | overlay | grabdisplay ]</b></dt> 
<dd>Set capture mode.</dd> 
<dt><b>volume mute on | off</b></dt> 
<dd>mute / unmute audio.</dd> 
<dt><b>volume &lt;arg&gt;</b></dt> 
 
<dt><b>color &lt;arg&gt;</b></dt> 
 
<dt><b>hue &lt;arg&gt;</b></dt> 
 
<dt><b>bright &lt;arg&gt;</b></dt> 
 
<dt><b>contrast &lt;arg&gt;</b></dt> 
<dd>Set the parameter to the specified value. &lt;arg&gt; can be one of the following: A percent value (&quot;70%&quot; for example). Some absolute value (&quot;32768&quot;), the valid range is hardware specific. Relative values can be specified too by prefixing with &quot;+=&quot; or &quot;-=&quot; (&quot;+=10%&quot; or &quot;-=2000&quot;). The keywords &quot;inc&quot; and &quot;dec&quot; are accepted to and will increase and decrease the given value in small steps.</dd> 
<dt><b>setattr &lt;name&gt; &lt;value&gt;</b></dt> 
<dd>Set set the value of some attribute (color, contrast, ... can be set this way too).</dd> 
<dt><b>show [ &lt;name&gt; ]</b></dt> 
<dd>Show the value current of some attribute.</dd> 
<dt><b>list</b></dt> 
<dd>List all available attributes with all properties (default value, range, ...)</dd> 
<dt><b>snap [ jpeg | ppm ] [ full | win | widthxheight ] &lt;filename&gt;</b></dt> 
<dd>Capture one image.</dd> 
<dt><b>webcam &lt;filename&gt;</b></dt> 
<dd>Capture one image. Does basically the same as &quot;snap jpeg win &lt;filename&gt;&quot;. Works also while avi recording is active. It writes to a temporary file and renames it when done, so there is never a invalid file.</dd> 
<dt><b>movie driver [ files | raw | avi | qt ]</b></dt> 
 
<dt><b>movie video [ ppm | pgm | jpeg | rgb | gray | 422 | 422p | rgb15 | rgb24 | mjpeg | jpeg | raw | mjpa | png ]</b></dt> 
 
<dt><b>movie fps &lt;frames per second&gt;</b></dt> 
 
<dt><b>movie audio [ mono8 | mono16 | stereo ]</b></dt> 
 
<dt><b>movie rate &lt;sample rate&gt;</b></dt> 
 
<dt><b>movie fvideo &lt;filename&gt;</b></dt> 
 
<dt><b>movie faudio &lt;filename&gt;</b></dt> 
 
<dt><b>movie start</b></dt> 
 
<dt><b>movie stop</b></dt> 
<dd>control xawtv's movie recorder.</dd> 
<dt><b>fullscreen</b></dt> 
<dd>Toggle fullscreen mode.</dd> 
<dt><b>showtime</b></dt> 
<dd>Display time (same what the 'D' key does in xawtv).</dd> 
<dt><b>msg text</b></dt> 
<dd>Display text on the on-screen display (window title / upper left corner in fullscreen mode).</dd> 
<dt><b>vtx line1 line2 [ ... ]</b></dt> 
<dd>Display subtitles. It pops up a small window at the bottom of the screen. It is intended to be used as an interface for displaying subtitles (often on videotext page 150 in Europe, that's why the name) by external programs. <br/> Every command line argument is one line, zero lines removes the window. You can colorize the text with the control sequence &quot;ESC foreground background&quot;. foreground/background has the range 0-7 (ansi term colors). Example: &quot;\03347 hello world &quot; is blue on white. &quot;\033&quot; must be a real escape character, the string doesn't work. With the bash you'll get it with ^V ESC. vtx does also understand the ANSI tty escape sequences for color.</dd> 
<dt><b>quit</b></dt> 
<dd>quit xawtv</dd> 
<dt><b>keypad n</b></dt> 
<dd>enter digit 'n'. That's the two-digit channel selection, entering two digits within 5 seconds switches to the selected station. Useful for lirc.</dd> 
<dt><b>vdr command</b></dt> 
<dd>send &quot;command&quot; to vdr (via connect on localhost:2001).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xawtv/">xawtv</a>(1), <a href="/docs/linux/man/1-motv/">motv</a>(1), <a href="/docs/linux/man/5-xawtvrc/">xawtvrc</a>(5)</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@bytesex.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2001 Gerd Knorr &lt;kraxel@bytesex.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
