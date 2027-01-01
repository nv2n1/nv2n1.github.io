---
title: "ampctl(1)"
name: "ampctl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ampctl/"
description: "ampctl – control radio amplifiers"
---

<p>ampctl – control radio amplifiers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ampctl</code></td> <td>[<b>-hiIlLuV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-s</b> <i>baud</i>] [<b>-t</b> <i>char</i>] [<b>-C</b> <i>parm=val</i>] [<b>-v</b>[<b>-Z</b>]] [<b>command</b>|<b>-</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Control radio amplifiers. <b>ampctl</b> accepts <b>commands</b> from the command line as well as in interactive mode if none are provided on the command line.</p>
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
<dt><b>-t</b>, <b>--send-cmd-term</b>=<b><i>char</i></b></dt> 
<dd>Change the termination <i>char</i> for text protocol when using the <b>send_cmd</b> command.</dd>
<dd>The default value is ASCII CR (‘0x0D’). ASCII non-printing characters can be given as the ASCII number in hexadecimal format prepended with “0x”. You may pass an empty string for no termination char. The string “-1” tells <b>ampctl</b> to switch to binary protocol.</dd> 
 
<dd>For example, to specify a command terminator for Kenwood style text commands pass “-t ';'” to ampctl. See <b>EXAMPLE</b> below.</dd></dl>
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
<dt><b>-i</b>, <b>--read-history</b></dt> 
<dd>Read previously saved command and argument history from a file (default <i>$HOME/.ampctl_history</i>) for the current session.</dd>
<dd>Available when <b>ampctl</b> is built with Readline support (see READLINE below).</dd> 
 
<dd><b>Note</b>: To read a history file stored in another directory, set the <b>AMPCTL_HIST_DIR</b> environment variable, e.g. “AMPCTL_HIST_DIR=~/tmp ampctl -i”. When AMPCTL_HIST_DIR is not set, the value of <b>HOME</b> is used.</dd></dl>
<dl> 
<dt><b>-I</b>, <b>--save-history</b></dt> 
<dd>Write current session (and previous session(s), if <b>-i</b> option is given) command and argument history to a file (default <i>$HOME/.ampctl_history</i>) at the end of the current session.</dd>
<dd>Complete commands with arguments are saved as a single line to be recalled and used or edited. Available when <b>ampctl</b> is built with Readline support (see <b>READLINE</b> below).</dd> 
 
<dd><b>Note</b>: To write a history file in another directory, set the <b>AMPCTL_HIST_DIR</b> environment variable, e.g. “AMPCTL_HIST_DIR=~/tmp ampctl -IRq. When AMPCTL_HIST_DIR is not set, the value of <b>HOME</b> is used.</dd></dl>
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
<dt><b>-</b></dt> 
<dd>Stop option processing and read commands from standard input.</dd>
<dd>See <b>Standard Input</b> below.</dd></dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p>
<p>Please note that the backend for the amplifier to be controlled, or the amplifier itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error code.</p> <h2>COMMANDS</h2>
<p>Commands can be entered either as a single char, or as a long command name. The commands are not prefixed with a dash as the options are. They may be typed in when in interactive mode or provided as argument(s) in command line interface mode. In interactive mode commands and their arguments may be entered on a single line:</p>

<pre><b>F 14250000</b>
</pre><p>Since most of the <b>Hamlib</b> operations have a <b>set</b> and a <b>get</b> method, an upper case letter will often be used for a <b>set</b> method whereas the corresponding lower case letter refers to the <b>get</b> method. Each operation also has a long name; in interactive mode, prepend a backslash, ‘\’, to enter a long command name.</p>
<p>Example: Use “\dump_caps” to see what capabilities this amplifier and backend support.</p>
<dl> 
 
<dd><b>Note</b>: The backend for the amplifier to be controlled, or the amplifier itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error message.</dd>
</dl>
<p>A simple example using commands saved to a file (typed text shown in bold):</p>

<pre>$<b> cat &lt;&lt;.EOF. &gt;cmds.txt</b>
&gt;<b> # File of commands</b>
&gt;<b> F 14250000</b>
&gt;<b> f</b>
&gt;<b> l PWRINPUT</b>
&gt;<b> l PWRFORWARD</b>
&gt;<b> l SWR</b>
&gt; <b>\dump_caps</b>
&gt;<b> .EOF.</b>
$<b> ampctl -m1 - &lt;cmds.txt</b>
Amplifier command: # File of commands
Amplifier command: F 14250000
Amplifier command: f
Frequency(Hz): 14250000
Amplifier command: l PWRINPUT
Level Value: 0
Amplifier command: l PWRFORWARD
Level Value: 1499
Amplifier command: l SWR
Level Value: 1.000000
Amplifier command: \dump_caps
Caps dump for model:    1
Model name:             Dummy
Mfg name:               Hamlib
Backend version:        0.1
Backend copyright:      LGPL
Backend status:         Alpha
Amp type:               Other
Port type:              None
Write delay:            0mS, timeout 0mS, 0 retries
Post Write delay:       0mS
Has priv data:          N
Get level: SWR NH PF PWRINPUT PWRFORWARD PWRREFLECTED PWRPEAK FAULT
Has Init:               Y
Has Cleanup:            Y
Has Open:               Y
Has Close:              Y
Can set Conf:           N
Can get Conf:           N
Can Reset:              Y
Can get Info:           Y
Overall backend warnings: 0
Amplifier command:
$
</pre><h3>ampctl Commands</h3>
<p>A summary of commands is included below (In the case of <b>set</b> commands the quoted italicized string is replaced by the value in the description. In the case of <b>get</b> commands the quoted italicized string is the key name of the value returned.):</p>
<dl> 
<dt><b>Q</b>|<b>q</b>, exit ampctl</dt> 
<dd>Exit ampctl in interactive mode.</dd>
<dd>When ampctl is controlling the amplifier directly, will close the amplifier backend and port. When ampctl is connected to ampctld (amplifier model 2), the TCP/IP connection to ampctld is closed and ampctld remains running, available for another TCP/IP network connection.</dd></dl>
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
<dt><b>w</b>, <b>send_cmd</b> '<b><i>Cmd</i></b>'</dt> 
<dd>Send a raw command string to the amplifier.</dd>
<dd>This is useful for testing and troubleshooting amplifier commands and responses when developing a backend.</dd> 
 
<dd>For binary protocols enter values as \0xAA\0xBB. Expect a '<i>Reply</i>' from the amplifier which will likely be a binary block or an ASCII string depending on the amplifier's protocol (see your amplifier's computer control documentation).</dd> 
 
