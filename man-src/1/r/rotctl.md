---

title: "rotctl(1)"
name: "rotctl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rotctl/"
description: "rotctl – control antenna rotators"
---

<p>rotctl – control antenna rotators</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rotctl</code></td> <td>[<b>-hiIlLuV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-R</b> <i>device2</i>] [<b>-s</b> <i>baud</i>] [<b>-t</b> <i>char</i>] [<b>-C</b> <i>parm=val</i>] [<b>-o</b> <i>azoffset</i>] [<b>-O</b> <i>eloffset</i>] [<b>-v</b>[<b>-Z</b>]] [<b>command</b>|<b>-</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Control antenna rotators.</p>
<p><b>rotctl</b> accepts <i>commands</i> from the command line as well as in interactive mode if none are provided on the command line.</p>
<p>Keep in mind that Hamlib is BETA level software. While a lot of backend libraries lack complete rotator support, the basic functions are usually well supported.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>id</i></b></dt> 
<dd>Select rotator model number.</dd>
<dd>See model list (use “rotctl -l”).</dd> 
 
<dd><b>Note</b>: <b>rotctl</b> (or third party software using the C API) will use rotator model 2 for <b>NET rotctl</b> (communicating with <b>rotctld</b>).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--rot-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the rotator.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--rot-file2</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the 2nd rotator. e.g. 2nd rotator used for elevation.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from rotator backend capabilities as the default.</dd></dl>
<dl> 
<dt><b>-t</b>, <b>--send-cmd-term</b>=<b><i>char</i></b></dt> 
<dd>Change the termination <i>char</i> for text protocol when using the <b>send_cmd</b> command.</dd>
<dd>The default value is ASCII CR (‘0x0D’). ASCII non-printing characters can be given as the ASCII number in hexadecimal format prepended with “0x”. You may pass an empty string for no termination char. The string “-1” tells <b>rotctl</b> to switch to binary protocol. See the <b>send_cmd</b> command for further explanation.</dd> 
 
<dd><b>Note</b>: The semicolon (‘;’) is a common terminator for rotators that accept ASCII character strings.</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--set-azoffset</b></dt> 
<dd>Azimuth correction floating point -- during set value is added, during get value is subtracted.</dd> 
<dt><b>-O</b>, <b>--set-eloffset</b></dt> 
<dd>Elevation correction floating point -- during set value is added, during get value is subtracted.</dd> 
<dt><b>-L</b>, <b>--show-conf</b></dt> 
<dd>List all configuration parameters for the rotator defined with <b>-m</b> above.</dd> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set rotator configuration parameter(s), e.g. <i>stop_bits=2</i>.</dd>
<dd>Use the <b>-L</b> option above for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--dump-caps</b></dt> 
<dd>Dump capabilities for the rotator defined with <b>-m</b> above and exit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all rotator model numbers defined in <b>Hamlib</b> and exit.</dd>
<dd>The list is sorted by model number.</dd> 
 
<dd><b>Note</b>: In Linux the list can be scrolled back using <b>Shift-PageUp</b>/<b>Shift-PageDown</b>, or using the scrollbars of a virtual terminal in X or the cmd window in Windows. The output can be piped to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1), e.g. “rotctl -l | more”.</dd></dl>
<dl> 
<dt><b>-i</b>, <b>--read-history</b></dt> 
<dd>Read previously saved command and argument history from a file (default <i>$HOME/.rotctl_history</i>) for the current session.</dd>
<dd>Available when <b>rotctl</b> is built with Readline support (see <b>READLINE</b> below).</dd> 
 
<dd><b>Note</b>: To read a history file stored in another directory, set the <b>ROTCTL_HIST_DIR</b> environment variable, e.g. “ROTCTL_HIST_DIR=$HOME/tmp rotctl -i”. When ROTCTL_HIST_DIR is not set, the value of <b>HOME</b> is used.</dd></dl>
<dl> 
<dt><b>-I</b>, <b>--save-history</b></dt> 
<dd>Write current session (and any previous session(s), if <b>-i</b> option is also given) command and argument history to a file (default <i>$HOME/.rotctl_history</i>) at the end of the current session.</dd>
<dd>Complete commands with arguments are saved as a single line to be recalled and used or edited. Available when <b>rotctl</b> is built with Readline support (see <b>READLINE</b> below).</dd> 
 
