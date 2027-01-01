---

title: "beep(1)"
name: "beep"
section: "1"
letter: "b"
url: "/docs/linux/man/1-beep/"
description: "beep – beep the pc speaker any number of ways"
---

<p>beep – beep the pc speaker any number of ways</p> <h2>SYNOPSIS</h2>
<pre><code>beep [GLOBALS] [-f FREQ] [-l LEN] [-r REPEATS] [&lt;-d|-D&gt; DELAY] [-s] [-c]
beep [GLOBALS] &lt;TONE_OPTIONS&gt; [-n|--new] &lt;TONE_OPTIONS&gt;
beep &lt;-h|--help&gt;
beep &lt;-v|-V|--version&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>beep</b> allows the user to control the PC speaker with precision, allowing different sounds to indicate different events. While <b>beep</b> can be run quite happily on the command line, <b>beep</b>'s intended use is within shell/perl scripts, notifying the user when something interesting occurs. Of course, it has no notion of what <i>IS</i> interesting, but it is good at the notifying part.</p>
<p>All options have default values, meaning that just typing '<b>beep</b>' will work. If an option is specified more than once on the command line, subsequent options override their predecessors. So '<b>beep</b> -f 200 -f 300' will beep at 300Hz.</p>
<p>All durations are given in a unit of milliseconds, frequencies as Hertz, and the number of repeats is a dimensionless number.</p> <h2>OPTIONS</h2> <h3>Global options</h3>
<dl> 
<dt><b>-e DEVICE</b><i>,</i><b> <b>--device=</b></b><i><b>DEVICE</b></i></dt> 
<dd>Explicitly set the device <b>beep</b> shall use to generate beep tones. When not given a device explicitly, <b>beep</b> runs through an internal list of devices until one appears to work.</dd> 
<dt><b>--debug</b>, <b>--verbose</b></dt> 
<dd>Make the <b>beep</b> program more verbose.</dd>
</dl> <h3>Tone options</h3>
<dl> 
<dt><b>-f </b><i>FREQ</i></dt> 
<dd>Beep with a tone frequency of <i>FREQ</i> Hz, where 0 &lt; <i>FREQ</i> &lt; 20000. As a general ballpark, the regular terminal beep is around 750Hz. For backwards compatibility, you can give <i>FREQ</i> as a floating point number, but <b>beep</b> will round that to integer values as the kernel APIs expect them. Default value: 440 Hz.</dd> 
<dt><b>-l </b><i>LEN</i></dt> 
<dd>Beep for a tone length of <i>LEN</i> milliseconds. Default value: 200 ms.</dd> 
<dt><b>-r </b><i>REPEATS</i></dt> 
<dd>Repeat the tone including delays <i>REPEATS</i> times. Default value: 1 tone, not repeated.</dd> 
<dt><b>-d </b><i>DELAY | </i><b>-D </b><i>DELAY</i></dt> 
<dd>Specify a delay of <i>DELAY</i> milliseconds between repetitions. Small letter <b>-d</b> specifies that this delay should only occur <i>between</i> beeps, that is, it should <i>not</i> occur after the last repetition. Capital letter <b>-D</b> specifies that the delay should occur after every repetition, <i>including</i> after the last one. Normally, <b>-d</b> is what you want, but if, for example, you are stringing several <b>beep</b> commands together to play the star wars anthem, you may want control over every delay. Default value: 100 ms delay between beeps with no delay after the last beep.</dd> 
<dt><b>-n</b>, <b>--new</b></dt> 
<dd>The <b>--new</b> option allows you to chain multiple beeps together on a single command line. Each time the <b>--new is used, </b><b>beep</b> starts treating all further arguments as though they were for a new beep. So for example: <p> <br/> <b>beep</b> -f 1000 -n -f 2000 -n -f 1500</p> <p>would produce a sequence of three beeps, the first with a frequency of 1000Hz (and otherwise default values), then a second beep with a frequency of 2000Hz (again, with things like delay and reps being set to their defaults), then a third beep, at 1500Hz. This is different from specifying a <b>-r</b> value, since <b>-r</b> repeats the same beep multiple times, whereas <b>--new</b> allows you to specify different beeps. After a <b>--new</b>, the new beep is created with all the default values, and any of these can be specified without altering values for preceding (or later) beeps. See the <b>EXAMPLES</b> section if this managed to confuse you.</p> </dd> 
<dt><b>-s</b>, <b>-c</b></dt> 
<dd>Both the <b>-s</b> and the <b>-c</b> option put <b>beep</b> into input processing mode, reading from <i>stdin</i> and copying all received data to <i>stdout</i>. This makes it easy to slip <b>beep</b> into a text processing pipeline to acoustically monitor the data flow within that pipeline. See the <b>EXAMPLES</b> section.</dd>
</dl> <dl> 
<dt><b>-c</b></dt> 
<dd>Beep after every character received.</dd> 
<dt><b>-s</b></dt> 
<dd>Beep after every set of data received. Usually, this means after newlines occur in text processing pipes.</dd>
</dl>
<p>In a sequence of notes specified with one or more occurrences of <b>-n</b> or <b>--new</b>, it only makes sense to have one single note marked with either <b>-s</b> or <b>-c</b> attached to it. Then <b>beep</b> will beep all notes until it reaches that marked note, then repeat the marked note according to the input it receives, and once the input has reached EOF, <b>beep</b> will continue with the remainder of the note sequence.</p>
<p>The behaviour of <b>beep</b> with more than one note marked with <b>-s</b> or <b>-c</b> is undefined.</p> <h3>Other Actions</h3>
<p><b>-h</b>, <b>--help</b> Display <b>beep</b> usage info and exit.</p>
<dl> 
<dt><b>-v</b>, <b>-V</b>, <b>--version</b></dt> 
<dd>Display <b>beep</b> version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>When successful, <b>beep</b> returns with exit code 0.</p>
<p>Any non-0 exit code means <b>beep</b> has encountered an error and has bailed out.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>BEEP_LOG_LEVEL</b></dt> 
<dd>When set to a number between -999 and 999, <b>BEEP_LOG_LEVEL</b> will be used as the default loglevel until overridden by a command line parameter.</dd>
</dl> <h2>FILES</h2>
<p>The device files <b>beep</b> uses by default are the following: <br/> /dev/input/by-path/platform-pcspkr-event-spkr <br/> /dev/tty0 <br/> /dev/vc/0</p> <h2>NOTES</h2> <h3>Devices and Permissions</h3>
<p>When you run <b>beep</b> without explicitly giving a device to use, <b>beep</b> tries opening the following devices in sequence until one succeeds:</p>
<dl> 
<dt><b>/dev/input/by-path/platform-pcspkr-event-spkr</b></dt> 
<dd>Uses the evdev API, and system administrator can allow access to any set of users and groups using the normal file permissions.</dd> 
<dt><b>/dev/tty0</b></dt> 
<dd>Uses the console API, and the kernel insists you are root or own the TTY.</dd> 
<dt><b>/dev/vc/0</b></dt> 
<dd>Uses the console API, and the kernel insists you are root or own the TTY.</dd>
</dl>
<p><b>beep</b> does not support running as setuid root or via <b><a href="/docs/linux/man/1-sudo/">sudo</a></b>(1)<b>.</b></p>
<p>For non-root uses, the system administrator can set up a <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) rule to allow write access to <b>/dev/input/by-path/platform-pcspkr-event-spkr</b> for certain users and/or user groups. For details, see the <b>beep</b> <b>/usr/share/doc/beep/PERMISSIONS.md</b> file.</p> <h3>APIs</h3>
<dl> 
<dt>evdev</dt> 
<dd>Uses the input event device driver, which means running <b><a href="/docs/linux/man/2-write/">write</a></b>(2) on <b>/dev/input/by-path/platform-pcspkr-event-spkr</b>.</dd> 
 
