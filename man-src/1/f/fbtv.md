---

title: "fbtv(1)"
name: "fbtv"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbtv/"
description: "fbtv – a console program for watching TV"
---

<p>fbtv – a console program for watching TV</p> <h2>SYNOPSIS</h2>
<pre><code>fbtv [ options ] [ station name ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fbtv</b> is a program for watching TV with your linux box. It runs on top of a graphic framebuffer device (<b>/dev/fb0</b>). You'll need a kernel newer than 2.1.x to play with this. <b>fbtv</b> shares the config file (<b>$HOME/.xawtv</b>) with the <b>xawtv</b> application. Check the <b><a href="/docs/linux/man/1-xawtv/">xawtv</a>(1)</b> manpage for details about the config file format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a command line options summary.</dd> 
<dt><b>-o base</b></dt> 
<dd>set <b>base</b> string for the snapshot output files. The filename will be <b>base-timestamp-nr.ext</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-c device</b></dt> 
<dd>video4linux device (default is <b>/dev/video0</b>).</dd> 
<dt><b>-D driver</b></dt> 
<dd>video4linux driver (default is <b>libv4l</b>).</dd> 
<dt><b>-d device</b></dt> 
<dd>framebuffer device (default is <b>$FRAMEBUFFER</b>; <b>/dev/fb0</b> if unset)</dd> 
<dt><b>-g</b></dt> 
<dd>grayscaled display (works for 256 color mode only)</dd> 
<dt><b>-s <i>width</i>x<i>height</i></b></dt> 
<dd>sets the V4L2 capture in <i>width</i> x <i>height</i> resolution if possible.</dd> 
<dt><b>-f font</b></dt> 
<dd>font for text. Default is to look for <b>lat1-16</b> console font. It no path is specified, it will seek for the font at the following directories:  <pre>  <b>/usr/share/consolefonts/</b>
  <b>/usr/share/kbd/consolefonts/</b>
  <b>/usr/lib/kbd/consolefonts/</b>
  <b>/lib/kbd/consolefonts/</b></pre> <p>If you have a local X11 font server running (or the <b>FONTSERVER</b> environment variable set to some working server), you can also give X11 font specs here.</p> </dd> 
<dt><b>-m mode</b></dt> 
<dd>video mode for TV. <b>fbtv</b> will look up the mode in <b>/etc/fb.modes</b>.</dd> 
<dt><b>-j joydev</b></dt> 
<dd>joystick device to use for controlling <b>fbtv</b>.</dd> 
<dt><b>-k</b></dt> 
<dd>keep capture on when switching consoles. Might be useful together with -s switch, you have a video picture while working on another console. This is more or less a dirty hack. Works only if all your consoles have the same video mode and fbcon does not use panning to speed up scrolling. For a multiheaded setup this is useful too.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode. Doesn't reserve space for the status line at the top, doesn't display the status messages and clock. When <b>fbtv</b> is started on this mode, it won't try to load the font file at start. <p>You can toggle this at runtime too (using the <b>'F'</b> key).</p> </dd> 
<dt><b>-M</b></dt> 
<dd>EXPERIMENTAL: Turn on backend scaler mode (write yuv to offscreen memory and let the gfx board scale up the video). Supported hardware: Matrox G200/G400 (with matroxfb) and ATI Mach64 VT/GT (with atyfb, 16bpp only). You'll need at least bttv-0.7.16 or kernel 2.3.50.</dd>
</dl> <h2>USAGE</h2>
<p><b>fbtv</b> is supported to work much like <b>xawtv</b> from user's point of view. You might have noticed that <b>xawtv</b> has a lot of keyboard shortcuts. They work in <b>fbtv</b> too (if it useful). Here is the list:</p>

<pre>  <b>G</b>            <b>G</b>rab picture (full size, ppm)
  <b>J</b>            Grab picture (full size, <b>j</b>peg)
  <b>F</b>            <b>F</b>ullscreen.  Toggle quiet mode (see above).
  <b>up</b>/<b>down</b>      tune up/down one channel
  <b>left</b>/<b>right</b>   fine tuning
  <b>pgup</b>/<b>pgdown</b>  station up/down
  <b>ESC</b>,<b>Q</b>        <b>Q</b>uit
  <b>X            </b><b>Q</b><b>uit, but leave sound on.</b>
<b>  </b><b>+</b>/<b>-</b>          Volume up/down
  <b>Enter</b>        mute</pre>
<p>The channel hotkeys defined in <b>$HOME/.xawtv</b> are supported too, with one exception: modifier keys (something like &quot;<b>key = Ctrl+F1</b>&quot;) do not work.</p>
 <h2>FULLSCREEN TV</h2>
<p>Some hints from Dag Bakke &lt;dag.bakke@riksnett.no&gt;:</p>
<p>The BT8xx cards can produce images up to 768x576 pixels. In order to have <b>fbtv</b> make use of your entire monitor-size and get maximum image quality, you need to create a 768x576 pixels framebufferconsole. This can be accomplished with the <b>fbset(1)</b> utility, which is available at various locations. See: http://www.cs.kuleuven.ac.be/~geert/bin/</p>
<p>Or, you can let <b>fbtv</b> handle the videomode changes with the -m switch. This requires that you have a small database with the various videomodes available. The file containing the videomodes is normally named <b>/etc/fb.modes</b>. For example, the following entry produces a 768x576x32bpp mode, with 75Hz refresh on a Matrox G200.</p>

<pre>mode &quot;tv&quot;
    # D: 49.188 MHz, H: 46.580 kHz, V: 75.008 Hz
    geometry 768 576 768 576 32
    timings 20330 128 32 32 8 128 5
endmode</pre>
<p>The command &quot;<b>fbtv -q -mtv</b>&quot; thus gives you crisp clear (well, as good as the received signal anyway) tv on your entire screen. Alias this command to '<b>tv</b>', and you're set.</p>
<p><b>NB!</b> Please note that your monitor may or may not be able to handle such a &quot;custom&quot; resolution. And that misuse of the aforementioned fbset utility can toast your monitor. It is a lot easier to pull smoke out of electronic components, than to put it back in.</p>
<p>A database of the standard VESA-modes can be downloaded from: ftp://platan.vc.cvut.cz/pub/linux/matrox-latest/fb.modes.vesa60.gz</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xawtv/">xawtv</a>(1)</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997,98 Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
