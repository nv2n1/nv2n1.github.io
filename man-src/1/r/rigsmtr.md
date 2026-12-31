---

title: "rigsmtr(1)"
name: "rigsmtr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rigsmtr/"
description: "rigsmtr – measure S-Meter vs azimuth using Hamlib"
---

<p>rigsmtr – measure S-Meter vs azimuth using Hamlib</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rigsmtr</code></td> <td>[<b>-hvV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-s</b> <i>baud</i>] [<b>-c</b> <i>id</i>] [<b>-C</b> <i>parm=val</i>] [<b>-M</b> <i>id</i>] [<b>-R</b> <i>device</i>] [<b>-S</b> <i>baud</i>] [<b>-N</b> <i>parm=val</i>] [<i>time_step</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>rigsmtr</b> uses <b>Hamlib</b> to control a radio to measure S-Meter value versus antenna azimuth.</p>
<p>It rotates the antenna from minimum azimuth to maximum azimuth. Every second, or <i>time_step</i> if specified in seconds, it retrieves the signal strength. Azimuth in degrees and the corresponding S-Meter level in dB relative to S9 are then printed on <b>stdout</b>.</p>
<p>To work correctly, rigsmtr needs a radio that could measure S-Meter and a Hamlib backend that is able to retrieve it, connected to a Hamlib supported rotator.</p>
<p>Keep in mind that Hamlib is BETA level software. While a lot of backend libraries lack complete radio support, the basic functions are usually well supported.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options.</p>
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
<dt><b>-M</b>, <b>--rot-model</b>=<b><i>id</i></b></dt> 
<dd>Select rotator model number.</dd>
<dd>See model list (use “rotctl -l”).</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--rot-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the rotator.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd></dl>
<dl> 
<dt><b>-S</b>, <b>--rot-serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set rotator serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from rotator backend capabilities as the default.</dd></dl>
<dl> 
<dt><b>-N</b>, <b>--rot-set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set rotator configuration parameter(s), e.g. <i>stop_bits=2</i>.</dd>
<dd>Use the <b>-L</b> option of <b>rotctl</b> for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose mode, cumulative (see <b>DIAGNOSTICS</b> below).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of <b>rigsmtr</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--rot-set-conf</b> options.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXIT STATUS</h2>
<p><b>rigsmtr</b> exits with:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if all operations completed normally;</dd> 
<dt><b>1</b></dt> 
<dd>if there was an invalid command line option or argument;</dd> 
<dt><b>2</b></dt> 
<dd>if an error was returned by <b>Hamlib</b>;</dd> 
<dt><b>3</b></dt> 
<dd>if the radio doesn't have the required capabilities.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Collect S-Meter readings on a TS-850 while an EasycommII rotator makes a full 360° rotation and record measurements in the file <i>csmtr</i> (typed text shown in bold):</p>

<pre>$<b> rigsmtr -m 2009 -r /dev/ttyS1 -M 202 &gt; csmtr</b>
</pre><p>After completion the file <i>csmtr</i> contains lines such as:</p>

<pre>0 -47
30 -40
60 -22
90 -3
120 10
150 1
180 -11
210 -24
240 -35
270 -42
300 -48
330 -51
360 -49
</pre><p>The results can be plotted with <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1):</p>

<pre>$<b> gnuplot</b>
<b>set angles degrees</b>
<b>set polar</b>
<b>set grid polar 15.</b>
<b>unset border</b>
<b>unset param</b>
<b>set style data line</b>
<b>set rrange [-60:60]</b>
<b>set xrange [-60:60]</b>
<b>set yrange [-60:60]</b>
<b>plot csmtr</b>
</pre><h2>BUGS</h2>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2007-2009 Stephane Fillod <br/> Copyright © 2018-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1), <b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1), <b><a href="/docs/linux/man/1-rotctl/">rotctl</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