<dd><b>Note</b>: To write a history file in another directory, set the <b>ROTCTL_HIST_DIR</b> environment variable, e.g. “ROTCTL_HIST_DIR=$HOME/tmp rotctl -I”. When ROTCTL_HIST_DIR is not set, the value of <b>HOME</b> is used.</dd></dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose mode, cumulative (see <b>DIAGNOSTICS</b> below).</dd> 
<dt><b>-Z</b>, <b>--debug-time-stamps</b></dt> 
<dd>Enable time stamps for the debug messages.</dd>
<dd>Use only in combination with the <b>-v</b> option as it generates no output on its own.</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of <b>rotctl</b> and exit.</dd> 
<dt><b>-</b></dt> 
<dd>Stop option processing and read commands from standard input.</dd>
<dd>See <b>Standard Input</b> below.</dd></dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p>
<p>Be aware that the backend for the rotator to be controlled, or the rotator itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error code.</p> <h2>COMMANDS</h2>
<p>Commands can be entered either as a single char, or as a long command name. The commands are not prefixed with a dash as the options are. They may be typed in when in interactive mode or provided as argument(s) in command line interface mode. In interactive mode commands and their arguments may be entered on a single line (typed text shown in bold):</p>

<pre><b>P 123 45</b>
</pre><p>Since most of the <b>Hamlib</b> operations have a <b>set</b> and a <b>get</b> method, an upper case letter will often be used for a <b>set</b> method whereas the corresponding lower case letter refers to the <b>get</b> method. Each operation also has a long name; in interactive mode, prepend a backslash, ‘\’, to enter a long command name.</p>
<p>Example: Use “\get_info” in interactive mode to see the rotator's information.</p>
<dl> 
 
<dd><b>Note</b>: The backend for the rotator to be controlled, or the rotator itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error message.</dd>
</dl> <h3>Standard Input</h3>
<p>As an alternative to the <b>READLINE</b> interactive command entry or a single command for each run, <b>rotctl</b> features a special option where a single dash (‘-’) may be used to read commands from standard input (<b>stdin</b>). Commands must be separated by whitespace similar to the commands given on the command line. Comments may be added using the ‘#’ character, all text up until the end of the current line including the ‘#’ character is ignored.</p>
<p>A simple example:</p>

<pre>$<b> cat &lt;&lt;.EOF. &gt;cmds.txt</b>
&gt;<b> # File of commands</b>
&gt;<b> set_pos 180.0 10.0	# rotate</b>
&gt;<b> pause 30  # wait for action to complete</b>
&gt;<b> get_pos   # query rotator</b>
&gt;<b>.EOF.</b>
$<b> rotctl -m 1 - &lt;cmds.txt</b>
set_pos 180.0 10.0
pause 30
get_pos 180.000000
10.000000
$
</pre><h3>Rotator Commands</h3>
<p>A summary of commands is included below (In the case of <b>set</b> commands the quoted italicized string is replaced by the value in the description. In the case of <b>get</b> commands the quoted italicized string is the key name of the value returned.):</p>
<dl> 
<dt><b>Q</b>|<b>q</b>, exit rotctl</dt> 
<dd>Exit rotctl in interactive mode.</dd>
<dd>When rotctl is controlling the rotator directly, will close the rotator backend and port. When rotctl is connected to rotctld (rotator model 2), the TCP/IP connection to rotctld is closed and rotctld remains running, available for another TCP/IP network connection.</dd></dl>
<dl> 
<dt><b>P</b>, <b>set_pos</b> '<b><i>Azimuth</i></b>' '<b><i>Elevation</i></b>'</dt> 
<dd>Set position.</dd>
<dd>'<i>Azimuth</i>' and '<i>Elevation</i>' are floating point values.</dd> 
 
<dd>Azimuth can be -180 to 540 depending on the rotator to allow for rotators facing south and the capabilities of the rotator.</dd> 
 
<dd>Elevation can be -20 to 210 depending on the rotator.</dd> 
 
<dd>For example:</dd> 
 
