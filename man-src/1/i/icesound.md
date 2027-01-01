---
title: "icesound(1)"
name: "icesound"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icesound/"
description: "icesound [OPTIONS]"
---

<h3>NAME</h3>
<pre> icesound - play audio files when interesting GUI events happen
</pre> <h3>SYNOPSIS</h3>
<p><b>icesound</b> [<i>OPTIONS</i>]</p> <h3>DESCRIPTION</h3>
<p>The <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) window manager generates so-called GUI events in response to interesting actions, like opening or closing of application windows, switching of workspace, etc. GUI events are a property of the X root window. <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) updates this property whenever a new GUI event occurs. Interested applications can listen for changes to this property. There are nearly twenty GUI events defined.</p>
<p><b>icesound</b> responds to these GUI events by playing audio files. These sound files are <i>.wav</i> files located in a <i>sounds</i> sub-directory in one of the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) configuration directories.</p>
<p><b>icesound</b> supports several common audio interfaces. These are: ALSA, OSS and libAO. These must be enabled during configuration. ALSA, OSS and libAO all require support for libsndfile, which is a very common library to read audio files.</p>
<dl> 
<dt><b>ALSA</b></dt> 
<dd><b>ALSA</b> is rather involved to program and it works, but this could use more testing. It plays at most one sound at a time.</dd> 
<dt><b>LibAO</b></dt> 
<dd><b>LibAO</b> is a cross-platform audio output library which is a convenient wrapper around a significant number of common audio interfaces. It has a simple configuration file which is documented in the <b><a href="/docs/linux/man/5-libao-conf/">libao.conf</a></b>(5) manual page.</dd> 
<dt><b>OSS</b></dt> 
<dd>The <i>Open Sound System (OSS)</i> is a cross-platform sound interface, which is fully supported by <b>icesound</b>.</dd>
</dl>
<p>When multiple audio interfaces are available <b>icesound</b> will examine them all until it finds one which it can connect to and then use that one. By default it prefers them in the order of: <b>AO</b>, <b>ALSA</b>, <b>OSS</b>.</p> <h3>OPTIONS</h3> <h3>SPECIFIC OPTIONS</h3>
<dl> 
<dt><b>-d</b>, <b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X11 display used by <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) (default: $DISPLAY).</dd> 
<dt><b>-s</b>, <b>--sample-dir</b>=<i>DIRECTORY</i></dt> 
<dd>Specifies a directory with sound files. The default is: <i>$HOME</i><i>/.config/icewm/sounds</i>, <i></i><i>$HOME</i><i>/.icewm/sounds</i>, <i>CFGDIR/sounds</i> and <i>LIBDIR/sounds</i>. See the output of &quot;icewm --directories&quot;.</dd> 
<dt><b>-i</b>, <b>--interface</b>={<b>AO</b>|<b>ALSA</b>|<b>OSS</b>}[,{<b>AO</b>|<b>ALSA</b>|<b>OSS</b>}]*</dt> 
<dd>Specifies the audio output interfaces. One or more of: <b>AO</b>, <b>ALSA</b>, <b>OSS</b> separated by comma's (&quot;,&quot;).</dd> 
<dt><b>-D</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>Backwards compatibility only: the default device. Please prefer one of the <b>-A</b>, <b>-O</b> or <b>-S</b> options.</dd> 
<dt><b>-O</b>, <b>--oss</b>=<i>DEVICE</i></dt> 
<dd>Specifies the OSS device (default: <i>/dev/dsp</i>).</dd> 
<dt><b>-A</b>, <b>--alsa</b>=<i>DEVICE</i></dt> 
<dd>Specifies the ALSA device (default: &quot;default&quot;).</dd> 
<dt><b>-z</b>, <b>--snooze</b>=<i>MILLISECONDS</i></dt> 
<dd>Specifies the snooze interval between sound events in milliseconds. Default is 500 milliseconds.</dd> 
<dt><b>-p</b>, <b>--play</b>=<i>SOUND</i></dt> 
<dd>Plays the given sound (name or number) and exits.</dd> 
<dt><b>-l</b>, <b>--list-files</b></dt> 
<dd>Lists the available sound file paths and exits.</dd> 
<dt><b>--list-sounds</b></dt> 
<dd>Lists the supported sound file names and exits.</dd> 
<dt><b>--list-interfaces</b></dt> 
<dd>Lists the supported audio interfaces and exits.</dd> 
<dt><b>-o</b>, <b>--output=FILE</b></dt> 
<dd>Redirect all output to <i>FILE</i>. A leading tilde or environment variable is expanded.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose and print some information when sound events occur.</dd>
</dl> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief usage statement to <i>stdout</i> and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version to <i>stdout</i> and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions to <i>stdout</i> for the program and exit.</dd>
</dl> <h3>EXIT STATUS</h3>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>General error.</dd> 
<dt><b>2</b></dt> 
<dd>Command line error.</dd> 
<dt><b>3</b></dt> 
<dd>Subsystems error (i.e cannot connect to server).</dd>
</dl> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b><a href="/docs/linux/man/5-libao-conf/">libao.conf</a></b>(5), <b><a href="/docs/linux/man/1-padsp/">padsp</a></b>(1), <b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1), <b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a></b>(1).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
