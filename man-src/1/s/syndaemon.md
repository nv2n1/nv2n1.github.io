---

title: "syndaemon(1)"
name: "syndaemon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-syndaemon/"
description: "syndaemon – a program that monitors keyboard activity and disables the touchpad when the keyboard is being used."
---

<p>syndaemon – a program that monitors keyboard activity and disables the touchpad when the keyboard is being used.</p> <h2>SYNOPSIS</h2>
<pre><code>syndaemon [-i idle-time] [-m poll-inverval] [-d] [-p pid-file] [-t] [-k] [-K] [-R]</code></pre><h2>DESCRIPTION</h2>
<p>Disabling the touchpad while typing avoids unwanted movements of the pointer that could lead to giving focus to the wrong window.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> &lt;<i>idle-time</i>&gt;</dt> 
<dd>How many seconds to wait after the last key press before enabling the touchpad. (default is 2.0s).</dd> 
<dt><b>-m</b> &lt;<i>poll-interval</i>&gt;</dt> 
<dd>How many milliseconds to wait between two polling intervals. If this value is too low, it will cause unnecessary wake-ups. If this value is too high, some key presses (press and release happen between two intervals) may not be noticed. This switch has no effect when running with <b>-R</b>. Default is 200ms.</dd> 
<dt><b>-d</b></dt> 
<dd>Start as a daemon, ie in the background.</dd> 
<dt><b>-p</b> &lt;<i>pid-file</i>&gt;</dt> 
<dd>Create a pid file with the specified filename. A pid file will only be created if the program is started in daemon mode.</dd> 
<dt><b>-t</b></dt> 
<dd>Only disable tapping and scrolling, not mouse movements, in response to keyboard activity.</dd> 
<dt><b>-k</b></dt> 
<dd>Ignore modifier keys when monitoring keyboard activity.</dd> 
<dt><b>-K</b></dt> 
<dd>Like -k but also ignore Modifier+Key combos.</dd> 
<dt><b>-R</b></dt> 
<dd>Use the XRecord extension for detecting keyboard activity instead of polling the keyboard state.</dd> 
<dt><b>-?</b></dt> 
<dd>Show the help message.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>Specifies the X server to contact.</dd>
</dl> <h2>EXIT CODES</h2>
<p>If syndaemon exists with a return code other than 0, the error encountered is as below.</p>
<dl> 
<dt><b>Exit code 1</b></dt> 
<dd>Invalid commandline argument.</dd> 
<dt><b>Exit code 2</b></dt> 
<dd>The connection to the X sever could not be established or no touchpad device could be found.</dd> 
<dt><b>Exit code 3</b></dt> 
<dd>The fork into daemon mode failed or the pid file could not be created.</dd> 
<dt><b>Exit code 4</b></dt> 
<dd>XRECORD requested but not available or usable on the server.</dd>
</dl> <h2>CAVEATS</h2>
<p>It doesn't make much sense to connect to a remote X server, because the daemon will then monitor the remote server for keyboard activity, but will disable the touchpad on the local machine.</p> <h2>AUTHORS</h2>
<p>Peter Osterlund &lt;petero2@telia.com&gt;.</p>
<dl> 
<dt>This man page was written by Mattia Dongili &lt;malattia@debian.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/1-synclient/">synclient</a>(1), <a href="/docs/linux/man/4-synaptics/">synaptics</a>(4)</p>