<dd><pre><b>P 163.0 41.0</b>
    </pre> </dd> 
 
<dd><b>Note</b>: If the rotator does not support setting elevation (most do not) supply “0.0” for '<i>Elevation</i>'.</dd></dl>
<dl> 
<dt><b>p</b>, <b>get_pos</b></dt> 
<dd>Get position.</dd>
<dd>'<i>Azimuth</i>' and '<i>Elevation</i>' are returned as double precision floating point values.</dd></dl>
<dl> 
<dt><b>M</b>, <b>move</b> '<b><i>Direction</i></b>' '<b><i>Speed</i></b>'</dt> 
<dd>Move the rotator in a specific direction at the given rate.</dd>
<dd>'<i>Direction</i>' is an integer or keyword defined as ‘2’ = UP, ‘4’ = DOWN, ‘8’ = LEFT or CCW, ‘16’ = RIGHT or CW, ‘32’ = UP_LEFT or UP_CCW, ‘R64’ = UP_RIGHT = UP_CW, ‘128’ = DOWN_LEFT or DOWN_CCW, ‘256’ = DOWN_RIGHT or DOWN_CW</dd> 
 
<dd>'<i>Speed</i>' is an integer between 1 and 100. Use -1 for no change to current speed.</dd> 
 
<dd><b>Note</b>: Not all backends that implement the move command use the Speed value.</dd></dl>
<dl> 
<dt><b>S</b>, <b>stop</b></dt> 
<dd>Stop the rotator.</dd> 
<dt><b>K</b>, <b>park</b></dt> 
<dd>Park the rotator.</dd> 
<dt><b>C</b>, <b>set_conf</b> '<b><i>Token</i></b>' '<b><i>Value</i></b>'</dt> 
<dd>Set a configuration parameter.</dd>
<dd>'<i>Token</i>' is a string; see the <b>-C</b> option and the <b>-L</b> output.</dd> 
 
<dd>'<i>Value</i>' is a string of up to 20 characters.</dd></dl>
<dl> 
<dt><b>R</b>, <b>reset</b> '<b><i>Reset</i></b>'</dt> 
<dd>Reset the rotator.</dd>
<dd>'<i>Reset</i>' accepts an integer value of ‘1’ for “Reset All”.</dd></dl>
<dl> 
<dt><b>_</b>, <b>get_info</b></dt> 
<dd>Get miscellaneous information about the rotator.</dd>
<dd>Returns '<i>Info</i>' “Model Name” at present.</dd></dl>
<dl> 
<dt><b>dump_state</b></dt> 
<dd>Return certain state information about the rotator backend.</dd> 
<dt><b>1</b>, <b>dump_caps</b></dt> 
<dd>Not a real rot remote command, it just dumps capabilities, i.e. what the backend knows about this model, and what it can do.</dd> 
<dt><b>w</b>, <b>send_cmd</b> '<b><i>Cmd</i></b>'</dt> 
<dd>Send a raw command string to the rotator.</dd>
<dd>ASCII CR (or <b>--send-cmd-term</b> value, see <b>-t</b> option) is appended automatically at the end of the command for text protocols. For binary protocols, enter hexadecimal values as “\0xAA\0xBB”.</dd></dl> <h3>Locator Commands</h3>
<p>These commands offer conversions of Degrees Minutes Seconds to other formats, <b>Maidenhead</b> square locator conversions and distance and azimuth conversions.</p>
<dl> 
<dt><b>L</b>, <b>lonlat2loc</b> '<b><i>Longitude</i></b>' '<b><i>Latitude</i></b>' '<b><i>Loc Len</i></b>'</dt> 
<dd>Returns the <b>Maidenhead</b> '<i>Locator</i>' for the given '<i>Longitude</i>' and '<i>Latitude</i>'.</dd>
<dd>Floating point values are supplied. The precision of the returned square is controlled by '<i>Loc Len</i>' which should be an even numbered integer value between 2 and 12.</dd> 
 
<dd>For example:</dd> 
 
<dd><pre><b>L -170.0 -85.0 12</b>
    </pre> </dd> 
 
<dd>returns:</dd> 
 
<dd><pre>Locator: AA55AA00AA00
    </pre> </dd></dl>
