---
title: "ipbt(1)"
name: "ipbt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipbt/"
description: "ipbt – play back tty recording files with random access"
---

<p><b>ipbt</b> - play back tty recording files with random access</p> <h2>SYNOPSIS</h2>
<pre><code>ipbt [ options ] file [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipbt</b> is a <b>curses</b>-based playback utility for recordings of terminal sessions in either <b>ttyrec</b> or <b>nh-recorder</b> format, or raw terminal recordings.</p>
<p><b>ttyrec</b> and <b>nh-recorder</b> are both programs which record the output of a terminal session, interspersed with timestamps. This allows the session to be replayed on another terminal at the original speed, so that the replaying terminal screen looks identical to the original, provided the recording and replaying terminals are sufficiently compatible. <b>ttyrec</b> and <b>nh-recorder</b> produce differently formatted files, but the principle is very similar.</p>
<p>To replay a tty recording in a forward direction, a program such as <b>ttyplay</b> will simply write the contents of the file to the output terminal, stopping to wait for the appropriate period every time it encounters a timestamp. Speeding up, slowing down and pausing the replay are easy. Rewinding, however, is almost impossible with this replay architecture.</p>
<p><b>ipbt</b> solves this by running the entire tty recording through an internal terminal emulator and storing the resulting screen contents in a manner that permits random access. Once this loading process is complete, <b>ipbt</b> can play forwards and backwards, or jump to an arbitrary point in the recording, with equal ease.</p>
<p>This flexibility comes with two disadvantages:</p>
<dl> 
<dt><b>•</b></dt> 
<dd><b>ipbt</b> takes noticeable time to load a tty recording in the first place. At the time of writing this, it typically takes a few seconds per megabyte of input. Simpler programs such as <b>ttyplay</b> can begin playing instantly.</dd> 
<dt><b>•</b></dt> 
<dd>Since <b>ipbt</b> does its terminal emulation internally, it can support only one type of terminal, namely that provided by PuTTY (of which <b>ipbt</b> is a derived work). Any tty recording which is not compatible with that terminal type will not come out looking right. Simpler programs such as <b>ttyplay</b> rely on the terminal they are running in to interpret the terminal control sequences, so they can be made to support any terminal type simply by running them in that type of terminal.</dd>
</dl>
<p>If either of these is a serious problem, you probably don't want to be using <b>ipbt</b>.</p> <h2>OPTIONS</h2>
<p>By default, <b>ipbt</b> interprets tty recordings as if they were intended to be replayed on an 80×24 screen. You can alter this using the following options:</p>
<dl> 
<dt><b>-w</b> <i>width</i></dt> 
<dd>Set the width of the emulated terminal to <i>width</i> columns.</dd> 
<dt><b>-h</b> <i>height</i></dt> 
<dd>Set the height of the emulated terminal to <i>height</i> rows.</dd> 
<dt><b>-u</b></dt> 
<dd>Set the width and height of the emulated terminal to be the same as that of the real terminal in which you are running <b>ipbt</b>.</dd>
</dl>
<p>By default, <b>ipbt</b> will attempt to analyse the input files and automatically guess whether they are in <b>ttyrec</b> or <b>nh-recorder</b> format. On rare occasions this automatic guessing may fail: for example, a <b>ttyrec</b> made on a system whose clock occasionally jumps backwards may contain timestamps in non-increasing order, in which case <b>ipbt</b> may consider the file not to be a valid <b>ttyrec</b> and either try to interpret it as <b>nh-recorder</b> format or (more likely) refuse to load it at all. If this happens, you will need to explicitly tell <b>ipbt</b> what type of file it is dealing with using the following options:</p>
<dl> 
<dt><b>-T</b></dt> 
<dd>Specify that all files appearing on the command line after this point (until a subsequent format-specifying option) should be assumed to be in <b>ttyrec</b> format.</dd> 
<dt><b>-N</b></dt> 
<dd>Specify that all files appearing on the command line after this point (until a subsequent format-specifying option) should be assumed to be in <b>nh-recorder</b> format.</dd> 
<dt><b>-R</b></dt> 
<dd>Specify that all files appearing on the command line after this point (until a subsequent format-specifying option) should be assumed to be raw terminal sessions without timestamps. These are assigned a fixed nominal playback speed of 10ms per byte. Raw files are not ever autodetected: you must specify -R.</dd>
</dl>
<p><b>ipbt</b> also provides the following miscellaneous options:</p>
<dl> 
<dt><b>-f</b> <i>frame</i></dt> 
<dd>After loading the tty recordings, jump to the specified frame number. Frame numbers are allocated starting from zero, as if all the input files were concatenated; so if you provided two input files, one with 100 frames and one with 50, then frame numbers 0-99 would indicate positions in the first file and frame numbers 100-149 would indicate positions in the second.</dd> 
<dt><b>-A</b></dt> 
<dd>Automatically begin playback after loading the tty recordings, at the specified frame if specified with <b>-f</b>.</dd> 
<dt><b>-p</b> <i>frame</i></dt> 
<dd>Pause upon reaching the specified frame. Frame numbering uses the same convention as <b>-f</b>.</dd> 
<dt><b>-q</b> <i>frame</i></dt> 
<dd>Quit upon reaching or passing the specified frame. Frame numbering uses the same convention as <b>-f</b>.</dd> 
<dt><b>-P</b></dt> 
<dd>After loading the tty recordings, terminate immediately. This option is unlikely to be very useful at present, although it might have specialist uses for people wanting to measure <b>ipbt</b>'s loading speed or test its automatic format detection.</dd> 
<dt><b>-U</b></dt> 
<dd>Treat the input terminal data as being encoded in UTF-8.</dd>
</dl> <p>If <b>ipbt</b> has been compiled against the <b>ncursesw</b> library and is running in a UTF-8 terminal, it will reproduce the Unicode characters in the input file as faithfully as it can. If not, it will at least try to reproduce as many of the characters as it can on whatever terminal it does have.</p> <dl> 
<dt><b>--utf8-linedraw</b></dt> 
<dd>Permit line drawing using the old ISO 2022 / VT100-style escape sequences which work by switching the terminal temporarily into a mode where lower-case Latin letters render as line drawing.</dd>
</dl> <p>In common with PuTTY, <b>ipbt</b> takes the default position that a UTF-8 terminal stream is expected never to switch character-set modes in this way, and should display all graphic characters by sending their UTF-8 control sequences. However, some applications insist on doing line drawing in the old-fashioned way even in UTF-8 mode. If your playback displays boxes on the screen looking like this:</p>

<pre>lqqqqqk
x     x
x     x
mqqqqqj</pre>
<p>then this option might turn them into proper line-drawing boxes.</p>
<p>Applications based on <b>ncurses</b> can be persuaded not to emit these sequences in the first place by setting `<b>NCURSES_NO_UTF8_ACS=1</b>' in the environment.</p> <h2>PLAYING</h2>
<p>Once <b>ipbt</b> has loaded a set of tty recordings, it enters a full-screen playing mode. This section describes the keypresses which control the player.</p>
<p>To terminate the player, press `<b>q</b>', or Control-C.</p>
<p>Press `<b>p</b>' or `<b>s</b>' to toggle between pause and play mode. The player starts up in pause mode, so you may well want to press this immediately to begin playing.</p>
<p>To go back by one frame, press `<b>b</b>' or `<b>&lt;</b>'. To go back by many frames, type a number followed by `<b>b</b>' or `<b>&lt;</b>'.</p>
<p>To go forward by one frame, press the space bar or `<b>&gt;</b>'. To go back by many frames, type a number followed by the space bar or `<b>&gt;</b>'.</p>
<p>To jump to a particular frame number, type the number followed by `<b>g</b>'. Pressing `<b>g</b>' on its own will jump to the start of the recording.</p>
<p>Pressing <i>capital</i> `<b>G</b>' will jump to the <i>end</i> of the recording. If you type a number followed by `<b>G</b>', it will jump to that many frames <i>before</i> the end.</p>
<p>To play back the recording at higher speed, type a number followed by `<b>x</b>'. For example, typing `<b>3x</b>' will set the player to three times normal speed. (This will not automatically bring you out of pause mode; you still need to press `<b>p</b>' or `<b>s</b>' for that.)</p>
<p>To play back at a <i>lower</i> speed, type a number followed by <i>capital</i> `<b>X</b>'; for example, `<b>3X</b>' will set the player to one-third normal speed.</p>
<p>To return to normal speed, you can type `<b>1x</b>' or `<b>1X</b>', or just `<b>x</b>' or `<b>X</b>'.</p>
<p>If you press `<b>l</b>', the player will toggle logarithmic time compression. This is a mode in which the delay between frames is scaled in a non-linear fashion: small delays are changed very little, but extremely large delays are made significantly less large, so that an hour between frames in the original recording becomes only about eight seconds, a day becomes eleven, and even a <i>year</i> between frames would become around seventeen seconds. This is helpful if the person who made the recording left the terminal for a long time in the middle of their session. Logarithmic mode can be used in conjunction with the `<b>x</b>'/`<b>X</b>' scaling feature.</p>
<p>If you press `<b>o</b>', the player will show an on-screen display near the top left of the screen, showing the current frame number and playback settings. Press `<b>o</b>' again to make the display go away.</p>
<p>You can also search the recording for a frame in which a particular piece of text appears on the screen. Press `<b>/</b>' to search forwards from the current position, or `<b>\</b>' or `<b>?</b>' to search backwards. Each of these commands will cause <b>ipbt</b> to prompt for a piece of text to find, and will then search for a frame that contains that text. Press `<b>n</b>' to search for the same piece of text again in the same direction.</p> <h2>BUGS</h2>
<p><b>ipbt</b>'s internal terminal emulation is that of PuTTY, but its display of the resulting data is rather more simplistic. Some output features supported by PuTTY are therefore not supported by <b>ipbt</b></p>
<p>For example, <b>xterm</b> 256-colour mode is not supported at all.</p>
<p>Also, <b>ipbt</b>'s Unicode support does not currently handle various Unicode complications such as characters outside the Basic Multilingual Plane, double-width CJK characters, right-to-left scripts, or combining characters.</p>
<p>(Patches or help from people who know how to persuade <b>ncursesw</b> to do any or all of those things would be welcome!)</p> <h2>LICENCE</h2>
<p><b>ipbt</b> is free software, distributed under the MIT licence. Type <b>ipbt --licence</b> to see the full licence text.</p>
