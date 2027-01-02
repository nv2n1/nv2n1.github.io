---
title: "phosphor(6)"
name: "phosphor"
section: "6"
letter: "p"
url: "/docs/linux/man/6-phosphor/"
description: "phosphor – simulates an old terminal with long-sustain phosphor"
---

<p>phosphor – simulates an old terminal with long-sustain phosphor</p> <h2>SYNOPSIS</h2>
<pre><code>phosphor [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--font font] [--scale int] [--ticks int] [--delay usecs] [--program command] [--meta] [--esc] [--bs] [--del] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>phosphor</i> program draws text on the screen in a very large pixelated font that looks like an old low resolution dumb tty. The pixels flare and fade out as if the phosphor was very long-sustain. It is also a fully functional vt100 terminal emulator.</p> <h2>OPTIONS</h2>
<p><i>phosphor</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--font <i>font-name</i></b></dt> 
<dd>The X font to use. Phosphor can take any font and scale it up to pixelate it. The default is <i>fixed</i>.</dd> 
<dt><b>--scale <i>int</i></b></dt> 
<dd>How much to scale the font up: in other words, the size in real pixels of the simulated pixels. Default 6.</dd> 
<dt><b>--ticks <i>int</i></b></dt> 
<dd>The number of colors to use when fading to black. Default 20.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The speed of the terminal: how long to wait between drawing each character. Default 50000, or about 1/20th second.</dd> 
<dt><b>--pty</b></dt> 
<dd>Launch the sub-program under a PTY, so that it can address the screen directly. This is the default.</dd> 
<dt><b>--pipe</b></dt> 
<dd>Launch the sub-program at the end of a pipe: do not let it address the screen directly.</dd> 
<dt><b>--program <i>sh-command</i></b></dt> 
<dd>The command to run to generate the text to display. This option may be any string acceptable to /bin/sh. The program will be run at the end of a pty or pipe, and any characters that it prints to <i>stdout</i> will be printed on phosphor's window. The characters will be printed artificially slowly, as per the <i>--delay</i> option above. If the program exits, it will be launched again after 5 seconds. <p>For example:</p> <pre>  phosphor --program 'ping 8.8.8.8'
  phosphor --program 'ps -e'
  phosphor --program 'od -txC -w6 /dev/random'
  phosphor --program 'cat /dev/random'
  phosphor --scale 2 --program 'top'
  phosphor --scale 4 --program 'mtr www.kernel.org'
  phosphor --scale 4 --program 'emacs -nw -q -f life'
  phosphor --scale 4 --program 'emacs -nw -q --eval &quot;(hanoi 5)&quot;'

    </pre> If you have the <b><a href="/docs/linux/man/1-festival/">festival</a></b>(1) text-to-speech system installed, you can have it read the screen as phosphor prints it: <pre>  phosphor --program \
      'xscreensaver-text | tee /dev/stderr | festival --tts'

    </pre> You can also use <i>phosphor</i> as a lo-fi replacement for the <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) and <b><a href="/docs/linux/man/1-gnome-terminal/">gnome-terminal</a></b>(1) terminal emulators: <pre>   phosphor -delay 0 -program $SHELL

    </pre> </dd> 
<dt><b>--esc</b></dt> 
<dd>When the user types a key with the Alt or Meta keys held down, send an ESC character first. This is the default.</dd> 
<dt><b>--meta</b></dt> 
<dd>When Meta or Alt are held down, set the high bit on the character instead.</dd> 
<dt><b>--del</b></dt> 
<dd>Swap Backspace and Delete. This is the default.</dd> 
<dt><b>--bs</b></dt> 
<dd>Do not swap Backspace and Delete.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>TERMINAL EMULATION</h2>
<p>By default, <i>phosphor</i> allocates a pseudo-tty for the sub-process to run under. This has the desirable side effect that the program will be able to use <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) to fetch information about terminal parameters and window size, which many programs (such as <b><a href="/docs/linux/man/1-top/">top</a></b>(1)) need to run properly. <i>phosphor</i> will also set the environment variable <i>TERM</i> to <i>vt100</i> in the child process.</p>
<p>Any characters typed on the phosphor window will be passed along to the sub-process. (Note that this only works when running in &quot;window&quot; mode, not when running in <i>--root</i> mode under xscreensaver.)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd> 
<dt><b>TERM</b></dt> 
<dd>to inform the sub-process of the type of terminal emulation.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-text</b>(6x), <b><a href="/docs/linux/man/1-fortune/">fortune</a></b>(1), <b>apple2</b>(6x), <b>starwars</b>(6x), <b>fontglide</b>(6x), <b>ljlatest</b>(6x), <b>dadadodo</b>(1), <b>webcollage</b>(6x), <b>driftnet</b>(1) <b>EtherPEG</b>, <b>EtherPeek</b>, <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 27-Apr-99. Pty and vt100 emulation by Fredrik Tolf &lt;fredrik@dolda2000.com&gt;.</p>