<dl> 
<dt><b>l</b>, <b>loc2lonlat</b> '<b><i>Locator</i></b>'</dt> 
<dd>Returns '<i>Longitude</i>' and '<i>Latitude</i>' in decimal degrees at the approximate center of the requested <b>Maidenhead</b> grid square.</dd>
<dd>'<i>Locator</i>' can be from 2 to 12 characters in length.</dd> 
 
<dd>West longitude is expressed as a negative value.</dd> 
 
<dd>South latitude is expressed as a negative value.</dd> 
 
<dd>For example:</dd> 
 
<dd><pre><b>l AA55AA00AA00</b>
    </pre> </dd> 
 
<dd>returns:</dd> 
 
<dd><pre>Longitude: -169.999983 Latitude: -84.999991
    </pre> </dd> 
 
<dd><b>Note</b>: Despite the use of double precision variables internally, some rounding error occurs.</dd></dl>
<dl> 
<dt><b>D</b>, <b>dms2dec</b> '<b><i>Degrees</i></b>' '<b><i>Minutes</i></b>' '<b><i>Seconds</i></b>' '<b><i>S/W</i></b>'</dt> 
<dd>Returns '<i>Dec Degrees</i>', a signed floating point value.</dd>
<dd>'<i>Degrees</i>' and '<i>Minutes</i>' are integer values.</dd> 
 
<dd>'<i>Seconds</i>' is a floating point value.</dd> 
 
