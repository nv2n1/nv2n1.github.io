---
title: "ttyplay(1)"
name: "ttyplay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttyplay/"
description: "ttyplay – player of the tty session recorded by ttyrec"
---

<p>ttyplay – player of the tty session recorded by ttyrec</p> <h2>SYNOPSIS</h2>
<pre><code>ttyplay [-s SPEED] [-n] [-p] file</code></pre><h2>DESCRIPTION</h2>
<p><b>Ttyplay</b> plays the tty session in <i>file</i>, which was recorded previously by <b>ttyrec</b>(1).</p>
<p>When <b>-p</b> option is given, <b>ttyplay</b> output the <i>file</i> as it grows. It means that you can see the &quot;live&quot; shell session running by another user.</p>
<p>If you hit any key during playback, it will go right to the next character typed. This is handy when examining sessions where a user spends a lot of time at a prompt.</p>
<p>Additionally, there are some special keys defined:</p>
<dl> 
<dt><b>+</b><i> or </i><b>f</b></dt> 
<dd>double the speed of playback.</dd> 
<dt><b>-</b><i> or </i><b>s</b></dt> 
<dd>halve the speed of playback.</dd> 
<dt><b>0</b></dt> 
<dd>set playback speed to 0, pausing playback.</dd> 
<dt><b>1</b></dt> 
<dd>set playback to speed 1.0 again.</dd> 
<dt><b>q</b></dt> 
<dd>quit.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b><i> SPEED</i></dt> 
<dd>multiply the playing speed by <i>SPEED</i> (default is 1).</dd> 
<dt><b>-n</b></dt> 
<dd>no wait mode. Ignore the timing information in <i>file</i>.</dd> 
<dt><b>-p</b></dt> 
<dd>peek another person's tty session.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-script/">script</a></b>(1), <b>ttyrec</b>(1), <b>ttytime</b>(1)</p>
