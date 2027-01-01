---
title: "rigctlsync(1)"
name: "rigctlsync"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rigctlsync/"
description: "rigctlsync – synchronize a rig to SDR# (or other rig)"
---

<p>rigctlsync – synchronize a rig to SDR# (or other rig)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rigctlsync</code></td> <td>[<b>-hlLuV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-R</b> <i>device</i>] [<b>-s</b> <i>baud</i>] [<b>-S</b> <i>baud</i>] [<b>-c</b> <i>id</i>] [<b>-C</b> <i>parm=val</i>] [<b>-B</b>] [<b>-v</b>[<b>-Z</b>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Allows you to synchronize frequency from a rig to SDR#. Best when used with rigctld, FlRig, or a multiport radio.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>id</i></b></dt> 
<dd>Select radio model number.</dd>
<dd>See model list (use “rigctlsync -l”).</dd> 
 
<dd><b>Note</b>: <b>rigctlsync</b> (or third party software using the C API) will use radio model 2 for <b>NET rigctl</b> (communicating with <b>rigctld</b>).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--rig-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the radio.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd> 
 
<dd>The special string “uh-rig” may be given to enable micro-ham device support.</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--rig-file2</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of one of the virtual com ports -- your program will connect to the other com port of the virtual pair.</dd> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from radio backend capabilities (set by <b>-m</b> above) as the default.</dd></dl>
<dl> 
<dt><b>-S</b>, <b>--serial-speed2</b>=<b><i>baud</i></b></dt> 
<dd>Set serial speed to <i>baud</i> rate for virtual com port (see <b>-R</b>).</dd>
<dd>Uses maximum serial speed from radio backend capabilities (set by <b>-m</b> above) as the default.</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--civaddr</b>=<b><i>id</i></b></dt> 
<dd>Use <i>id</i> as the CI-V address to communicate with the rig.</dd>
<dd>Only useful for Icom and some Ten-Tec rigs.</dd> 
 
<dd><b>Note</b>: The <i>id</i> is in decimal notation, unless prefixed by <i>0x</i>, in which case it is hexadecimal.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--show-conf</b></dt> 
<dd>List all config parameters for the radio defined with <b>-m</b> above.</dd> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set radio configuration parameter(s), e.g. <i>stop_bits=2</i>.</dd>
<dd>Use the <b>-L</b> option above for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--dump-caps</b></dt> 
<dd>Dump capabilities for the radio defined with <b>-m</b> above and exit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all model numbers defined in <b>Hamlib</b> and exit.</dd>
<dd>The list is sorted by model number.</dd> 
 
<dd><b>Note</b>: In Linux the list can be scrolled back using <b>Shift-PageUp</b>/<b>Shift-PageDown</b>, or using the scrollbars of a virtual terminal in X or the cmd window in Windows. The output can be piped to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1), e.g. “rigctl -l | more”.</dd></dl>
<dl> 
<dt><b>-n</b>, <b>--no-restore-ai</b></dt> 
<dd><b>rigctl</b> restores the state of auto information (AI) on the controlled rig.</dd>
<dd>If this is not desired, for example if you are using <b>rigctl</b> to turn AI mode on or off, pass this option.</dd></dl>
<dl> 
<dt><b>-B</b>, <b>--mapa2b</b></dt> 
<dd>Maps set_freq on VFOA to VFOB instead. This allows using CW skimmer with the rig in split mode and clicking on a frequency in CW skimmer will set VFOB to the transmit frequency.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose mode, cumulative (see <b>DIAGNOSTICS</b> below).</dd> 
<dt><b>-Z</b>, <b>--debug-time-stamps</b></dt> 
<dd>Enable time stamps for the debug messages.</dd>
<dd>Use only in combination with the <b>-v</b> option as it generates no output on its own.</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of <b>rigctl</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXIT STATUS</h2>
<p><b>rigctlsync</b> exits with:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if all operations completed normally;</dd> 
<dt><b>1</b></dt> 
<dd>if there was an invalid command line option or argument;</dd> 
<dt><b>2</b></dt> 
<dd>if an error was returned by <b>Hamlib</b>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Start <b>rigctlsync</b> with FLRig as the Hamlib model</p>

<pre>$<b> rigctlsync -m 4 -M 9 -R 192.168.1.1:4532</b>
</pre><p>The following diagram shows the communications flow that allows N1MM Logger+ to communicate with a radio connected to Flrig:</p>

<pre>Flrig -&gt;&lt;- rigctlcom -&gt; COM9 &lt;- virt_port_pipe -&gt; COM10 &lt;- N1MM
</pre><h2>BUGS</h2>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2011 Stephane Fillod <br/> Copyright © 2000-2018 the Hamlib Group (various contributors) <br/> Copyright © 2010-2020 Nate Bargmann <br/> Copyright © 2019 Michael Black W9MDB</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>rigctld</b>(1), <b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1), <b><a href="/docs/linux/man/1-socat/">socat</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