<dd>The permissions to this device file can be set up such that beep can be run by any non-root user the system administrator wants to.</dd> 
 
<dd>Opening this device takes on the order of magnitude of 20ms in the Linux kernel for every time you start the <b>beep</b> command. Therefore, if you need to play multiple notes in a rhythmical sequence for a melody, use one <b>beep</b> command invocation with multiple notes, not several <b>beep</b> invocations playing one note each.</dd> 
<dt>console</dt> 
<dd>Uses the ancient console API, which means running the <b>KIOCSOUND</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) on a tty device like <b>/dev/tty0 </b>or <b>/dev/vc/0.</b></dd> 
 
<dd>This requires being root, unless the non-root user happens be logged into the virtual console and be using that specific virtual console device like e.g. <b>/dev/tty4</b>. This makes the console driver useless for non-root users logged in via ssh, and often X11 or Wayland.</dd> 
 
<dd>Use the evdev API instead.</dd>
</dl> <h3>Concurrent Invocations</h3>
<p>Concurrent invocations of <b>beep</b> are not supported. There is only one tone generator in the PC hardware, and we do not manage access to that shared resource in any way. So if a first <b>beep -f 1000 -l 10000</b> process starts a long 10 second beep with 1000Hz, and 2 seconds later a second quick <b>beep -f 2050 -l 100</b> with 2050Hz comes in, you will hear that 2050Hz beep for 100ms, and then silence as the quick beep silences the tone generator. Now you will not hear that the first <b>beep</b> process is still running after having waited for the first 2100ms of its 10000ms. You will also not hear that the first <b>beep</b> process will silence the already silent speaker 7900ms later, i.e. 10000ms after the first <b>beep</b> started.</p> <h3>Sound Volume</h3>
<p>The PC speaker hardware has no way to explicitly set the volume of a beep.</p>
<p>If you have a <i>standalone PC</i>, however, chances are you have a piezo beeper connected to the mainboard. If you prioritize a loud beep over a certain frequency beep, you can choose to beep at a frequency close to the resonance frequency of the piezo beeper. Typical piezo beepers have a resonance frequency around 2000Hz, so you can test frequencies around that range. The author's piezo beeper is the loudest at about 2050Hz.</p>
<p>If you have a <i>PC laptop</i>, chances are that your laptop will not have a piezo beeper hardware inside and that it will route the output of the pcspkr circuit to the laptop's internal speakers via the sound card mixer. In that case, you can and/or must change the mixer level for the beeper using a sound card mixer application.</p> <h3>Frequency Table</h3>
<p>This frequency table might come in handy for translating musical notes to frequencies. The frequencies are rounded to integer numbers as the kernel driver only works with integers. The column for <b>octave 4</b> is the octave of middle C.</p>
<table style="border-style: solid;"> <tr> <td style="text-align: center; border-right-style: solid;"><b>note</b></td> <td colspan="4" style="text-align: center;"><b>octave</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>name</b></td> <td style="text-align: center;"><b>3</b></td> <td style="text-align: center;"><b>4</b></td> <td style="text-align: center;"><b>5</b></td> <td style="text-align: center;"><b>6</b></td> </tr> <tr> </tr> <tr> <td style="text-align: center; border-right-style: solid;">C</td> <td style="text-align: right;">131</td> <td style="text-align: right;">262</td> <td style="text-align: right;">523</td> <td style="text-align: right;">1047</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">C#</td> <td style="text-align: right;">139</td> <td style="text-align: right;">277</td> <td style="text-align: right;">554</td> <td style="text-align: right;">1109</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">D</td> <td style="text-align: right;">147</td> <td style="text-align: right;">294</td> <td style="text-align: right;">587</td> <td style="text-align: right;">1175</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">D#</td> <td style="text-align: right;">156</td> <td style="text-align: right;">311</td> <td style="text-align: right;">622</td> <td style="text-align: right;">1245</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">E</td> <td style="text-align: right;">165</td> <td style="text-align: right;">330</td> <td style="text-align: right;">659</td> <td style="text-align: right;">1319</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">F</td> <td style="text-align: right;">175</td> <td style="text-align: right;">349</td> <td style="text-align: right;">698</td> <td style="text-align: right;">1397</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">F#</td> <td style="text-align: right;">185</td> <td style="text-align: right;">370</td> <td style="text-align: right;">740</td> <td style="text-align: right;">1480</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">G</td> <td style="text-align: right;">196</td> <td style="text-align: right;">392</td> <td style="text-align: right;">784</td> <td style="text-align: right;">1568</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">G#</td> <td style="text-align: right;">208</td> <td style="text-align: right;">415</td> <td style="text-align: right;">831</td> <td style="text-align: right;">1661</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">A</td> <td style="text-align: right;">220</td> <td style="text-align: right;">440</td> <td style="text-align: right;">880</td> <td style="text-align: right;">1760</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">A#</td> <td style="text-align: right;">233</td> <td style="text-align: right;">466</td> <td style="text-align: right;">932</td> <td style="text-align: right;">1865</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">B</td> <td style="text-align: right;">247</td> <td style="text-align: right;">494</td> <td style="text-align: right;">988</td> <td style="text-align: right;">1976</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">C</td> <td style="text-align: right;">262</td> <td style="text-align: right;">523</td> <td style="text-align: right;">1047</td> <td style="text-align: right;">2093</td> </tr>
</table> <h2>BUGS</h2>
<p>Report bugs to <a href="https://github.com/spkr-beep/beep/issues">https://github.com/spkr-beep/beep/issues</a>.</p> <h2>EXAMPLES</h2>
<p>At its simplest (yet still effective)</p>
<p> <br/> <b>beep</b></p>
<p>A more interesting standalone setup</p>
<p> <br/> <b>beep</b> -f 300.7 -r 2 -d 100 -l 400</p>
<p>As part of a log watching pipeline</p>
<p> <br/> tail -f /var/log/xferlog | grep 'passwd' | <b>beep</b> -f 1000 -r 5 -s</p>
<p>When using -c mode, I recommend using a short -D, and a shorter -l, so that the beeps do not blur together. Something like this will get you a cheesy 1970's style beep-as-you-type-each-letter effect</p>
<p> <br/> cat file | <b>beep</b> -c -f 400 -D 50 -l 10</p>
<p>A highly contrived example of -n/--new usage</p>
<p> <br/> <b>beep</b> -f 1000 -r 2 -n -r 5 -l 10 --new</p>
<p>will produce first two 1000Hz beeps, then 5 beeps at the default tone, but only 10ms long each, followed by a third beep using all the default settings (since none are specified).</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/beep/README.md</b>, <b>/usr/share/doc/beep/PERMISSIONS.md</b>, <a href="https://github.com/spkr-beep/beep">https://github.com/spkr-beep/beep</a></p>