<dd>The command terminator, set by the <b>send-cmd-term</b> option above, will terminate each command string sent to the amplifier. This character should not be a part of the input string.</dd></dl>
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
<dt><b>Y</b>, <b>set_ant</b> '<b><i>Antenna</i></b>' '<b><i>Option</i></b>'</dt> 
<dd>Set '<i>Antenna</i>' and '<i>Option</i>'.</dd>
<dd>Number is 1-based antenna# (‘1’, ‘2’, ‘3’, ...).</dd> 
 
<dd><pre>1 = A/1
2 = B/2
3 = C/3
    </pre>  </dd></dl> <h2>READLINE</h2>
<p>If <b>Readline</b> library development files are found at configure time, <b>ampctl</b> will be conditionally built with Readline support for command and argument entry. Readline command key bindings are at their defaults as described in the <a href="https://tiswww.cwru.edu/php/chet/readline/rluserman.html">Readline manual</a>. <b>ampctl</b> sets the name “ampctl” which can be used in Conditional Init Constructs in the Readline Init File (<i>$HOME/.inputrc</i> by default) for custom keybindings unique to <b>ampctl</b>.</p>
<p>Command history is available with Readline support as described in the <a href="https://tiswww.case.edu/php/chet/readline/history.html#SEC1">Readline History manual</a>. Command and argument strings are stored as single lines even when arguments are prompted for input individually. Commands and arguments are not validated and are stored as typed with values separated by a single space.</p>
<p>Normally session history is not saved, however, use of either of the <b>-i</b>/<b>--read-history</b> or <b>-I</b>/<b>--save-history</b> options when starting <b>ampctl</b> will cause any previously saved history to be read in and/or the current and any previous session history (assuming the <b>-i</b> and <b>-I</b> options are given together) will be written out when <b>ampctl</b> is closed. Each option is mutually exclusive, i.e. either may be given separately or in combination. This is useful to save a set of commands and then read them later but not write the modified history for a consistent set of test commands in interactive mode, for example.</p>
<p>History is stored in <i>$HOME/.ampctl_history</i> by default although the destination directory may be changed by setting the <b>AMPCTL_HIST_DIR</b> environment variable. When AMPCTL_HIST_DIR is unset, the value of the <b>HOME</b> environment variable is used instead. Only the destination directory may be changed at this time.</p>
<p>If Readline support is not found at configure time the original internal command handler is used. Readline is not used for <b>ampctl</b> commands entered on the command line regardless if Readline support is built in or not.</p>
<p><b>Note</b>: Readline support is not included in the MS Windows 32 or 64 bit binary builds supplied by the Hamlib Project. Running <b>ampctl</b> on the MS Windows platform in the ‘cmd’ shell does give session command line history, however, it is not saved to disk between sessions.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the amplifier which is very useful for amplifier backend library development and may be requested by the developers.</p> <h2>EXIT STATUS</h2>
<p><b>ampctl</b> exits with:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if all operations completed normally;</dd> 
<dt><b>1</b></dt> 
<dd>if there was an invalid command line option or argument;</dd> 
<dt><b>2</b></dt> 
<dd>if an error was returned by <b>Hamlib</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start <b>ampctl</b> for am Elecraft KPA-1500 using a USB to serial adapter on Linux in interactive mode:</p>

<pre>$<b> ampctl -m 201 -r /dev/ttyUSB1</b>
</pre><p>Start <b>ampctl</b> for an Elecraft KPA-1500 using COM1 on MS Windows while generating TRACE output to <i>stderr</i>:</p>

<pre>&gt;<b> ampctl -m 201 -r COM1 -vvvvv</b>
</pre><p>Connect to a running <b>ampctld</b> with amplifier model 2 (“NET ampctl”) on the local host and specifying the TCP port, setting frequency and mode:</p>

<pre>$<b> ampctl -m 2 -r localhost:4531 F 7253500</b>
</pre><h2>BUGS</h2>
<p>This almost empty section...</p>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2011 Stephane Fillod <br/> Copyright © 2000-2018 the Hamlib Group (various contributors) <br/> Copyright © 2010-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b>ampctld</b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
