---
title: "apple2(6)"
name: "apple2"
section: "6"
letter: "a"
url: "/docs/linux/man/6-apple2/"
description: "apple2 – Apple ][ display emulator"
---

<p>apple2 – Apple ][ display emulator</p> <h2>SYNOPSIS</h2>
<pre><code>apple2 [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--program command to run] [--basic] [--slideshow] [--text] [--meta] [--esc] [--bs] [--del] [--fast] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>apple2</i> program simulates an original Apple ][ Plus computer in all its 1979 glory. It also reproduces the appearance of display on a color television set of the period.</p>
<p>There are 3 modes: basic, slideshow, and text. Normally it chooses a mode randomly, but you can override with the <i>--basic</i>, <i>--slideshow</i>, or <i>--text</i> options.</p>
<p>In basic mode a simulated user types in a Basic program and runs it.</p>
<p>In slideshow mode it chooses a number of images from the image source you configured into XScreenSaver and displays them within the limitations of the Apple ][ display hardware. With only 6 available colors, you can only make out the general shape of the pictures.</p>
<p>In text mode it displays the output of a command or the contents of a file or URL (via the default <b>xscreensaver-text</b>(6x) program, which can be overridden with <i>--program</i>).</p>
<p>In text mode, it is also a fully functional (if anachronistic) vt100 terminal emulator.</p> <h2>OPTIONS</h2>
<p><i>apple2</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--basic</b></dt> 
<dd>Choose basic mode</dd> 
<dt><b>--slideshow</b></dt> 
<dd>Choose slideshow mode</dd> 
<dt><b>--text</b></dt> 
<dd>Choose text mode</dd> 
<dt><b>--program <i>sh-command</i></b></dt> 
<dd>In text mode, the command to run to generate the text to display. This option may be any string acceptable to /bin/sh. The program will be run at the end of a pipe, and any characters that it prints to <i>stdout</i> will be printed on the Apple ][ display. If the program exits, it will be launched again after 3 seconds. Default: <b>xscreensaver-text</b>(6x). <p>In text mode, <i>apple2</i> emulates a vt100 terminal running on a 40x24 uppercase-only screen.</p> <p>For example:</p> <pre>  apple2 --text --program 'ping apple.com'
  apple2 --text --program 'ps -e'
  apple2 --text --program 'od -txCz -w7 /dev/urandom'
  apple2 --text --program 'cat /dev/random'
  apple2 --text --fast --program 'emacs -nw -q -f life'
  apple2 --text --fast \
         --program 'emacs -nw -q --eval &quot;(hanoi 5)&quot;'

    </pre> You can also use <i>apple2</i> as an extremely lo-fi replacement for the <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) and <b><a href="/docs/linux/man/1-gnome-terminal/">gnome-terminal</a></b>(1) terminal emulators: <pre>  apple2 -text -fast -program tcsh

    </pre> </dd> 
<dt><b>--pty</b></dt> 
<dd>In <i>--text</i> mode, launch the sub-program under a pty so that it can address the screen directly. This is the default.</dd> 
<dt><b>--pipe</b></dt> 
<dd>In <i>--text</i> mode, launch the sub-program at the end of a pipe: do not let it address the screen directly.</dd> 
<dt><b>--esc</b></dt> 
<dd>When the user types a key with the Alt or Meta keys held down, send an ESC character first. This is the default.</dd> 
<dt><b>--meta</b></dt> 
<dd>When Meta or Alt are held down, set the high bit on the character instead.</dd> 
<dt><b>--del</b></dt> 
<dd>Swap Backspace and Delete. This is the default.</dd> 
<dt><b>--bs</b></dt> 
<dd>Do not swap Backspace and Delete.</dd> 
<dt><b>--fast</b></dt> 
<dd>Normally, characters are printed at the speed of an original Apple][ computer; however, when using this program as a terminal emulator, the novelty of those 300 baud characters might wear off. You can use the <i>--fast</i> option to speed things up a bit.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>TERMINAL EMULATION</h2>
<p>By default, <i>apple2</i> allocates a pseudo-tty for the <i>--text</i>-mode sub-process to run under. This has the desirable side effect that the program will be able to use <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) to fetch information about terminal parameters and window size, which many programs (such as <b><a href="/docs/linux/man/1-top/">top</a></b>(1)) need to run properly. <i>apple2</i> will also set the environment variable <i>TERM</i> to <i>vt100</i> in the child process.</p>
<p>Any characters typed on the apple2 window will be passed along to the sub-process. (Note that this only works when running in &quot;window&quot; mode, not when running in <i>--root</i> mode under xscreensaver.)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd> 
<dt><b>TERM</b></dt> 
<dd>to inform the sub-process of the type of terminal emulation.</dd>
</dl> <h2>X RESOURCES</h2>
<p>Notable X resources supported include the following which correspond to standard TV controls: <b>analogTVTint</b>, <b>analogTVColor</b>, <b>analogTVBrightness</b>, and <b>analogTVContrast</b> which correspond to standard TV controls. They range from 0 to 100,except for tint which is an angle between -180 and +180.</p> <h2>TRADEMARKS</h2>
<p>Apple ][ and Applesoft are trademarks of Apple Computer.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>bsod</b>(6x), <b>xscreensaver-text</b>(6x), <b><a href="/docs/linux/man/1-fortune/">fortune</a></b>(1), <b>phosphor</b>(6x), <b>starwars</b>(6x), <b>ljlatest</b>(6x), <b>dadadodo</b>(1), <b>webcollage</b>(6x), <b>driftnet</b>(1) <b>EtherPEG</b>, <b>EtherPeek</b>, <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2003 by Trevor Blackwell. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Television and Apple ][ emulation by Trevor Blackwell &lt;tlb@tlb.org&gt;. Slideshow and text mode by Jamie Zawinski &lt;jwz@jwz.org&gt;. Pty and vt100 emulation by Fredrik Tolf &lt;fredrik@dolda2000.com&gt;.</p>
