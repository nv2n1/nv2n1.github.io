---

title: "kbd_mode(1)"
name: "kbd_mode"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kbd_mode/"
description: "kbd_mode – report or set the keyboard mode"
---

<p>kbd_mode – report or set the keyboard mode</p> <h2>SYNOPSIS</h2>
<pre><code>kbd_mode [ -a | -u | -k | -s | -d ] [ -f ] [ -C CONSOLE ]</code></pre><h2>DESCRIPTION</h2>
<p>Without argument, <b>kbd_mode</b> prints the current keyboard mode (RAW, MEDIUMRAW or XLATE). Using the options it is possible to switch the keyboard mode of the current console or the specified console.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --ascii</b></dt> 
<dd>set ASCII mode (XLATE).</dd> 
<dt><b>-k, --keycode</b></dt> 
<dd>set keycode mode (MEDIUMRAW).</dd> 
<dt><b>-s, --scancode</b></dt> 
<dd>set scancode mode (RAW).</dd> 
<dt><b>-u, --unicode</b></dt> 
<dd>set UTF-8 mode (UNICODE).</dd> 
<dt><b>-d, --disable</b></dt> 
<dd>set Disable mode (OFF).</dd> 
<dt><b>-f, --force</b></dt> 
<dd>switch the mode even if it makes the keyboard unusable.</dd> 
<dt><b>-C, --console=DEV</b></dt> 
<dd>the console device to be used.</dd>
</dl>
<p>Of course the &quot;-a&quot; is only traditional, and the code used can be any 8-bit character set. With &quot;-u&quot; a 16-bit character set is expected, and these chars are transmitted to the kernel as 1, 2, or 3 bytes (following the UTF-8 coding). In these latter two modes the key mapping defined by <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) is used.</p>
<p>The Didable mode for the virtual console keyboard OFF to compliment RAW in which all key events are ignored. The mode prevents vt input buffers from overflowing when a program opens but doesn't read from a tty, like Xorg using only evdev for input.</p>
<p>kbd_mode operates on the console specified by the &quot;-C&quot; option; if there is none, the console associated with stdin is used.</p>
<p>Warning: changing the keyboard mode, other than between ASCII and Unicode, will probably make your keyboard unusable. Set the &quot;-f&quot; option to force such changes. This command is only meant for use (say via remote login) when some program left your keyboard in the wrong state. Note that in some obsolete versions of this program the &quot;-u&quot; option was a synonym for &quot;-s&quot; and older versions of this program may not recognize the &quot;-f&quot; option.</p> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1)</p>
