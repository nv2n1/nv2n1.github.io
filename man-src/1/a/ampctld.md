---
title: "ampctld(1)"
name: "ampctld"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ampctld/"
description: "ampctld – TCP amplifier control daemon"
---

<p>ampctld – TCP amplifier control daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ampctld</code></td> <td>[<b>-hlLuV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-s</b> <i>baud</i>] [<b>-T</b> <i>IPADDR</i>] [<b>-t</b> <i>number</i>] [<b>-C</b> <i>parm=val</i>] [<b>-v</b>[<b>-Z</b>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>ampctld</b> program is an amplifier control daemon that handles client requests via TCP sockets. This allows multiple user programs to share one amplifier (this needs more development). Multiple amplifiers can be controlled on different TCP ports by use of multiple <b>ampctld</b> processes. Note that multiple processes/ports are also necessary if some clients use extended responses and/or vfo mode. So up to 4 processes/ports may be needed for each combination of extended response/vfo mode. The syntax of the commands are the same as <b>ampctl</b>(1). It is hoped that <b>ampctld</b> will be especially useful for client authors using languages such as Perl, Python, PHP, and others.</p>
<p><b>ampctld</b> communicates to a client through a TCP socket using text commands shared with <b>ampctl</b>. The protocol is simple, commands are sent to <b>ampctld</b> on one line and <b>ampctld</b> responds to <b>get</b> commands with the requested values, one per line, when successful, otherwise, it responds with one line “RPRT x”, where ‘x’ is a negative number indicating the error code. Commands that do not return values respond with the line “RPRT x”, where ‘x’ is ‘0’ when successful, otherwise is a negative number indicating the error code. Each line is terminated with a newline ‘\n’ character. This protocol is primarily for use by the <b>NET ampctl</b> (amplifier model 2) backend.</p>
<p>A separate <b>Extended Response Protocol</b> extends the above behavior by echoing the received command string as a header, any returned values as a key: value pair, and the “RPRT x” string as the end of response marker which includes the <b>Hamlib</b> success or failure value. See the <b>PROTOCOL</b> section for details. Consider using this protocol for clients that will interact with <b>ampctld</b> directly through a TCP socket.</p>
<p>Keep in mind that Hamlib is BETA level software. While a lot of backend libraries lack complete amplifier support, the basic functions are usually well supported.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>id</i></b></dt> 
<dd>Select amplifier model number.</dd>
<dd>See model list (use “ampctl -l”).</dd> 
 
<dd><b>Note</b>: <b>ampctl</b> (or third party software using the C API) will use amplifier model 2 for <b>NET ampctl</b> (communicating with <b>ampctld</b>).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--amp-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the amplifier.</dd>
<dd>Often a serial port, but could be a USB to serial adapter. Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from amplifier backend capabilities (set by <b>-m</b> above) as the default.</dd></dl>
<dl> 
<dt><b>-t</b>, <b>--port</b>=<b><i>number</i></b></dt> 
<dd>Use <i>number</i> as the TCP listening port.</dd>
<dd>The default is 4531.</dd> 
 
<dd><b>Note</b>: As <b>rigctld</b>'s default port is 4532 and <b>rotctld</b>'s default port is 4533, it is recommended to use DESCENDING odd numbered ports for multiple <b>ampctld</b> instances, e.g. 4529, 4527, 4525, etc.</dd></dl>
<dl> 
<dt><b>-T</b>, <b>--listen-addr</b>=<b><i>IPADDR</i></b></dt> 
<dd>Use <i>IPADDR</i> as the listening IP address.</dd>
<dd>The default is ANY.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--show-conf</b></dt> 
<dd>List all config parameters for the amplifier defined with <b>-m</b> above.</dd> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set amplifier configuration parameter(s), e.g. <i>stop_bits=2</i>.</dd>
<dd>Use the <b>-L</b> option above for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--dump-caps</b></dt> 
<dd>Dump capabilities for the amplifier defined with <b>-m</b> above and exit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all amplifier model numbers defined in <b>Hamlib</b> and exit.</dd>
<dd>The list is sorted by model number.</dd> 
 
<dd><b>Note</b>: In Linux the list can be scrolled back using <b>Shift-PageUp</b>/<b>Shift-PageDown</b>, or using the scrollbars of a virtual terminal in X or the cmd window in Windows. The output can be piped to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1), e.g. “ampctl -l | more”.</dd></dl>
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
<dd>Show version of <b>ampctl</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p>
<p>Please note that the backend for the amplifier to be controlled, or the amplifier itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error code.</p> <h2>COMMANDS</h2>
<p>Commands can be sent over the TCP socket either as a single char, or as a long command name plus the value(s) space separated on one ‘\n’ terminated line. See <b>PROTOCOL</b>.</p>
<p>Since most of the <b>Hamlib</b> operations have a <b>set</b> and a <b>get</b> method, an upper case letter will be used for <b>set</b> methods whereas the corresponding lower case letter refers to the <b>get</b> method. Each operation also has a long name; prepend a backslash, ‘\’, to send a long command name.</p>
<p>Example (Perl): “print $socket &quot;\\dump_caps\n&quot;;” to see what the amplifier's backend can do (<b>Note</b>: In Perl and many other languages a ‘\’ will need to be escaped with a preceding ‘\’ so that even though two backslash characters appear in the code, only one will be passed to <b>ampctld</b>. This is a possible bug, beware!).</p>
<p><b>Note</b>: The backend for the amplifier to be controlled, or the amplifier itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error message.</p>
<p>Here is a summary of the supported commands (In the case of <b>set</b> commands the quoted italicized string is replaced by the value in the description. In the case of <b>get</b> commands the quoted italicized string is the key name of the value returned.):</p>
<dl> 
<dt><b>F</b>, <b>set_freq</b> '<b><i>Frequency</i></b>'</dt> 
<dd>Set '<i>Frequency</i>', in Hz.</dd>
<dd>Frequency may be a floating point or integer value.</dd></dl>
<dl> 
<dt><b>f</b>, <b>get_freq</b></dt> 
<dd>Get '<i>Frequency</i>', in Hz.</dd>
<dd>Returns an integer value.</dd></dl>
<dl> 
<dt><b>l</b>, <b>get_level</b> '<b><i>Level</i></b>'</dt> 
<dd>Get '<i>Level Value</i>'.</dd>
<dd>Returns Level Value as a float or integer for the Level token given.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Level token will return a space separated list of amplifier backend supported get level tokens. Use this to determine the supported levels of a given amplifier backend.</dd></dl>
<dl> 
<dt><b>dump_state</b></dt> 
<dd>Return certain state information about the amplifier backend.</dd> 
<dt><b>1</b>, <b>dump_caps</b></dt> 
<dd>Not a real amplifier remote command, it just dumps capabilities, i.e. what the backend knows about this model, and what it can do.</dd>
<dd>TODO: Ensure this is in a consistent format so it can be read into a hash, dictionary, etc. Bug reports requested.</dd> 
 
<dd><b>Note</b>: This command will produce many lines of output so be very careful if using a fixed length array! For example, running this command against the Dummy backend results in a number of lines of text output.</dd></dl>
<dl> 
<dt><b>_</b>, <b>get_info</b></dt> 
<dd>Return information from the amplifier backend.</dd> 
<dt><b>R</b>, <b>reset</b> '<b><i>Reset</i></b>'</dt> 
<dd>Perform amplifier '<i>Reset</i>'.</dd>
<dd>Reset is an integer value: ‘0’ = None, ‘1’ = Memory reset, ‘2’ = Fault reset, ‘3’ = Amplifier reset.</dd></dl>
<dl> 
<dt><b>set_powerstat</b> '<b><i>Power Status</i></b>'</dt> 
<dd>Set '<i>Power Status</i>'.</dd>
<dd>Power Status is an integer value: ‘0’ = Power Off, ‘1’ = Power On, ‘2’ = Power Standby (enter standby), ‘4’ = Power Operate (leave standby).</dd></dl>
<dl> 
<dt><b>get_powerstat</b></dt> 
<dd>Get '<i>Power Status</i>' as in <b>set_powerstat</b> above.</dd>
</dl> <h2>PROTOCOL</h2>
<p>There are two protocols in use by <b>ampctld</b>, the <b>Default Protocol</b> and the <b>Extended Response Protocol</b>.</p>
<p>The <b>Default Protocol</b> is intended primarily for the communication between <b>Hamlib</b> library functions and <b>ampctld</b> (“NET ampctl”, available using amplifier model ‘2’).</p>
<p>The <b>Extended Response Protocol</b> is intended to be used with scripts or other programs interacting directly with <b>ampctld</b> as consistent feedback is provided.</p> <h3>Default Protocol</h3>
<p>The <b>Default Protocol</b> is intentionally simple. Commands are entered on a single line with any needed values. In practice, reliable results are obtained by terminating each command string with a newline character, ‘\n’.</p>
<p>Example set frequency and mode commands (Perl code (typed text shown in bold)):</p>

<pre><b>print $socket &quot;F 14250000\n&quot;;</b>
<b>print $socket &quot;\\set_powerstat 1\n&quot;;</b> # escape leading '\'
</pre><p>A one line response will be sent as a reply to <b>set</b> commands, “RPRT <i>x</i>\n” where <i>x</i> is the Hamlib error code with ‘0’ indicating success of the command.</p>
<p>Responses from <b>ampctld</b> <b>get</b> commands are text values and match the same tokens used in the <b>set</b> commands. Each value is returned on its own line. On error the string “RPRT <i>x</i>\n” is returned where <i>x</i> is the Hamlib error code.</p>
<p>Example get frequency (Perl code):</p>

<pre><b>print $socket &quot;f\n&quot;;</b>
&quot;14250000\n&quot;
</pre><p>Most <b>get</b> functions return one to three values. A notable exception is the <b>dump_caps</b> command which returns many lines of <b>key</b>:<i>value</i> pairs.</p>
<p>This protocol is primarily used by the “NET ampctl” (ampctl model 2) backend which allows applications already written for Hamlib's C API to take advantage of <b>ampctld</b> without the need of rewriting application code. An application's user can select amplifier model 2 (“NET ampctl”) and then set <b>amp_pathname</b> to “localhost:4531” or other network <i>host</i>:<i>port</i> (set by the <b>-T</b>/<b>-t</b> options, respectively, above).</p> <h3>Extended Response Protocol</h3>
<p>The Extended Response protocol adds several rules to the strings returned by <b>ampctld</b> and adds a rule for the command syntax.</p>
<p>1. The command received by <b>ampctld</b> is echoed with its long command name followed by the value(s) (if any) received from the client terminated by the specified response separator as the first record of the response.</p>
<p>2. The last record of each block is the string “RPRT <i>x</i>\n” where <i>x</i> is the numeric return value of the Hamlib backend function that was called by the command.</p>
<p>3. Any records consisting of data values returned by the amplifier backend are prepended by a string immediately followed by a colon then a space and then the value terminated by the response separator. e.g. “Frequency: 14250000\n” when the command was prepended by ‘+’.</p>
<p>4. All commands received will be acknowledged by <b>ampctld</b> with records from rules 1 and 2. Records from rule 3 are only returned when data values must be returned to the client.</p>
<p>An example response to a <b>set_frequency</b> command sent from the shell prompt (note the prepended ‘+’):</p>

<pre>$ <b>echo &quot;+F 14250000&quot; | nc -w 1 localhost 4531</b>
set_freq: 14250000
RPRT 0
</pre><p>In this case the long command name and values are returned on the first line and the second line contains the end of block marker and the numeric amplifier backend return value indicating success.</p>
<p>An example response to a <b>get_freq</b> query:</p>

<pre>$ <b>echo &quot;+\get_freq&quot; | nc -w 1 localhost 4531</b>
get_freq:
Frequency(Hz): 14250000
RPRT 0
</pre><dl> 
 
<dd><b>Note</b>: The ‘\’ is still required for the long command name even with the ERP character.</dd>
</dl>
<p>In this case, as no value is passed to <b>ampctld</b>, the first line consists only of the long command name. The final line shows that the command was processed successfully by the amplifier backend.</p>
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
<dd>Reserved for help in <b>ampctl</b>.</dd> 
<dt>‘<b>_</b>’</dt> 
<dd>Reserved for <b>get_info</b> short command</dd> 
<dt>‘<b>#</b>’</dt> 
<dd>Reserved for comments when reading a command file script.</dd>
<dd><b>Note</b>: Other punctuation characters have not been tested! Use at your own risk.</dd></dl>
<p>For example, invoking a <b>get_freq</b> query with a leading ‘;’ returns:</p>

<pre>get_freq:;Frequency(Hz): 14250000;RPRT 0
</pre><p>Or, using the pipe character ‘|’ returns:</p>

<pre>get_freq:|Frequency(Hz): 14250000|RPRT 0
</pre><p>And a <b>set_freq</b> command prepended with a ‘|’ returns:</p>

<pre>set_freq: 14250000|RPRT 0
</pre><p>Such a format will allow reading a response as a single event using a preferred response separator. Other punctuation characters have not been tested!</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the amplifier which is very useful for amplifier backend library development and may be requested by the developers.</p> <h2>EXAMPLES</h2>
<p>Start <b>ampctld</b> for an Elecraft KPA-1500 using a USB-to-serial adapter and backgrounding:</p>

<pre>$<b> ampctld -m 201 -r /dev/ttyUSB1 &amp;</b>
</pre><p>Start <b>ampctld</b> for an Elecraft KPA-1500 using COM2 on MS Windows:</p>

<pre>$<b> ampctld -m 201 -r COM2</b>
</pre><p>Connect to the already running <b>ampctld</b> and set the frequency to 14.266 MHz with a 1 second read timeout using the default protocol from the shell prompt:</p>

<pre>$ <b>echo &quot;\set_freq 14266000&quot; | nc -w 1 localhost 4531</b>
</pre><p>Connect to a running <b>ampctld</b> with <b>ampctl</b> on the local host:</p>

<pre>$<b> ampctl -m2</b>
</pre><h2>SECURITY</h2>
<p>No authentication whatsoever; DO NOT leave this TCP port open wide to the Internet. Please ask if stronger security is needed or consider using a Secure Shell (<b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)) tunnel.</p>
<p>As <b>ampctld</b> does not need any greater permissions than <b>ampctl</b>, it is advisable to not start <b>ampctld</b> as “root” or another system user account in order to limit any vulnerability.</p> <h2>BUGS</h2>
<p>The daemon is not detaching and backgrounding itself.</p>
<p>No method to exit the daemon so the <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) command must be used to terminate it.</p>
<p>Multiple clients using the daemon may experience contention with the connected amplifier.</p>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2010 Stephane Fillod <br/> Copyright © 2000-2018 the Hamlib Group (various contributors) <br/> Copyright © 2011-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b>ampctl</b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