<dd>'<i>S/W</i>' is a flag with ‘1’ indicating South latitude or West longitude and ‘0’ North or East (the flag is needed as computers don't recognize a signed zero even though only the '<i>Degrees</i>' value is typically signed in DMS notation).</dd></dl>
<dl> 
<dt><b>d</b>, <b>dec2dms</b> '<b><i>Dec Degrees</i></b>'</dt> 
<dd>Returns '<i>Degrees</i>' '<i>Minutes</i>' '<i>Seconds</i>' '<i>S/W</i>'.</dd>
<dd>Values are as in <b>dms2dec</b> above.</dd></dl>
<dl> 
<dt><b>E</b>, <b>dmmm2dec</b> '<b><i>Degrees</i></b>' '<b><i>Dec Minutes</i></b>' '<b><i>S/W</i></b>'</dt> 
<dd>Returns '<i>Dec Degrees</i>', a signed floating point value.</dd>
<dd>'<i>Degrees</i>' is an integer value.</dd> 
 
<dd>'<i>Dec Minutes</i>' is a floating point value.</dd> 
 
<dd>'<i>S/W</i>' is a flag as in <b>dms2dec</b> above.</dd></dl>
<dl> 
<dt><b>e</b>, <b>dec2dmmm</b> '<b><i>Dec Deg</i></b>'</dt> 
<dd>Returns '<i>Degrees</i>' '<i>Minutes</i>' '<i>S/W</i>'.</dd>
<dd>Values are as in <b>dmmm2dec</b> above.</dd></dl>
<dl> 
<dt><b>B</b>, <b>qrb</b> '<b><i>Lon 1</i></b>' '<b><i>Lat 1</i></b>' '<b><i>Lon 2</i></b>' '<b><i>Lat 2</i></b>'</dt> 
<dd>Returns '<i>Distance</i>' and '<i>Azimuth</i>'.</dd>
<dd>'<i>Distance</i>' is in km.</dd> 
 
<dd>'<i>Azimuth</i>' is in degrees.</dd> 
 
<dd>Supplied <i>Lon</i>/<i>Lat</i> values are signed floating point numbers.</dd></dl>
<dl> 
<dt><b>A</b>, <b>a_sp2a_lp</b> '<b><i>Short Path Deg</i></b>'</dt> 
<dd>Returns '<i>Long Path Deg</i>'.</dd>
<dd>Both the supplied argument and returned value are floating point values within the range of 0.00 to 360.00.</dd> 
 
<dd><b>Note</b>: Supplying a negative value will return an error message.</dd></dl>
<dl> 
<dt><b>a</b>, <b>d_sp2d_lp</b> '<b><i>Short Path km</i></b>'</dt> 
<dd>Returns '<i>Long Path km</i>'.</dd>
<dd>Both the supplied argument and returned value are floating point values.</dd></dl>
<dl> 
<dt><b>pause</b> '<b><i>Seconds</i></b>'</dt> 
<dd>Pause for the given whole (integer) number of '<i>Seconds</i>' before sending the next command to the rotator.</dd>
</dl> <h2>READLINE</h2>
<p>If <b>Readline</b> library development files are found at configure time, <b>rotctl</b> will be conditionally built with Readline support for command and argument entry. Readline command key bindings are at their defaults as described in the <a href="https://tiswww.cwru.edu/php/chet/readline/rluserman.html">Readline manual</a>. <b>rotctl</b> sets the name “rotctl” which can be used in Conditional Init Constructs in the Readline Init File (<i>$HOME/.inputrc</i> by default) for custom keybindings unique to <b>rotctl</b>.</p>
<p>Command history is available with Readline support as described in the <a href="https://tiswww.case.edu/php/chet/readline/history.html#SEC1">Readline History manual</a>. Command and argument strings are stored as single lines even when arguments are prompted for input individually. Commands and arguments are not validated and are stored as typed with values separated by a single space.</p>
<p>Normally session history is not saved, however, use of either of the <b>-i</b>/<b>--read-history</b> or <b>-I</b>/<b>--save-history</b> options when starting <b>rotctl</b> will cause any previously saved history to be read in and/or the current and any previous session history (assuming the <b>-i</b> and <b>-I</b> options are given together) will be written out when <b>rotctl</b> is closed. Each option is mutually exclusive, i.e. either may be given separately or in combination. This is useful to save a set of commands and then read them later but not write the modified history for a consistent set of test commands in interactive mode, for example.</p>
<p>History is stored in <i>$HOME/.rotctl_history</i> by default although the destination directory may be changed by setting the <b>ROTCTL_HIST_DIR</b> environment variable. When ROTCTL_HIST_DIR is unset, the value of the <b>HOME</b> environment variable is used instead. Only the destination directory may be changed at this time.</p>
<p>If Readline support is not found at configure time the original internal command handler is used. Readline is not used for <b>rotctl</b> commands entered on the command line regardless if Readline support is built in or not.</p>
<p><b>Note</b>: Readline support is not included in the MS Windows 32 or 64 bit binary builds supplied by the Hamlib Project. Running <b>rotctl</b> on the MS Windows platform in the ‘cmd’ shell does give session command line history, however, it is not saved to disk between sessions.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXIT STATUS</h2>
<p><b>rotctl</b> exits with:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if all operations completed normally;</dd> 
<dt><b>1</b></dt> 
<dd>if there was an invalid command line option or argument;</dd> 
<dt><b>2</b></dt> 
<dd>if an error was returned by <b>Hamlib</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start <b>rotctl</b> for RotorEZ using the first serial port on Linux:</p>

<pre>$<b> rotctl -m 401 -r /dev/ttyS0</b>
</pre><p>Start <b>rotctl</b> for RotorEZ using COM2 on MS Windows:</p>

<pre>&gt;<b> rotctl -m 401 -r COM2</b>
</pre><p>Connect to a running <b>rotctld</b> with rotator model 2 (“NET rotctl”) on the local host and specifying the TCP port, and querying the position:</p>

<pre>$<b> rotctl -m 2 -r localhost:4533 t_pos</b>
</pre><p>Start <b>rotctl</b> for INDI using an address other than the default <i>localhost:5764</i>:</p>

<pre>$<b> rotctl -m 2001 -r example.com:12345</b>
</pre><p>Start <b>rotctl</b> for INDI using the local domain on Linux:</p>

<pre>$<b> rotctl -m 2001 -r @/tmp/indiserver</b>
</pre><p>INDI (Instrument Neutral Distributed Interface) is an LGPLv2 software to control astronomical equipment, including telescope mounts that can be used to rotate antennas.</p>
<p>For more information see <a href="https://indilib.org/">indilib.org</a></p> <h2>BUGS</h2>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2001-2011 Stephane Fillod <br/> Copyright © 2002-2017 the Hamlib Group (various contributors) <br/> Copyright © 2003-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b>rotctld</b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
