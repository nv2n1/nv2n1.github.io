---
title: "rotctld(1)"
name: "rotctld"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rotctld/"
description: "rotctld – TCP rotator control daemon"
---

<p>rotctld – TCP rotator control daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rotctld</code></td> <td>[<b>-hlLuV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-s</b> <i>baud</i>] [<b>-T</b> <i>IPADDR</i>] [<b>-t</b> <i>number</i>] [<b>-C</b> <i>parm=val</i>] [<b>-v</b>[<b>-Z</b>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>rotctld</b> program is a rotator control daemon that handles client requests via TCP sockets. This allows multiple user programs to share one rotator (this needs more development). Multiple rotators can be controlled on different TCP ports by use of multiple <b>rotctld</b> processes. The syntax of the commands are the same as <b><a href="/docs/linux/man/1-rotctl/">rotctl</a></b>(1). It is hoped that <b>rotctld</b> will be especially useful for client authors using languages such as Perl, Python, PHP, and others.</p>
<p><b>rotctld</b> communicates to a client through a TCP socket using text commands shared with <b>rotctl</b>. The protocol is simple, commands are sent to <b>rotctld</b> on one line and <b>rotctld</b> responds to “get” commands with the requested values, one per line, when successful, otherwise, it responds with one line “RPRT x”, where ‘x’ is a negative number indicating the error code. Commands that do not return values respond with the line “RPRT x”, where ‘x’ is ‘0’ when successful, otherwise is a negative number indicating the error code. Each line is terminated with a newline ‘\n’ character. This protocol is primarily for use by the <b>NET rotctl</b> (rotator model 2) backend.</p>
<p>A separate <b>Extended Response Protocol</b> extends the above behavior by echoing the received command string as a header, any returned values as a key: value pair, and the “RPRT x” string as the end of response marker which includes the <b>Hamlib</b> success or failure value. See the <b>PROTOCOL</b> section for details. Consider using this protocol for clients that will interact with <b>rotctld</b> directly through a TCP socket.</p>
<p>Keep in mind that Hamlib is BETA level software. While a lot of backend libraries lack complete rotator support, the basic functions are usually well supported.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>id</i></b></dt> 
<dd>Select rotator model number.</dd>
<dd>See model list (use “rotctld -l”).</dd> 
 
<dd><b>Note</b>: <b>rotctl</b> (or third party software using the C API) will use rotator model 2 for <b>NET rotctl</b> (this model number is not used for rotctld even though it shows in the model list).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--rot-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the rotator.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from rotator backend capabilities as the default.</dd></dl>
<dl> 
<dt><b>-T</b>, <b>--listen-addr</b>=<b><i>IPADDR</i></b></dt> 
<dd>Use <i>IPADDR</i> as the listening IP address.</dd>
<dd>The default is ANY.</dd> 
 
<dd><b>rotctld</b> can be run and connected to like this:</dd> 
 
<dd> <pre>rotctld (binds to all interfaces)
rotctl -m 2
rotctl -m 2 -r 127.0.0.1
rotctl -m 2 -r localhost
rotctl -m 2 -r 192.168.1.1 (local IP address)
rotctl -m 2 -r ::1 (on Linux rotctld doesn't listen on IPV6 by default)
    </pre> </dd> 
 
<dd> <pre>rotctld -T 127.0.0.1 (bind only to 127.0.0.1)
rotctl -m 2 (binds to all interfaces)
rotctl -m 2 -r 127.0.0.1 (bind only to 127.0.0.1)
    </pre> </dd></dl>
<dl> 
<dt><b>-t</b>, <b>--port</b>=<b><i>number</i></b></dt> 
<dd>Use <i>number</i> as the TCP listening port.</dd>
<dd>The default is 4533.</dd> 
 
<dd><b>Note</b>: As <b>rotctld</b>'s default port is 4533, it is advisable to use odd numbered ports for <b>rotctld</b>, e.g. 4533, 4535, 4537, etc.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--show-conf</b></dt> 
<dd>List all configuration parameters for the rotator defined with <b>-m</b> above.</dd> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set rotator configuration parameter(s), e.g. <i>stop_bits=2</i>.</dd>
<dd>Use the <b>-L</b> option above for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--dump-state</b></dt> 
<dd>Dump state for the rotator defined with <b>-m</b> above and exit.</dd> 
<dt><b>-u</b>, <b>--dump-caps</b></dt> 
<dd>Dump capabilities for the rotator defined with <b>-m</b> above and exit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all rotator model numbers defined in <b>Hamlib</b> and exit.</dd>
<dd>The list is sorted by model number.</dd> 
 
<dd><b>Note</b>: In Linux the list can be scrolled back using <b>Shift-PageUp</b>/<b>Shift-PageDown</b>, or using the scrollbars of a virtual terminal in X or the cmd window in Windows. The output can be piped to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1), e.g. “rotctl -l | more”.</dd></dl>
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
<dd>Show version of <b>rotctld</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p>
<p>Be aware that the backend for the rotator to be controlled, or the rotator itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error code.</p> <h2>COMMANDS</h2>
<p>Commands can be sent over the TCP socket either as a single char, or as a long command name plus the value(s) space separated on one ‘\n’ terminated line. See <b>PROTOCOL</b>.</p>
<p>Since most of the <b>Hamlib</b> operations have a <b>set</b> and a <b>get</b> method, an upper case letter will be used for <b>set</b> methods whereas the corresponding lower case letter refers to the <b>get</b> method. Each operation also has a long name; prepend a backslash, ‘\’, to send a long command name.</p>
<p>Example (Perl): “print $socket &quot;\\dump_caps\n&quot;;” to see what the rotator's backend can do (<b>Note</b>: In Perl and many other languages a ‘\’ will need to be escaped with a preceding ‘\’ so that even though two backslash characters appear in the code, only one will be passed to <b>rotctld</b>. This is a possible bug, beware!).</p>
<p><b>Note</b>: The backend for the rotator to be controlled, or the rotator itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error message.</p>
<p>Here is a summary of the supported commands (In the case of <b>set</b> commands the quoted italicized string is replaced by the value in the description. In the case of <b>get</b> commands the quoted italicized string is the key name of the value returned.):</p>
<dl> 
<dt><b>P</b>, <b>set_pos</b> '<b><i>Azimuth</i></b>' '<b><i>Elevation</i></b>'</dt> 
<dd>Set position.</dd>
<dd>'<i>Azimuth</i>' and '<i>Elevation</i>' are floating point values.</dd> 
 
<dd>For example (typed text shown in bold):</dd> 
 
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
<dd>Get misc information about the rotator.</dd>
<dd>Returns '<i>Info</i>' “Model Name”.</dd></dl>
<dl> 
<dt><b>dump_state</b></dt> 
<dd>Return certain state information about the rotator backend.</dd> 
<dt><b>1</b>, <b>dump_caps</b></dt> 
<dd>Not a real rot remote command, it just dumps capabilities, i.e. what the backend knows about this model, and what it can do.</dd> 
<dt><b>w</b>, <b>send_cmd</b> '<b><i>Cmd</i></b>'</dt> 
<dd>Send a raw command string to the rotator.</dd>
<dd>ASCII CR is appended automatically at the end of the command for text protocols. For binary protocols, enter hexadecimal values as “\0xAA\0xBB”.</dd></dl> <h3>Locator Commands</h3>
<p>These commands offer conversions of Degrees Minutes Seconds to other formats, <b>Maidenhead</b> square locator conversions and distance and azimuth conversions.</p>
<dl> 
<dt><b>L</b>, <b>lonlat2loc</b> '<b><i>Longitude</i></b>' '<b><i>Latitude</i></b>' '<b><i>Loc Len</i></b>'</dt> 
<dd>Returns the <b>Maidenhead</b> '<i>Locator</i>' for the given '<i>Longitude</i>' and '<i>Latitude</i>'.</dd>
<dd>'<i>Longitude</i>' and '<i>Latitude</i>' are floating point values.</dd> 
 
<dd>'<i>Loc Len</i>' is the precision of the returned square and should be an even numbered integer value between 2 and 12.</dd> 
 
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
</dl> <h2>PROTOCOL</h2>
<p>There are two protocols in use by <b>rotctld</b>, the <b>Default Protocol</b> and the <b>Extended Response Protocol</b>.</p>
<p>The <b>Default Protocol</b> is intended primarily for the communication between <b>Hamlib</b> library functions and <b>rotctld</b> (“NET rotctl”, available using rotator model ‘2’).</p>
<p>The <b>Extended Response Protocol</b> is intended to be used with scripts or other programs interacting directly with <b>rotctld</b> as consistent feedback is provided.</p> <h3>Default Protocol</h3>
<p>The <b>Default Protocol</b> is intentionally simple. Commands are entered on a single line with any needed values. In practice, reliable results are obtained by terminating each command string with a newline character, ‘\n’.</p>
<p>Example set position (Perl code):</p>

<pre><b>print $socket &quot;P 135 10\n&quot;;</b>
</pre><p>or:</p>

<pre><b>print $socket &quot;\\set_pos 135 10\n&quot;;</b>   # escape leading ‘\’
</pre><p>A one line response will be sent as a reply to <b>set</b> commands, “RPRT <i>x</i>\n” where <i>x</i> is the Hamlib error code with ‘0’ indicating success of the command.</p>
<p>Responses from <b>rotctld</b> <b>get</b> commands are text values and match the same tokens used in the <b>set</b> commands. Each value is returned on its own line. On error the string “RPRT <i>x</i>\n” is returned where <i>x</i> is the Hamlib error code.</p>
<p>Example get position (Perl code):</p>

<pre><b>print $socket &quot;p\n&quot;;</b>
&quot;135&quot;
&quot;10&quot;
</pre><p>Most <b>get</b> functions return one to three values. A notable exception is the <b>dump_caps</b> command which returns many lines of <b>key</b>:<i>value</i> pairs.</p>
<p>This protocol is primarily used by the “NET rotctl” (rotctl model 2) backend which allows applications already written for Hamlib's C API to take advantage of <b>rotctld</b> without the need of rewriting application code. An application's user can select rotator model 2 (“NET rotctl”) and then set <b>rot_pathname</b> to “localhost:4533” or other network <i>host</i>:<i>port</i> (set by the <b>-T</b>/<b>-t</b> options, respectively, above).</p> <h3>Extended Response Protocol</h3>
<p>The Extended Response protocol adds several rules to the strings returned by <b>rotctld</b> and adds a rule for the command syntax.</p>
<p>1. The command received by <b>rotctld</b> is echoed with its long command name followed by the value(s) (if any) received from the client terminated by the specified response separator as the first record of the response.</p>
<p>2. The last record of each block is the string “RPRT <i>x</i>\n” where <i>x</i> is the numeric return value of the Hamlib backend function that was called by the command.</p>
<p>3. Any records consisting of data values returned by the rotator backend are prepended by a string immediately followed by a colon then a space and then the value terminated by the response separator, e.g. “Azimuth: 90.000000\n” when the command was prepended by ‘+’.</p>
<p>4. All commands received will be acknowledged by <b>rotctld</b> with records from rules 1 and 2. Records from rule 3 are only returned when data values must be returned to the client.</p>
<p>An example response to a <b>P</b> command sent from the shell prompt (note the prepended ‘+’):</p>

<pre>$ <b>echo &quot;+P 90 45&quot; | nc -w 1 localhost 4533</b>
set_pos: 90 45
RPRT 0
</pre><p>In this case the long command name and values are returned on the first line and the second line contains the end of block marker and the numeric rotor backend return value indicating success.</p>
<p>An example response to a <b>get_pos</b> query:</p>

<pre>$ <b>echo &quot;+\get_pos&quot; | nc -w 1 localhost 4533</b>
get_pos:
Azimuth: 90.000000
Elevation: 45.000000
RPRT 0
</pre><dl> 
 
<dd><b>Note</b>: The ‘\’ is still required for the long command name even with the ERP character.</dd>
</dl>
<p>In this case, as no value is passed to <b>rotctld</b>, the first line consists only of the long command name. The final line shows that the command was processed successfully by the rotor backend.</p>
<p>Invoking the Extended Response Protocol requires prepending a command with a punctuation character. As shown in the examples above, prepending a ‘+’ character to the command results in the responses being separated by a newline character (‘\n’). Any other punctuation character recognized by the C <b>ispunct</b>() function except ‘\’, ‘?’, or ‘_’ will cause that character to become the response separator and the entire response will be on one line.</p>
<p>Separator character summary:</p>
<dl> 
<dt>‘<b>+</b>’</dt> 
<dd>Each record of the response is appended with a newline (‘\n’).</dd> 
<dt>‘<b>;</b>’, ‘<b>|</b>’, or, ‘<b>,</b>’</dt> 
<dd>Each record of the response is appended by the given character resulting in entire response on one line.</dd>
<dd>These are common record separators for text representations of spreadsheet data, etc.</dd></dl>
<dl> 
<dt>‘<b>?</b>’</dt> 
<dd>Reserved for help in <b>rotctl</b>.</dd> 
<dt>‘<b>_</b>’</dt> 
<dd>Reserved for <b>get_info</b> short command</dd> 
<dt>‘<b>#</b>’</dt> 
<dd>Reserved for comments when reading a command file script.</dd>
<dd><b>Note</b>: Other punctuation characters have not been tested! Use at your own risk.</dd></dl>
<p>For example, invoking a <b>get_pos</b> query with a leading ‘;’ returns:</p>

<pre>get_pos:;Azimuth: 90.000000;Elevation: 45.000000;RPRT 0
</pre><p>Or, using the pipe character ‘|’ returns:</p>

<pre>get_pos:|Azimuth: 90.000000|Elevation: 45.000000|RPRT 0
</pre><p>And a <b>set_pos</b> command prepended with a ‘|’ returns:</p>

<pre>set_pos: 135 22.5|RPRT 0
</pre><p>Such a format will allow reading a response as a single event using a preferred response separator. Other punctuation characters have not been tested!</p>
<p>All commands with the exception of <b>set_conf</b> have been tested with the Extended Response protocol and the included <b>testrotctld.pl</b> Perl script.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXAMPLES</h2>
<p>Start <b>rotctld</b> for a Hy-Gain Ham IV rotor with the Idiom Press RotorEZ board installed using a USB-to-serial adapter and backgrounding:</p>

<pre>$ <b>rotctld -m 401 -r /dev/ttyUSB1 &amp;</b>
</pre><p>Start <b>rotctld</b> for RotorEZ using COM2 on Win32:</p>

<pre>&gt; <b>rotctld -m 401 -r COM2</b>
</pre><p>Connect to the already running <b>rotctld</b>, and set position to 135.0 degrees azimuth and 30.0 degrees elevation with a 1 second read timeout from the shell prompt:</p>

<pre>$ <b>echo &quot;\set_pos 135.0 30.0&quot; | nc -w 1 localhost 4533</b>
</pre><p>Connect to a running <b>rotctld</b> with <b>rotctl</b> on the local host:</p>

<pre>$ <b>rotctl -m 2</b>
</pre><h2>SECURITY</h2>
<p>No authentication whatsoever; DO NOT leave this TCP port open wide to the Internet. Please ask if stronger security is needed or consider using a Secure Shell (<b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)) tunnel.</p>
<p>As <b>rotctld</b> does not need any greater permissions than <b>rotctl</b>, it is advisable to not start <b>rotctld</b> as “root” or another system user account in order to limit any vulnerability.</p> <h2>BUGS</h2>
<p>The daemon is not detaching and backgrounding itself.</p>
<p>No method to exit the daemon so the <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) command must be used to terminate it.</p>
<p>Multiple clients using the daemon may experience contention with the connected rotator.</p>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2009 Stephane Fillod <br/> Copyright © 2000-2018 the Hamlib Group (various contributors) <br/> Copyright © 2011-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-rotctl/">rotctl</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
