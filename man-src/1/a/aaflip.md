---
title: "aaflip(1)"
name: "aaflip"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aaflip/"
description: "aaflip – An ASCII art video player"
---

<p>aaflip – An ASCII art video player</p> <h2>SYNOPSIS</h2>
<pre><code>aaflip [-abcfv] [-n number] [-s delay]</code></pre><h2>DESCRIPTION</h2>
<p><b>aaflip</b> is an ASCII art video player which supports the fli and flc formats.</p>
<p>fli files are limited to a resolution of 320x200 pixel, while flc files can have any resolution.</p>
<p>The default method of playing is to load the first frame of the animation sequence and display it. After this the remainder of the file is loaded into memory, and the animation starts. The animation ends when q or ctrl-c is pressed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Remove frames from memory after processing. Using this option leaves more memory for other processes, but relies on the buffer cache for continuous animation.</dd> 
<dt><b>-b</b></dt> 
<dd>Process frames immediately as they are loaded. When using this option the animation frames are shown as soon as the player has read them, so you don't have to wait until the entire file has been read. The disadvantage is that the animation becomes jumpy if the speed set by the animation is higher than the speed of loading.</dd> 
<dt><b>-c</b></dt> 
<dd>Keep the screen black while loading the animation. This conflicts with option <b>-b</b>, which can give interesting results.</dd> 
<dt><b>-f</b></dt> 
<dd>Switch off clock synchronization. Animation will run as fast as possible.</dd> 
<dt><b>-v</b></dt> 
<dd>Show information on flic file.</dd> 
<dt><b>-n number</b></dt> 
<dd>Play the animation sequence <i>number</i> times.</dd> 
<dt><b>-s delay</b></dt> 
<dd>Set delay between frames to <i>delay</i> milliseconds. Option <b>-s 0</b> is the same as <b>-f</b>.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs you find to Jan Hubicka &lt;hubicka@freesoft.cz&gt;.</p> <h2>LICENSE</h2>
<p><b>aaflip</b> is covered by the GNU General Public License (GPL).</p> <h2>HISTORY</h2>
<p><b>aaflip</b> is based on the FLI Player written by John Remyn &lt;boogyman@xs4all.hacktic.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aafire/">aafire</a></b>(1), <b><a href="/docs/linux/man/1-aainfo/">aainfo</a></b>(1), <b><a href="/docs/linux/man/1-aasavefont/">aasavefont</a></b>(1), <b><a href="/docs/linux/man/1-aatest/">aatest</a></b>(1), <b>aview</b>(1), <b>asciiview</b>(1), <b>aa3d</b>(1), <b>aatv</b>(1), <b>bb</b>(1), <b>xaos</b>(6).</p> <h2>AUTHOR</h2>
<p>Jan Hubicka &lt;hubicka@freesoft.cz&gt;</p>
<p>This manual page was written by Edward Betts &lt;edward@debian.org&gt; and Aaron Lehmann &lt;aaronl@vitelus.com&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
