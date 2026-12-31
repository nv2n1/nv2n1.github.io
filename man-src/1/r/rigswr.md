---

title: "rigswr(1)"
name: "rigswr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rigswr/"
description: "rigswr – measure VSWR vs frequency."
---

<p>rigswr – measure VSWR vs frequency.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rigswr</code></td> <td>[<b>-hvV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-s</b> <i>baud</i>] [<b>-c</b> <i>id</i>] [<b>-C</b> <i>parm=val</i>] [<b>-p</b> <i>device</i>] [<b>-P</b> <i>type</i>] start_freq stop_freq [<i>freq_step</i>]</td> </tr>
</table><table> <tr> <td><code></code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>rigswr</b> uses <b>Hamlib</b> to control a radio to measure VSWR (Voltage Standing Wave Ratio) over a frequency range.</p>
<p>It scans frequencies from <i>start_freq</i> to <i>stop_freq</i> with an optional increment of <i>freq_step</i> (default step is 100 kHz). All values must be entered as an integer in Hertz (cycles per second).</p>
<p><b>Note</b>: <b>rigswr</b> assumes that <i>start_freq</i> is less than or equal to <i>stop_freq</i>. If it is greater, <b>rigswr</b> will exit without doing anything.</p>
<p>For each frequency, it transmits at 25% of total POWER during 0.5 second in CW mode and reads VSWR.</p>
<p>Frequency and the corresponding VSWR are then printed on <b>stdout</b>.</p>
<p>To work correctly, <b>rigswr</b> needs a radio that can measure VSWR and a <b>Hamlib</b> backend that supports reading VSWR from the radio.</p>
<p>Keep in mind that Hamlib is BETA level software. While a lot of backend libraries lack complete radio support, the basic functions are usually well supported.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>id</i></b></dt> 
<dd>Select radio model number.</dd>
<dd>See model list (use “rigctl -l”).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--rig-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the radio.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set radio serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from radio backend capabilities as the default.</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--civaddr</b>=<b><i>id</i></b></dt> 
<dd>Use <i>id</i> as the CI-V address to communicate with the radio.</dd>
<dd>Only useful for Icom and some Ten-Tec radios.</dd> 
 
<dd><b>Note</b>: The <i>id</i> is in decimal notation, unless prefixed by <i>0x</i>, in which case it is hexadecimal.</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set radio configuration parameter(s), e.g. <i>stop_bits=2</i>.</dd>
<dd>Use the <b>-L</b> option of <b>rigctl</b> for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--ptt-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the Push-To-Talk port using a device file as with the <b>-r</b> option above.</dd>
<dd>This is only needed if the radio doesn't have CAT PTT control and requires a separate device port to key the transmitter.</dd></dl>
<dl> 
<dt><b>-P</b>, <b>--ptt-type</b>=<b><i>type</i></b></dt> 
<dd>Use <i>type</i> of Push-To-Talk device.</dd>
<dd>Supported types are RIG (CAT), DTR, RTS, PARALLEL, NONE.</dd></dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose mode, cumulative (see <b>DIAGNOSTICS</b> below).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of <b>rigswr</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> option.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXIT STATUS</h2>
<p><b>rigswr</b> exits with:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if all operations completed normally;</dd> 
<dt><b>1</b></dt> 
<dd>if there was an invalid command line option or argument;</dd> 
<dt><b>2</b></dt> 
<dd>if an error was returned by <b>Hamlib</b>;</dd> 
<dt><b>3</b></dt> 
<dd>if the rig doesn't have the required capabilities.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Scans frequencies between 14.000 MHz and 14.200 MHz with 50 kHz step on a TS-850 and records VSWR measurements in file <i>cswr</i> (typed text shown in bold):</p>

<pre>$<b> rigswr -m 2009 -r /dev/ttyS1 14000000 14200000 50000 &gt; cswr</b>
</pre><p>After completion, <i>cswr</i> contains the following lines:</p>

<pre>14000000 1.50
14050000 1.31
14100000 1.22
14150000 1.07
14200000 1.07
</pre><p>The result can be plotted with <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1):</p>

<pre>$<b> gnuplot</b>
<b>set data style linespoints</b>
<b>set grid</b>
<b>plot cswr</b>
</pre><h2>BUGS</h2>
<p>Depending on keyer/QSK setup, transmissions in CW mode may not be modulated thus possibly giving a wrong result. Please report this situation if it happens.</p>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2004 Thierry Leconte <br/> Copyright © 2004-2011 Stephane Fillod <br/> Copyright © 2007,2018-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1), <b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
