---
title: "ydotool(1)"
name: "ydotool"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ydotool/"
description: "ydotool – command-line /dev/uinput automation tool"
---

<p>ydotool – command-line <i>/dev/uinput</i> automation tool</p> <h2>SYNOPSIS</h2>
<p>ydotool cmd args</p><p>ydotool cmd --help</p><h2>DESCRIPTION</h2>
<p><b>ydotool</b> lets you programmatically (or manually) simulate keyboard input and mouse activity, etc. The <b>ydotoold</b>(8) daemon must be running.</p>
<p>Currently implemented command(s):</p>
<p><b>type</b></p>
<p>Type a string</p><p><b>key</b></p><p>Press keys</p><p><b>mousemove</b></p><p>Move mouse pointer to absolute position</p><p><b>click</b></p><p>Click on mouse buttons</p> <h2>KEYBOARD COMMANDS</h2>
<p><b>key</b> [<b>-d</b>,<b>--key-delay</b> <i>&lt;ms&gt;</i>] [<i>&lt;KEYCODE:PRESSED&gt;</i> ...]</p>

<p>Type a given keycode.</p><p>e.g. 28:1 28:0 means pressing on the Enter button on a standard US keyboard. (where :1 for pressed means the key is down and then :0 means the key is released)</p>
<p>42:1 38:1 38:0 24:1 24:0 38:1 38:0 42:0 - &quot;LOL&quot;</p>
<p>Non-interpretable values, such as 0, aaa, l0l, will only cause a delay.</p>
<p>See `/usr/include/linux/input-event-codes.h' for available key codes (KEY_*).</p>
<p>You can find the key name/number your keyboard is sending to libinput by running `sudo libinput record` and then selecting your keyboard from the list it will show you the libinput proper key name and number for each key you press.</p>
<p>Options: <b>-d</b>,<b>--key-delay</b> <i>&lt;ms&gt;</i></p>
<p>Delay time between keystrokes. Default 12ms.</p> <p><b>type</b> [<b>-D</b>,<b>--next-delay</b> <i>&lt;ms&gt;</i>] [<b>-d</b>,<b>--key-delay</b> <i>&lt;ms&gt;</i>] [<b>-f</b>,<b>--file</b> <i>&lt;filepath&gt;</i>] &quot;<i>text</i>&quot;</p>

<p>Types text as if you had typed it on the keyboard.</p><p>Options:</p>
<p><b>-d</b>,<b>--key-delay</b> <i>&lt;ms&gt;</i></p>
<p>Delay time between key events (up/down each). Default 12ms.</p>
<p><b>-D</b>,<b>--next-delay</b> <i>&lt;ms&gt;</i></p>
<p>Delay between strings. Default 0ms.</p>
<p><b>-f</b>,<b>--file</b> <i>&lt;filepath&gt;</i></p>
<p>Specify a file, the contents of which will be typed as if passed as an argument. The filepath may also be '-' to read from stdin.</p>
<p>Example: to type 'Hello world!' you would do:</p>
<p>ydotool type 'Hello world!'</p> <h2>MOUSE COMMANDS</h2>
<p><b>mousemove</b> [<b>-a</b>,<b>--absolute</b>] <i>&lt;x&gt; &lt;y&gt;</i></p>
<p>Move the mouse to the relative X and Y coordinates on the screen.</p><p>Options: <b>--absolute</b></p>
<p>Use absolute position</p>
<p>Example: to move the cursor to absolute coordinates (100,100):</p>
<p>ydotool mousemove --absolute 100 100</p> <p><b>click</b> [<b>-d</b>,<b>--next-delay</b> <i>&lt;ms&gt;</i>] [<b>-r</b>,<b>--repeat</b> <i>N</i> ] [<i>button</i> ...]</p>
<p>Send a click.</p><p>Options: <b>-d</b>,<b>--next-delay</b> <i>&lt;ms&gt;</i></p>
<p>Delay between input events (up/down, a compete click means doubled time). Default 25ms.</p>
<p><b>-r</b>,<b>--repeat</b> <i>N</i></p>
<p>Repeat entire sequence N times</p>
<p>all mouse buttons are represented using hexadecimal numeric values, with an optional bit mask to specify if mouse up/down needs to be omitted.</p>

<ul> <li>0x00 - LEFT</li> <li>0x01 - RIGHT</li> <li>0x02 - MIDDLE</li> <li>0x03 - SIDE</li> <li>0x04 - EXTR</li> <li>0x05 - FORWARD</li> <li>0x06 - BACK</li> <li>0x07 - TASK</li> <li>0x40 - Mouse down</li> <li>0x80 - Mouse up</li>
</ul> 
<p>Examples:</p> <ul> <li>0x00: chooses left button, but does nothing (you can use this to implement extra sleeps)</li> <li>0xC0: left button click (down then up)</li> <li>0x41: right button down</li> <li>0x82: middle button up</li>
</ul>
<p>The '0x' prefix can be omitted if you want.</p> <h2>YDOTOOL SOCKET</h2>
<p>The socket to write to for <b>ydotoold</b>(8) can be changed by the environment variable YDOTOOL_SOCKET.</p> <h2>AUTHOR</h2>
<p>ydotool was written by ReimuNotMoe.</p>
<p>This manpage was written by bob.hepple@gmail.com but updated since.</p> <h2>LICENCE</h2>
<p>AGPLv3</p> <h2>SEE ALSO</h2>
<p><b>ydotoold</b>(8)</p>
<p>Project site: &lt;https://github.com/ReimuNotMoe/ydotool&gt;</p>
