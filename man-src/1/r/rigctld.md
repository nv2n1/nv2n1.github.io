---
title: "rigctld(1)"
name: "rigctld"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rigctld/"
description: "rigctld – TCP radio control daemon"
---

<p>rigctld – TCP radio control daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rigctld</code></td> <td>[<b>-hlLouV</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-p</b> <i>device</i>] [<b>-d</b> <i>device</i>] [<b>-P</b> <i>type</i>] [<b>-D</b> <i>type</i>] [<b>-s</b> <i>baud</i>] [<b>-c</b> <i>id</i>] [<b>-S</b> <i>char</i>] [<b>-T</b> <i>IPADDR</i>] [<b>-t</b> <i>number</i>] [<b>-C</b> <i>parm=val</i>] [<b>-X</b> <i>seconds</i>] [<b>-v</b>[<b>-Z</b>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>rigctld</b> program is a radio control daemon that handles client requests via TCP sockets. This allows multiple user programs to share one radio (this needs more development). Multiple radios can be controlled on different TCP ports by use of multiple <b>rigctld</b> processes. Note that multiple processes/ports are also necessary if some clients use extended responses and/or vfo mode. So up to 4 processes/ports may be needed for each combination of extended response/vfo mode. The syntax of the commands are the same as <b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1). It is hoped that <b>rigctld</b> will be especially useful for client authors using languages such as Perl, Python, PHP, and others.</p>
<p><b>rigctld</b> communicates to a client through a TCP socket using text commands shared with <b>rigctl</b>. The protocol is simple, commands are sent to <b>rigctld</b> on one line and <b>rigctld</b> responds to <b>get</b> commands with the requested values, one per line, when successful, otherwise, it responds with one line “RPRT x”, where ‘x’ is a negative number indicating the error code. Commands that do not return values respond with the line “RPRT x”, where ‘x’ is ‘0’ when successful, otherwise is a negative number indicating the error code. Each line is terminated with a newline ‘\n’ character. This protocol is primarily for use by the <b>NET rigctl</b> (radio model 2) backend.</p>
<p>A separate <b>Extended Response Protocol</b> extends the above behavior by echoing the received command string as a header, any returned values as a key: value pair, and the “RPRT x” string as the end of response marker which includes the <b>Hamlib</b> success or failure value. See the <b>PROTOCOL</b> section for details. Consider using this protocol for clients that will interact with <b>rigctld</b> directly through a TCP socket.</p>
<p>Keep in mind that Hamlib is BETA level software. While a lot of backend libraries lack complete rig support, the basic functions are usually well supported.</p>
<p>Please report bugs and provide feedback at the e-mail address given in the <b>BUGS</b> section below. Patches and code enhancements sent to the same address are welcome.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>id</i></b></dt> 
<dd>Select radio model number. Defaults to dummy rig.</dd>
<dd>See model list (use “rigctld -l”).</dd> 
 
<dd><b>Note</b>: <b>rigctl</b> (or third party software using the C API) will use radio model 2 for <b>NET rigctl</b> (this model number is not used for <b>rigctld</b> even though it shows in the model list).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--rig-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the port connected to the radio.</dd>
<dd>Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and Mac OS/X have their own designations. See your system's documentation.</dd> 
 
<dd>Can be a network address:port, e.g. <i>127.0.0.1:12345</i></dd> 
 
<dd>The special string “uh-rig” may be given to enable micro-ham device support.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--ptt-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the Push-To-Talk device using a device file as described above.</dd> 
<dt><b>-d</b>, <b>--dcd-file</b>=<b><i>device</i></b></dt> 
<dd>Use <i>device</i> as the file name of the Data Carrier Detect device using a device file as described above.</dd> 
<dt><b>-P</b>, <b>--ptt-type</b>=<b><i>type</i></b></dt> 
<dd>Use <i>type</i> of Push-To-Talk device.</dd>
<dd>Supported types are ‘RIG’ (CAT command), ‘DTR’, ‘RTS’, ‘PARALLEL’, ‘CM108’, ‘GPIO’, ‘GPION’, ‘NONE’, overriding PTT type defined in the rig's backend.</dd> 
 
<dd>Some side effects of this command are that when type is set to DTR, read PTT state comes from the <b>Hamlib</b> frontend, not read from the radio. When set to NONE, PTT state cannot be read or set even if rig backend supports reading/setting PTT status from the rig.</dd></dl>
<dl> 
<dt><b>-D</b>, <b>--dcd-type</b>=<b><i>type</i></b></dt> 
<dd>Use <i>type</i> of Data Carrier Detect device.</dd>
<dd>Supported types are ‘RIG’ (CAT command), ‘DSR’, ‘CTS’, ‘CD’, ‘PARALLEL’, ‘CM108’, ‘GPIO’, ‘GPION’, ‘NONE’.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>baud</i></b></dt> 
<dd>Set serial speed to <i>baud</i> rate.</dd>
<dd>Uses maximum serial speed from radio backend capabilities (set by <b>-m</b> above) as the default.</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--civaddr</b>=<b><i>id</i></b></dt> 
<dd>Use <i>id</i> as the CI-V address to communicate with the rig.</dd>
<dd>Only useful for Icom and some Ten-Tec rigs.</dd> 
 
<dd><b>Note</b>: The <i>id</i> is in decimal notation, unless prefixed by <i>0x</i>, in which case it is hexadecimal.</dd></dl>
<dl> 
<dt><b>-S</b>, <b>--separator</b>=<b><i>char</i></b></dt> 
<dd>Use <i>char</i> as separator instead of line feed.</dd>
<dd>The default is ‘\n’. Recommend using $ or @ as they work on both Unix and Windows.</dd></dl>
<dl> 
<dt><b>-T</b>, <b>--listen-addr</b>=<b><i>IPADDR</i></b></dt> 
<dd>Use <i>IPADDR</i> as the listening IP address.</dd>
<dd>The default is ANY (0.0.0.0).</dd> 
 
<dd><b>rigctld</b> can be run and connected to like this:</dd> 
 
<dd> <pre>rigctld
rigctl -m 2
rigctl -m 2 -r 127.0.0.1
rigctl -m 2 -r localhost
rigctl -m 2 -r 192.168.1.1 (local IP address)
rigctl -m 2 -r ::1 (on Linux rigctld doesn't listen on IPV6 by default)
    </pre> </dd> 
 
<dd> <pre>rigctld -T 127.0.0.1
rigctl -m 2 (binds to all interfaces)
rigctl -m 2 -r 127.0.0.1 (bind only to 127.0.0.1)
    </pre> Exceptions: <pre>rigctl -m 2 -r localhost (only works if localhost is IPV4 address)
    </pre> </dd> 
 
<dd> <pre>rigctld -T localhost (will set up on IPV4 or IPV6 based on localhost)
rigctl -m 2
rigctl -m 2 -r localhost
rigctl -m 2 ip6-localhost
    </pre> Exceptions: <pre>rigctl -m 2 -r 127.0.0.1 (only works if localhost is IPV4 address)
rigctl -m 2 -r ::1 (only works if localhost is IPV6 address)
    </pre> </dd> 
 
<dd>On Linux only where ip6-localhost is fe00::0: <pre>rigctld -T ip6-localhost
rigctl -m 2 -r ip6-localhost
    </pre> </dd></dl>
<dl> 
<dt><b>-t</b>, <b>--port</b>=<b><i>number</i></b></dt> 
<dd>Use <i>number</i> as the TCP listening port.</dd>
<dd>The default is 4532.</dd> 
 
<dd><b>Note</b>: As <b>rotctld</b>'s default port is 4533, it is advisable to use even numbered ports for <b>rigctld</b>, e.g. 4532, 4534, 4536, etc.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--show-conf</b></dt> 
<dd>List all config parameters for the radio defined with <b>-m</b> above. Will exit if no <b>-r</b> is given. Note the dummy device has no serial parameters.</dd> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>parm=val</i></b>[<b><i>,parm=val</i></b>]</dt> 
<dd>Set configuration parameter(s). Some common ones are: <br/> <pre><b>async:</b>True enables asynchronous data transfer for backends that support it. This allows use of transceive and spectrum data.
<b>auto_power_on:</b>True enables compatible rigs to be powered up on open
<b>auto_power_off:</b>True enables compatible rigs to be powered down on close
<b>auto_disable_screensaver:</b>True enables compatible rigs to have their screen saver disabled on open
<b>dcd_type:</b>Data Carrier Detect (or squelch) interface type override
<b>dcd_pathname:</b>Path name to the device file of the Data Carrier Detect (or squelch)
<b>disable_yaesu_bandselect:</b>True disables the automatic band select on band change for Yaesu rigs
<b>dtr_state:</b>ON turns on DTR, OFF turns it off, Unset disables it
<b>freq_skip:</b>!=0 skips setting freq on TX_VFO when in RX and on RX_VFO when in TX -- for use with gpredict and rigs that do not have TARGETABLE_VFO
<b>lo_freq:</b>Frequency to add to the VFO frequency for use with a transverter
<b>post_write_delay:</b>Delay in ms between each command sent out
<b>ptt_share:</b>True enables ptt port to be shared with other apps
<b>ptt_type:</b>Push-To-Talk interface type override
<b>ptt_pathname:</b>Path name to the device file of the Push-To-Talk
<b>ptt_bitnum:</b>Push-To-Talk GPIO bit number
<b>retry:</b>Max number of retry
<b>rts_state:</b>ON turns on DTR, OFF turns it off, Unset disables it
<b>twiddle_timeout:</b>For satellite ops when VFOB is twiddled will pause VFOB commands until timeout
<b>twiddle_rit:</b>Suppress get_freq on VFOB for RIT tuning satellites
<b>timeout:</b>Timeout in ms
<b>write_delay:</b>Delay in ms between each byte sent out
<b>tuner_control_pathname:</b>Path name to a script/program to control a tuner with 1 argument of 0/1 for Tuner Off/On
    </pre> </dd>
<dd>Use the <b>-L</b> option above for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--dump-caps</b></dt> 
<dd>Dump capabilities for the radio defined with <b>-m</b> above and exit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all model numbers defined in <b>Hamlib</b> and exit.</dd>
<dd>The list is sorted by model number.</dd> 
 
<dd><b>Note</b>: In Linux the list can be scrolled back using <b>Shift-PageUp</b>/<b>Shift-PageDown</b>, or using the scrollbars of a virtual terminal in X or the cmd window in Windows. The output can be piped to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1), e.g. “rigctld -l | more”.</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--vfo</b></dt> 
<dd>Enable vfo mode.</dd>
<dd>An extra VFO argument will be required in front of each appropriate command (except <b>set_vfo</b>). Otherwise, ‘currVFO’ is used when this option is not set and an extra VFO argument is not used.</dd> 
 
<dd>See <b>chk_vfo</b> below.</dd></dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose mode, cumulative (see <b>DIAGNOSTICS</b> below).</dd> 
<dt><b>-W</b>, <b>--twiddle_timeout</b>=<b><i>seconds</i></b></dt> 
<dd>Enables timeout when VFO twiddling is detected. Some functions will be ignored.</dd>
<dd>Should only be needed when controlling software should be &quot;paused&quot; so you can move the VFO. Continuous movement extends the timeout.</dd></dl>
<dl> 
<dt><b>-w</b>, <b>--twiddle_rit</b>=<b><i>seconds</i></b></dt> 
<dd>Suppress VFOB getfreq so RIT can be twiddled.</dd> 
<dt><b>-x</b>, <b>--uplink</b>=<b><i>option</i></b></dt> 
<dd>1=Sub, 2=Main</dd>
<dd>For GPredict use to ignore get_freq for Sub or Main uplink VFO.</dd> 
 
<dd>Should allow downlink VFO movement without confusing GPredict or the uplink.</dd></dl>
<dl> 
<dt><b>-Z</b>, <b>--debug-time-stamps</b></dt> 
<dd>Enable time stamps for the debug messages.</dd>
<dd>Use only in combination with the <b>-v</b> option as it generates no output on its own.</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--password</b></dt> 
<dd>Sets password on <b>rigctld</b> which requires hamlib to use rig_set_password and rigctl to use \password to access rigctld. A 32-char shared secret will be displayed to be used on the client side. (NOT IMPLEMENTED)</dd> 
<dt><b>-R</b>, <b>--rigctld-idle</b></dt> 
<dd>Will make <b>rigctld</b> close the rig when no clients are connected. Normally remains connected to speed up connects.</dd> 
<dt><b>-b</b>, <b>--bind-all</b></dt> 
<dd>Will make <b>rigctld</b> try to bind to first network device available.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of <b>rigctld</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p>
<p>Please note that the backend for the radio to be controlled, or the radio itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error code.</p> <h2>COMMANDS</h2>
<p>Commands can be sent over the TCP socket either as a single char, or as a long command name plus the value(s) space separated on one ‘\n’ terminated line. See <b>PROTOCOL</b>.</p>
<p>Since most of the <b>Hamlib</b> operations have a <b>set</b> and a <b>get</b> method, a single upper case letter will be used for <b>set</b> methods whereas the corresponding single lower case letter refers to the <b>get</b> method. Each operation also has a long name; prepend a backslash, ‘\’, to send a long command name all in lower case.</p>
<p>Example (Perl): “print $socket &quot;\\dump_caps\n&quot;;” to see what the radio's backend can do (<b>Note</b>: In Perl and many other languages a ‘\’ will need to be escaped with a preceding ‘\’ so that even though two backslash characters appear in the code, only one will be passed to <b>rigctld</b>. This is a possible bug, beware!).</p>
<p><b>Note</b>: The backend for the radio to be controlled, or the radio itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error message.</p>
<p>Here is a summary of the supported commands (In the case of <b>set</b> commands the quoted italicized string is replaced by the value in the description. In the case of <b>get</b> commands the quoted italicized string is the key name of the value returned.):</p>
<dl> 
<dt><b>F</b>, <b>set_freq</b> '<b><i>Frequency</i></b>'</dt> 
<dd>Set '<i>Frequency</i>', in Hz.</dd>
<dd>Frequency may be a floating point or integer value.</dd></dl>
<dl> 
<dt><b>f</b>, <b>get_freq</b></dt> 
<dd>Get '<i>Frequency</i>', in Hz.</dd>
<dd>Returns an integer value and the VFO hamlib thinks is active. Note that some rigs (e.g. all Icoms) cannot track current VFO so hamlib can get out of sync with the rig if the user presses rig buttons like the VFO. rigctld clients should ensure they set the intended VFO or use vfo mode.</dd></dl>
<dl> 
<dt><b>M</b>, <b>set_mode</b> '<b><i>Mode</i></b>' '<b><i>Passband</i></b>'</dt> 
<dd>Set '<i>Mode</i>' and '<i>Passband</i>'.</dd>
<dd>Mode is a token: ‘USB’, ‘LSB’, ‘CW’, ‘CWR’, ‘RTTY’, ‘RTTYR’, ‘AM’, ‘FM’, ‘WFM’, ‘AMS’, ‘PKTLSB’, ‘PKTUSB’, ‘PKTFM’, ‘ECSSUSB’, ‘ECSSLSB’, ‘FA’, ‘SAM’, ‘SAL’, ‘SAH’, ‘DSB’.</dd> 
 
<dd>Passband is in Hz as an integer, -1 for no change, or ‘0’ for the radio backend default. IC7300 can use 1,2,3 to select which filter to use</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Mode token will return a space separated list of radio backend supported Modes. Use this to determine the supported Modes of a given radio backend.</dd></dl>
<dl> 
<dt><b>m</b>, <b>get_mode</b></dt> 
<dd>Get '<i>Mode</i>' and '<i>Passband</i>'.</dd>
<dd>Returns Mode as a token and Passband in Hz as in <b>set_mode</b> above.</dd></dl>
<dl> 
<dt><b>V</b>, <b>set_vfo</b> '<b><i>VFO</i></b>'</dt> 
<dd>Set '<i>VFO</i>'.</dd>
<dd>VFO is a token: ‘VFOA’, ‘VFOB’, ‘VFOC’, ‘currVFO’, ‘VFO’, ‘MEM’, ‘Main’, ‘Sub’, ‘TX’, ‘RX’, ‘MainA’, ‘MainB’, ‘MainC’, ‘SubA’, ‘SubB’ ‘SubC’.</dd> 
 
<dd>In VFO mode (see <b>--vfo</b> option above) only a single VFO parameter is required:</dd> 
 
<dd><pre>$<b> rigctl -m 2029 -r /dev/rig -o</b>
Rig command: V
VFO: VFOB
Rig command:
    </pre> </dd></dl>
<dl> 
<dt><b>v</b>, <b>get_vfo</b></dt> 
<dd>Get current '<i>VFO</i>'.</dd>
<dd>Returns VFO as a token as in <b>set_vfo</b> above.</dd></dl>
<dl> 
<dt><b>J</b>, <b>set_rit</b> '<b><i>RIT</i></b>'</dt> 
<dd>Set '<i>RIT</i>'.</dd>
<dd>RIT is in Hz and can be + or -. A value of ‘0’ resets RIT (Receiver Incremental Tuning) to match the VFO frequency.</dd> 
 
<dd><b>Note</b>: RIT needs to be explicitly activated or deactivated with the <b>set_func</b> command. This allows setting the RIT offset independently of its activation and allows RIT to remain active while setting the offset to ‘0’.</dd></dl>
<dl> 
<dt><b>j</b>, <b>get_rit</b></dt> 
<dd>Get '<i>RIT</i>' in Hz.</dd>
<dd>Returned value is an integer.</dd></dl>
<dl> 
<dt><b>Z</b>, <b>set_xit</b> '<b><i>XIT</i></b>'</dt> 
<dd>Set '<i>XIT</i>'.</dd>
<dd>XIT is in Hz and can be + or -. A value of ‘0’ resets XIT (Transmitter Incremental Tuning) to match the VFO frequency.</dd> 
 
<dd><b>Note</b>: XIT needs to be explicitly activated or deactivated with the <b>set_func</b> command. This allows setting the XIT offset independently of its activation and allows XIT to remain active while setting the offset to ‘0’.</dd></dl>
<dl> 
<dt><b>z</b>, <b>get_xit</b></dt> 
<dd>Get '<i>XIT</i>' in Hz.</dd>
<dd>Returned value is an integer.</dd></dl>
<dl> 
<dt><b>T</b>, <b>set_ptt</b> '<b><i>PTT</i></b>'</dt> 
<dd>Set '<i>PTT</i>'.</dd>
<dd>PTT is a value: ‘0’ (RX), ‘1’ (TX), ‘2’ (TX mic), or ‘3’ (TX data).</dd></dl>
<dl> 
<dt><b>t</b>, <b>get_ptt</b></dt> 
<dd>Get '<i>PTT</i>' status.</dd>
<dd>Returns PTT as a value in <b>set_ptt</b> above.</dd></dl>
<dl> 
<dt><b>S</b>, <b>set_split_vfo</b> '<b><i>Split</i></b>' '<b><i>TX VFO</i></b>'</dt> 
<dd>Set '<i>Split</i>' mode.</dd>
<dd>Split is either ‘0’ = Normal or ‘1’ = Split.</dd> 
 
<dd>Set '<i>TX VFO</i>'.</dd> 
 
<dd>TX VFO is a token: ‘VFOA’, ‘VFOB’, ‘VFOC’, ‘currVFO’, ‘VFO’, ‘MEM’, ‘Main’, ‘Sub’, ‘TX’, ‘RX’.</dd></dl>
<dl> 
<dt><b>s</b>, <b>get_split_vfo</b></dt> 
<dd>Get '<i>Split</i>' mode.</dd>
<dd>Split is either ‘0’ = Normal or ‘1’ = Split.</dd> 
 
<dd>Get '<i>TX VFO</i>'.</dd> 
 
<dd>TX VFO is a token as in <b>set_split_vfo</b> above.</dd></dl>
<dl> 
<dt><b>I</b>, <b>set_split_freq</b> '<b><i>Tx Frequency</i></b>'</dt> 
<dd>Set '<i>TX Frequency</i>', in Hz.</dd>
<dd>Frequency may be a floating point or integer value.</dd></dl>
<dl> 
<dt><b>i</b>, <b>get_split_freq</b></dt> 
<dd>Get '<i>TX Frequency</i>', in Hz.</dd>
<dd>Returns an integer value.</dd></dl>
<dl> 
<dt><b>K</b>, <b>set_split_freq_mode</b> '<b><i>TX Frequency</i></b>' '<b><i>TX Mode</i></b>' '<b><i>TX Passband</i></b>'</dt> 
<dd>Set '<i>TX Frequency</i>' , '<i>TX Mode</i>' and '<i>TX Passband</i>'. See <b>set_split_mode</b> for more information.</dd> 
<dt><b>k</b>, <b>get_split_freq_mode</b></dt> 
<dd>Get the current split settings.</dd> 
<dt><b>X</b>, <b>set_split_mode</b> '<b><i>TX Mode</i></b>' '<b><i>TX Passband</i></b>'</dt> 
<dd>Set '<i>TX Mode</i>' and '<i>TX Passband</i>'.</dd>
<dd>TX Mode is a token: ‘USB’, ‘LSB’, ‘CW’, ‘CWR’, ‘RTTY’, ‘RTTYR’, ‘AM’, ‘FM’, ‘WFM’, ‘AMS’, ‘PKTLSB’, ‘PKTUSB’, ‘PKTFM’, ‘ECSSUSB’, ‘ECSSLSB’, ‘FA’, ‘SAM’, ‘SAL’, ‘SAH’, ‘DSB’.</dd> 
 
<dd>TX Passband is in Hz as an integer, or ‘0’ for the radio backend default.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a TX Mode token will return a space separated list of radio backend supported TX Modes. Use this to determine the supported TX Modes of a given radio backend.</dd></dl>
<dl> 
<dt><b>x</b>, <b>get_split_mode</b></dt> 
<dd>Get '<i>TX Mode</i>' and '<i>TX Passband</i>'.</dd>
<dd>Returns TX Mode as a token and TX Passband in Hz as in <b>set_split_mode</b> above.</dd></dl>
<dl> 
<dt><b>Y</b>, <b>set_ant</b> '<b><i>Antenna</i></b>' '<b><i>Option</i></b>'</dt> 
<dd>Set '<i>Antenna</i>' and '<i>Option</i>'.</dd>
<dd>Number is 1-based antenna# (‘1’, ‘2’, ‘3’, ...).</dd> 
 
<dd>Option depends on rig. For Icom it probably sets the Tx &amp; Rx antennas as in the IC-7851. See your manual for rig specific option values. Most rigs don't care about the option.</dd> 
 
<dd>For the IC-7851, FTDX3000 (and perhaps others) it means this:</dd> 
 
<dd><pre>1 = TX/RX = ANT1  FTDX3000=ANT1/ANT3
2 = TX/RX = ANT2  FTDX3000=ANT2/ANT3
3 = TX/RX = ANT3  FTDX3000=ANT3
4 = TX/RX = ANT1/ANT4
5 = TX/RX = ANT2/ANT4
6 = TX/RX = ANT3/ANT4
    </pre> </dd></dl>
<dl> 
<dt><b>y</b>, <b>get_ant</b> '<b><i>Antenna</i></b>'</dt> 
<dd>Get '<i>Antenna</i>'</dd>
<dd>A value of 0 for Antenna will return the current TX antenna</dd> 
 
<dd>&gt; 0 is 1-based antenna# (‘1’, ‘2’, ‘3’, ...).</dd> 
 
<dd>Option returned depends on rig. For Icom it is likely the RX only flag.</dd></dl>
<dl> 
<dt><b>b</b>, <b>send_morse</b> '<b><i>Morse</i></b>'</dt> 
<dd>Send '<i>Morse</i>' symbols. For Yaesu rigs use memory# (1-5 for most rigs) or up to 50 char message (which will use memory#1) <p>Example from rigctld socket:</p> <pre>b CQ CQ DE ME
    </pre> Yaesu example to send message#1 from rigctld socket: <pre>b 1
    </pre> </dd> 
<dt><b>0xbb</b>, <b>stop_morse</b></dt> 
<dd>Stop sending the current morse code.</dd> 
<dt><b>0xbc</b>, <b>wait_morse</b></dt> 
<dd>Wait for morse to finish -- only works on full break-in.</dd> 
<dt><b>0x94</b>, <b>send_voice_mem</b> '<b><i>Msgnum</i></b>'</dt> 
<dd>Have rig transmit internal message '<i>Msgnum</i>'</dd> 
<dt><b>0xab</b>, <b>stop_voice_mem</b></dt> 
<dd>Stop transmission of internal message</dd> 
<dt><b>0x8b</b>, <b>get_dcd</b></dt> 
<dd>Get '<i>DCD</i>' (squelch) status: ‘0’ (Closed) or ‘1’ (Open).</dd> 
<dt><b>0x8d</b>, <b>set_twiddle</b> '<b><i>Timeout</i></b>'</dt> 
<dd>Set the twiddle '<i>Timeout</i>' in seconds.</dd> 
<dt><b>0x8e</b>, <b>get_twiddle</b></dt> 
<dd>Get the twiddle '<i>Timeout</i>' in seconds.</dd> 
<dt><b>R</b>, <b>set_rptr_shift</b> '<b><i>Rptr Shift</i></b>'</dt> 
<dd>Set '<i>Rptr Shift</i>'.</dd>
<dd>Rptr Shift is one of: ‘+’, ‘-’, or something else for ‘None’.</dd></dl>
<dl> 
<dt><b>r</b>, <b>get_rptr_shift</b></dt> 
<dd>Get '<i>Rptr Shift</i>'.</dd>
<dd>Returns ‘+’, ‘-’, or ‘None’.</dd></dl>
<dl> 
<dt><b>O</b>, <b>set_rptr_offs</b> '<b><i>Rptr Offset</i></b>'</dt> 
<dd>Set '<i>Rptr Offset</i>', in Hz.</dd> 
<dt><b>o</b>, <b>get_rptr_offs</b></dt> 
<dd>Get '<i>Rptr Offset</i>', in Hz.</dd> 
<dt><b>C</b>, <b>set_ctcss_tone</b> '<b><i>CTCSS Tone</i></b>'</dt> 
<dd>Set '<i>CTCSS Tone</i>', in tenths of Hz.</dd> 
<dt><b>c</b>, <b>get_ctcss_tone</b></dt> 
<dd>Get '<i>CTCSS Tone</i>', in tenths of Hz.</dd> 
<dt><b>D</b>, <b>set_dcs_code</b> '<b><i>DCS Code</i></b>'</dt> 
<dd>Set '<i>DCS Code</i>'.</dd> 
<dt><b>d</b>, <b>get_dcs_code</b></dt> 
<dd>Get '<i>DCS Code</i>'.</dd> 
<dt><b>0x90</b>, <b>set_ctcss_sql</b> '<b><i>CTCSS Sql</i></b>'</dt> 
<dd>Set '<i>CTCSS Sql</i>' tone, in tenths of Hz.</dd> 
<dt><b>0x91</b>, <b>get_ctcss_sql</b></dt> 
<dd>Get '<i>CTCSS Sql</i>' tone, in tenths of Hz.</dd> 
<dt><b>0x92</b>, <b>set_dcs_sql</b> '<b><i>DCS Sql</i></b>'</dt> 
<dd>Set '<i>DCS Sql</i>' code.</dd> 
<dt><b>0x93</b>, <b>get_dcs_sql</b></dt> 
<dd>Get '<i>DCS Sql</i>' code.</dd> 
<dt><b>0x95</b>, <b>set_cache</b> '<b><i>Timeout</i></b>'</dt> 
<dd>Set cache timeout in ms.</dd> 
<dt><b>0x96</b>, <b>get_cache</b></dt> 
<dd>Get cache timeout in ms.</dd> 
<dt><b>0x97</b>, <b>uplink</b> '<b><i>Uplink</i></b>'</dt> 
<dd>Set the uplink VFO to '<i>Uplink</i>' (1=Sub, 2=Main).</dd> 
<dt><b>N</b>, <b>set_ts</b> '<b><i>Tuning Step</i></b>'</dt> 
<dd>Set '<i>Tuning Step</i>', in Hz.</dd> 
<dt><b>n</b>, <b>get_ts</b></dt> 
<dd>Get '<i>Tuning Step</i>', in Hz.</dd> 
<dt><b>U</b>, <b>set_func</b> '<b><i>Func</i></b>' '<b><i>Func Status</i></b>'</dt> 
<dd>Set '<i>Func</i>' and '<i>Func Status</i>'.</dd>
<dd>Func is a token: ‘ABM’, ‘AFC’, ‘AFLT’, ‘AIP’, ‘ANF’, ‘ANL’, ‘APF’, ‘ARO’, ‘BC2’, ‘BC’, ‘COMP’, ‘CSQL’, ‘DIVERSITY’, ‘DSQL’, ‘DUAL_WATCH’, ‘FAGC’, ‘FBKIN’, ‘LOCK’, ‘MBC’, ‘MN’, ‘MON’, ‘MUTE’, ‘NB2’, ‘NB’, ‘NR’, ‘OVF_STATUS’, ‘RESUME’, ‘REV’, ‘RF’, ‘RIT’, ‘SATMODE’, ‘SBKIN’, ‘SCEN’, ‘SCOPE’, ‘SEND_MORSE’, ‘SEND_VOICE_MEM’, ‘SPECTRUM’, ‘SPECTRUM_HOLD’, ‘SQL’, ‘SYNC’, ‘TBURST’, ‘TONE’, ‘TRANSCEIVE’, ‘TSQL’, ‘TUNER’, ‘VOX’, ‘VSC’, ‘XIT’. <p> <br/> ABM -- Auto Band Mode <br/> AFC -- Auto Frequency Control ON/OFF <br/> AFLT -- AF Filter setting <br/> AIP -- RF pre-amp (AIP on Kenwood, IPO on Yaesu, etc.) <br/> ANF -- Automatic Notch Filter (DSP) <br/> ANL -- Noise limiter setting <br/> APF -- Audio Peak Filter <br/> ARO -- Auto Repeater Offset <br/> BC -- Beat Canceller <br/> BC2 -- 2nd Beat Cancel <br/> COMP -- Speech Compression <br/> CSQL -- DCS Squelch setting <br/> DIVERSITY -- Diversity receive <br/> DSQL -- Digital modes squelch <br/> DUAL_WATCH -- Dual Watch / Sub Receiver <br/> FAGC -- Fast AGC <br/> FBKIN -- Full Break-in (CW mode) <br/> LOCK -- Lock <br/> MBC -- Manual Beat Canceller <br/> MN -- Manual Notch <br/> MON -- Monitor transmitted signal <br/> MUTE -- Mute <br/> NB -- Noise Blanker <br/> NB2 -- 2nd Noise Blanker <br/> NR -- Noise Reduction (DSP) <br/> OVF_STATUS -- Read overflow status 0=Off, 1=On <br/> RESUME -- Scan auto-resume <br/> REV -- Reverse transmit and receive frequencies <br/> RF -- RTTY Filter <br/> RIT -- Receiver Incremental Tuning <br/> SATMODE -- Satellite mode ON/OFF <br/> SBKIN -- Semi Break-in (CW mode) <br/> SCEN -- scrambler/encryption <br/> SCOPE -- Simple bandscope ON/OFF <br/> SEND_MORSE -- Send specified characters using CW <br/> SEND_VOICE_MEM -- Transmit in SSB message stored in memory <br/> SPECTRUM -- Spectrum scope data output ON/OFF <br/> SPECTRUM_HOLD -- Pause spectrum scope updates ON/OFF <br/> SQL -- Turn Squelch Monitor on/off <br/> SYNC -- Synchronize VFOs <br/> TBURST -- 1750 Hz tone burst <br/> TONE -- CTCSS Tone TX <br/> TRANSCEIVE -- Send radio state changes automatically ON/OFF <br/> TSQL -- CTCSS Activate/De-activate RX <br/> TUNER -- Enable automatic tuner <br/> VOX -- Voice Operated Relay <br/> VSC -- Voice Scan Control <br/> XIT -- Transmitter Incremental Tuning</p>  </dd> 
 
<dd>Func Status is a non null value for “activate” or “de-activate” otherwise, much as TRUE/FALSE definitions in the C language (true is non-zero and false is zero, ‘0’).</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Func token will return a space separated list of radio backend supported set function tokens. Use this to determine the supported functions of a given radio backend.</dd></dl>
<dl> 
<dt><b>u</b>, <b>get_func</b> '<b><i>Func</i></b>'</dt> 
<dd>Get '<i>Func Status</i>'.</dd>
<dd>Returns Func Status as a non null value for the Func token given as in <b>set_func</b> above.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Func token will return a space separated list of radio backend supported get function tokens. Use this to determine the supported functions of a given radio backend.</dd></dl>
<dl> 
<dt><b>L</b>, <b>set_level</b> '<b><i>Level</i></b>' '<b><i>Level Value</i></b>'</dt> 
<dd>Set '<i>Level</i>' and '<i>Level Value</i>'.</dd>
<dd>Level is a token: ‘AF’, ‘AGC’, ‘AGC_TIME’, ‘ALC’, ‘ANTIVOX’, ‘APF’, ‘ATT’, ‘BAL’, ‘BAND_SELECT’, ‘BKINDL’, ‘BKIN_DLYMS’, ‘COMP’, ‘COMP_METER’, ‘CWPITCH’, ‘ID_METER’, ‘IF’, ‘KEYSPD’, ‘METER’, ‘MGC’, ‘MGF’, ‘MGL’, ‘MICGAIN’, ‘MONITOR_GAIN’, ‘NB’, ‘NOTCHF’, ‘NOTCHF_RAW’, ‘NR’, ‘PBT_IN’, ‘PBT_OUT’, ‘PREAMP’, ‘RAWSTR’, ‘RF’, ‘RFPOWER’, ‘RFPOWER_METER’, ‘RFPOWER_METER_WATTS’, ‘SLOPE_HIGH’, ‘SLOPE_LOW’, ‘SPECTRUM_ATT’, ‘SPECTRUM_AVG’, ‘SPECTRUM_EDGE_HIGH’, ‘SPECTRUM_EDGE_LOW’, ‘SPECTRUM_MODE’, ‘SPECTRUM_REF’, ‘SPECTRUM_SPAN’, ‘SPECTRUM_SPEED’, ‘SQL’, ‘STRENGTH’, ‘SWR’, ‘TEMP_METER’, ‘USB_AF’, ‘USB_AF_INPUT’, ‘VD_METER’, ‘VOXDELAY’, ‘VOXGAIN’.</dd> 
 
<dd>The Level Value can be a float or an integer value. For the AGC token the value is one of ‘0’ = OFF, ‘1’ = SUPERFAST, ‘2’ = FAST, ‘3’ = SLOW, ‘4’ = USER, ‘5’ = MEDIUM, ‘6’ = AUTO. Note that not all values work on all rigs. To list usable values do <pre>rigctl -m MODEL_ID -u | grep &quot;AGC levels&quot;
    </pre> or for Windows <pre>rigctl -m MODEL_ID -u | find &quot;AGC levels&quot;
    </pre> </dd> 
 
<dd>Level units <br/> <pre>0.0-1.0 where 0=0% and 1.0=100% (except for BAL where 50% is center)
    AF, ALC, ANTIVOX, BAL, COMP, MICGAIN, MONITOR_GAIN, NOTCHF_RAW, NR, RF, RFPOWER, RFPOWER_METER, USB_AF, VOXGAIN
Amps
    ID_METER(A)
dB
    NL, COMP_METER, PREAMP, ATT, SLOPE_LOW, SLOPE_HIGH, SPECTRUM_REF, SPECTRUM_ATT, STRENGTH
Degrees(temperature)
    TEMP_METER(C)
Hz
    CWPITCH, IF, NOTCHF, PBT_IN, PBT_OUT, SPECTRUM_EDGE_LOW, SPECTRUM_EDGE_HIGH, SPECTRUM_SPAN
Seconds
    VOXDELAY(ds), BKINDL(ms), BKIN_DLYMS(ms)
Raw info from rig
    RAWSTR, BANDSELECT (subject to change -- index right now but may convert to band name)
SWR
    SWR
Volts
    VD_METER
Lookup - if level shows 0/0/0 then it's probably a lookup value
    METER RIG_METER_XXXX 1=SWR, 2=COMP, 4=ALC, 8=IC, 16=DB, 32=PO, 64=VDD, 128=Temp
    AGC 0=None, 1=SuperFast, 2=Fast, 3=Slow, 4=User, 5=Medium, 6=Auto
        Note: Not all AGC values may be available -- see AGC Level in dumpcaps (e.g. rigctl -m 1035 -u | grep AGC)
    SPECTRUM_MODE 0=None, 1=Center, 2=Fixed, 3=Center Scroll, 4=Fixed Scroll
    SPECTRUM_AVG rig specific
METER -- SWR,COMP,ALC,IC/ID,DB,PO,VDD,TEMP or can use the numbers above in Lookup l METER returns the meter number=name
Watts
    RFPOWER_METER_WATTS
WPM
    KEYSPD
    </pre> </dd> 
 
 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Level token will return a space separated list of radio backend supported set level tokens. Use this to determine the supported levels of a given radio backend.</dd></dl>
<dl> 
<dt><b>l</b>, <b>get_level</b> '<b><i>Level</i></b>'</dt> 
<dd>Get '<i>Level Value</i>'.</dd>
<dd>Returns Level Value as a float or integer for the Level token given as in <b>set_level</b> above.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Level token will return a space separated list of radio backend supported get level tokens. Use this to determine the supported levels of a given radio backend.</dd></dl>
<dl> 
<dt><b>P</b>, <b>set_parm</b> '<b><i>Parm</i></b>' '<b><i>Parm Value</i></b>'</dt> 
<dd>Set '<i>Parm</i>' and '<i>Parm Value</i>'.</dd>
<dd>Parm is a token: ‘AFIF’, ‘AFIF_ACC’, ‘AFIF_LAN’, ‘AFIF_WLAN’, ‘ANN’, ‘APO’, ‘BACKLIGHT’, ‘BANDSELECT’, ‘BAT’, ‘BEEP’, ‘KEYERTYPE’, ‘KEYLIGHT’, ‘SCREENSAVER’, ‘TIME’.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Parm token will return a space separated list of radio backend supported set parameter tokens. Use this to determine the supported parameters of a given radio backend.</dd> 
 
<dd>ANN -- &quot;Announce&quot; level, see ann_t <br/> APO -- Auto power off, int in minute <br/> BACKLIGHT -- LCD light, float [0.0 ... 1.0] <br/> BEEP -- Beep on keypressed, int (0,1) <br/> TIME -- hh:mm:ss, int in seconds from 00:00:00 <br/> BAT -- battery level, float [0.0 ... 1.0] <br/> KEYLIGHT -- Button backlight, on/off <br/> SCREENSAVER -- rig specific timeouts <br/> AFIF -- 0=AF audio, 1=IF audio -- see IC-7300/9700/705 <br/> BANDSELECT -- band name, e.g. BAND160M, BAND80M.... a ? instead of band will show band possibilities <br/> KEYERTYPE -- Icom keyer type 0,1,2 or STRAIGHT,BUG,PADDLE  </dd></dl>
<dl> 
<dt><b>p</b>, <b>get_parm</b> '<b><i>Parm</i></b>'</dt> 
<dd>Get '<i>Parm Value</i>'.</dd>
<dd>Returns Parm Value as a float or integer for the Parm token given as in <b>set_parm</b> above.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Parm token will return a space separated list of radio backend supported get parameter tokens. Use this to determine the supported parameters of a given radio backend.</dd></dl>
<dl> 
<dt><b>B</b>, <b>set_bank</b> '<b><i>Bank</i></b>'</dt> 
<dd>Set '<i>Bank</i>'.</dd>
<dd>Sets the current memory bank number.</dd></dl>
<dl> 
<dt><b>E</b>, <b>set_mem</b> '<b><i>Memory#</i></b>'</dt> 
<dd>Set '<i>Memory#</i>' channel number.</dd> 
<dt><b>e</b>, <b>get_mem</b></dt> 
<dd>Get '<i>Memory#</i>' channel number.</dd> 
<dt><b>G</b>, <b>vfo_op</b> '<b><i>Mem/VFO Op</i></b>'</dt> 
<dd>Perform a '<i>Mem/VFO Op</i>'.</dd>
<dd>Mem/VFO Operation is a token: ‘CPY’, ‘XCHG’, ‘FROM_VFO’, ‘TO_VFO’, ‘MCL’, ‘UP’, ‘DOWN’, ‘BAND_UP’, ‘BAND_DOWN’, ‘LEFT’, ‘RIGHT’, ‘TUNE’, ‘TOGGLE’.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Mem/VFO Op token will return a space separated list of radio backend supported Set Mem/VFO Op tokens. Use this to determine the supported Mem/VFO Ops of a given radio backend.</dd></dl>
<dl> 
<dt><b>g</b>, <b>scan</b> '<b><i>Scan Function</i></b>' '<b><i>Scan Channel</i></b>'</dt> 
<dd>Perform a '<i>Scan Function</i>' on a '<i>Scan Channel</i>'.</dd>
<dd>Scan Function is a token: ‘DELTA’, ‘MEM’, ‘PLT’, ‘PRIO’, ‘PROG’, ‘SLCT’, ‘STOP’, ‘VFO’.</dd> 
 
<dd>Scan Option is an integer.</dd> 
 
<dd>Scan Option for Yaesu rigs 0=STOP, 1=UP, 2=DOWN.</dd> 
 
<dd>Scan Option for Icom rigs is a channel number to program with G otherwise not used.</dd> 
 
<dd>Scan Option for Kenwood rigs is not used.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Scan Fct token will return a space separated list of radio backend supported Scan Function tokens. Use this to determine the supported Scan Functions of a given radio backend.</dd></dl>
<dl> 
<dt><b>H</b>, <b>set_channel</b> '<b><i>Channel</i></b>'</dt> 
<dd>Set memory '<i>Channel</i>' data.</dd>
<dd>Sets memory channel information</dd></dl>
<dl> 
<dt><b>h</b>, <b>get_channel</b> '<b><i>Channel</i></b>'<b> '</b><i>readonly</i><b>'</b></dt> 
<dd>Get channel memory.</dd>
<dd>If readonly!=0 then only channel data is returned and rig remains on the current channel. If readonly=0 then rig will be set to the channel requested.</dd></dl>
<dl> 
<dt><b>A</b>, <b>set_trn</b> '<b><i>Transceive</i></b>'</dt> 
<dd>Set '<i>Transceive</i>' mode.</dd>
<dd>Transceive is a token: ‘OFF’, ‘RIG’, ‘POLL’.</dd> 
 
<dd>Transceive is a mechanism for radios to report events without a specific call for information.</dd> 
 
<dd><b>Note</b>: Passing a ‘?’ (query) as the first argument instead of a Transceive token will return a space separated list of radio backend supported Transceive mode tokens. Use this to determine the supported Transceive modes of a given radio backend.</dd></dl>
<dl> 
<dt><b>a</b>, <b>get_trn</b></dt> 
<dd>Get '<i>Transceive</i>' mode.</dd>
<dd>Transceive mode (reporting event) as in <b>set_trn</b> above.</dd></dl>
<dl> 
<dt><b>*</b>, <b>reset</b> '<b><i>Reset</i></b>'</dt> 
<dd>Perform rig '<i>Reset</i>'.</dd>
<dd>Reset is a value: ‘0’ = None, ‘1’ = Software reset, ‘2’ = VFO reset, ‘4’ = Memory Clear reset, ‘8’ = Master reset.</dd> 
 
<dd>Since these values are defined as a bitmask in <i>include/hamlib/rig.h</i>, it should be possible to OR these values together to do multiple resets at once, if the backend supports it or supports a reset action via rig control at all.</dd></dl>
<dl> 
<dt><b>0x87</b>, <b>set_powerstat</b> '<b><i>Power Status</i></b>'</dt> 
<dd>Set '<i>Power Status</i>'.</dd>
<dd>Power Status is a value: ‘0’ = Power Off, ‘1’ = Power On, ‘2’ = Power Standby (enter standby), ‘4’ = Power Operate (leave standby).</dd></dl>
<dl> 
<dt><b>0x88</b>, <b>get_powerstat</b></dt> 
<dd>Get '<i>Power Status</i>' as in <b>set_powerstat</b> above.</dd> 
<dt><b>0x89</b>, <b>send_dtmf</b> '<b><i>Digits</i></b>'</dt> 
<dd>Set DTMF '<i>Digits</i>'.</dd> 
<dt><b>0x8a</b>, <b>recv_dtmf</b></dt> 
<dd>Get DTMF '<i>Digits</i>'.</dd> 
<dt><b>0xac</b>, <b>set_conf</b> '<b><i>Token</i></b>'<b> </b>'<b><i>Value</i></b>'</dt> 
<dd>Set '<i>Token</i>' to '<i>Value</i>'.</dd> 
<dt><b>0xad</b>, <b>get_conf</b> '<b><i>Token</i></b>'</dt> 
<dd>Get value of '<i>Token</i>'.</dd> 
<dt><b>_</b>, <b>get_info</b></dt> 
<dd>Get misc information about the rig.</dd> 
<dt><b>0xf5</b>, <b>get_rig_info</b></dt> 
<dd>Get misc information about the rig vfo status and other info.</dd> 
<dt><b>0xf1</b>, <b>halt</b></dt> 
<dd>When issued inside <b>rigctl</b> it quits it; when issued by another client it quits <b>rigctld</b> instead.</dd> 
<dt><b>0xf3</b>, <b>get_vfo_info</b> '<b><i>VFO</i></b>'</dt> 
<dd>Get misc information about a specific vfo.</dd> 
<dt><b>0xf4</b>, <b>get_vfo_list</b></dt> 
<dd>Get the names of the available VFOs.</dd> 
<dt><b>0xf6</b>, <b>get_modes</b></dt> 
<dd>Get all supported bandwidths for all modes.</dd> 
<dt><b>0xf7</b>, <b>get_mode_bandwidths</b> '<b><i>Mode</i></b>'</dt> 
<dd>Get bandwidths of '<i>Mode</i>'. See also <b>get_modes.</b></dd> 
<dt><b>dump_state</b></dt> 
<dd>Return certain state information about the radio backend.</dd> 
<dt><b>1</b>, <b>dump_caps</b></dt> 
<dd>Not a real rig remote command, it just dumps capabilities, i.e. what the backend knows about this model, and what it can do.</dd>
<dd>TODO: Ensure this is in a consistent format so it can be read into a hash, dictionary, etc. Bug reports requested.</dd> 
 
<dd><b>Note</b>: This command will produce many lines of output so be very careful if using a fixed length array! For example, running this command against the Dummy backend results in over 5kB of text output.</dd> 
 
<dd>VFO parameter is not used in 'VFO mode'.</dd></dl>
<dl> 
<dt><b>2</b>, <b>power2mW</b> '<b><i>Power [0.0..1.0]</i></b>' '<b><i>Frequency</i></b>' '<b><i>Mode</i></b>'</dt> 
<dd>Returns '<i>Power mW</i>'.</dd>
<dd>Converts a Power value in a range of <i>0.0</i>...<i>1.0</i> to the real transmit power in milli-Watts (integer).</dd> 
 
<dd>'<i>Frequency</i>' and '<i>Mode</i>' also need to be provided as output power may vary according to these values.</dd> 
 
<dd>VFO parameter is not used in VFO mode.</dd></dl>
<dl> 
<dt><b>3</b>, <b>dump_conf</b></dt> 
<dd>Not a real rig remote command, it just dumps the current configuration with allowed ranges of values.</dd> 
<dt><b>4</b>, <b>mW2power</b> '<b><i>Power mW</i></b>' '<b><i>Frequency</i></b>' '<b><i>Mode</i></b>'</dt> 
<dd>Returns '<i>Power [0.0..1.0]</i>'.</dd>
<dd>Converts the real transmit power in milli-Watts (integer) to a Power value in a range of <i>0.0 ... 1.0</i>.</dd> 
 
<dd>'<i>Frequency</i>' and '<i>Mode</i>' also need to be provided as output power may vary according to these values.</dd> 
 
<dd>VFO parameter is not used in VFO mode.</dd></dl>
<dl> 
<dt><b>w</b>, <b>send_cmd</b> '<b><i>Cmd</i></b>'</dt> 
<dd>Send a raw command string to the radio.</dd>
<dd>This is useful for testing and troubleshooting radio commands and responses when developing a backend.</dd> 
 
<dd>For binary protocols enter values as \0xAA\0xBB. Expect a '<i>Reply</i>' from the radio which will likely be a binary block or an ASCII string depending on the radio's protocol (see your radio's computer control documentation). If you are testing a protocol like SmartSDR where there are spaces in the commands use quote, e.g. w &quot;C0|set slice 0 tx=1&quot;</dd> 
 
<dd>The command terminator, set by the <b>send-cmd-term</b> option above, will terminate each command string sent to the radio. This character should not be a part of the input string.</dd></dl>
<dl> 
<dt><b>W</b>, <b>send_cmd_rx</b> '<b><i>Cmd</i>'</b> <b><i>nbytes_or_terminator_char</i></b></dt> 
<dd>Send a raw command string to the radio and expect nbytes returned or the terminator char (e.g. ;).</dd>
<dd>This is useful for testing and troubleshooting radio commands and responses when developing a backend. If the # of bytes requested is &lt;= the number actually returned no timeout will occur. If a char is provided it will be used to terminate reading the string so ';' is popular for Kenwood/Yaesu commands for example.</dd> 
 
<dd>The command argument can have no spaces in it. For binary protocols enter values as \0xAA\0xBB. Expect a '<i>Reply</i>' from the radio which will likely be a binary block or an ASCII string depending on the radio's protocol (see your radio's computer control documentation).</dd> 
 
<dd>The command terminator, set by the <b>send-cmd-term</b> option above, will terminate each command string sent to the radio. This character should not be a part of the input string.</dd></dl>
<dl> 
<dt><b>set_clock</b> '<b><i>DateTime</i></b>'</dt> 
<dd>Set '<i>DateTime</i>'</dd>
<dd>Sets rig clock -- note that some rigs do not handle seconds or milliseconds. If you try to set sec/msec and rig does not support it you will get a debug warning message. Format is ISO8601. Formats accepted allow for 2-digit or 4-digit time zone <pre>YYYY-MM-DDTHH:MM:SS.SSS+ZZ (where +ZZ is either -/+ UTC offset HH)
YYYY-MM-DDTHH:MM:SS.SSS+ZZZZ (where +ZZZZ is either -/+ UTC offset HHMM)
YYYY-MM-DDTHH:MM:SS+ZZ
YYYY-MM-DDTHH:MM:SS+ZZZZ
YYYY-MM-DDTHH:MM+ZZ
YYYY-MM-DDTHH:MM+ZZZZ
YYYY-MM-DD (sets date only)
local (sets both clocks to local time)
utc (sets both clocks to utc time)
    </pre> Note: Icom rigs expect you to set local time and the hours off to UTC. So...4PM EST example would be 2021-12-01T16:00:00-0500 But...if you want to display GMT you must set the clock for GMT with zero UTC offset. Hopefully Icom will allow displaying either clock in the future <p>Note: Kenwood rigs only allow setting local clock, and then only if not autoset by NTP. Trying to set clock when NTP is in use will set the offset, but not the time - and no error status will be returned. Time displayed on the auxiliary clock is solely determined by UTC and the aux offset.</p> </dd></dl>
<dl> 
<dt><b>get_clock</b></dt> 
<dd>Get '<i>RigTime</i>'</dd>
<dd>Gets rig clock -- note that some rigs do not handle seconds or milliseconds. Format is ISO8601 YYYY-MM-DDTHH:MM:SS.sss+ZZ where +ZZ is either -/+ UTC offset</dd></dl>
<dl> 
<dt><b>chk_vfo</b></dt> 
<dd>Get '<i>Status</i>'</dd>
<dd>Returns Status as 1 if vfo option is on and 0 if vfo option is off. This command reflects the -o switch for <b>rigctl</b> and <b>rigctld</b> and can be dynamically changed by <b>set_vfo_opt.</b></dd></dl>
<dl> 
<dt><b>set_vfo_opt</b> '<b><i>Status</i></b>'</dt> 
<dd>Set '<i>Status</i>'</dd>
<dd>Set vfo option Status 1=on or 0=off This is the same as using the -o switch for <b>rigctl</b> and <b>rigctld.</b> This can be dynamically changed while running.</dd></dl>
<dl> 
<dt><b>set_separator</b> '<b><i>SeparatorChar</i></b>'</dt> 
<dd>Set '<i>SeparatorChar</i>'</dd>
<dd>Change rigctld response to use a special char instead of newline (recommend #). Handy for node-red's tcprequest node. This can be dynamically changed while running.</dd></dl>
<dl> 
<dt><b>get_separator</b></dt> 
<dd>Get '<i>SeparatorChar</i>'</dd>
<dd>Shows the current SeparatorChar.</dd></dl>
<dl> 
<dt><b>pause</b> '<b><i>Seconds</i></b>'</dt> 
<dd>Pause for the given whole (integer) number of '<i>Seconds</i>' before sending the next command to the radio.</dd> 
<dt><b>password</b> '<b><i>Password</i></b>'</dt> 
<dd>Sends password to rigctld when rigctld has been secured with -A. Must use the 32-char shared secret from rigctld. (NOT IMPLEMENTED)</dd> 
<dt><b>set_lock_mode</b> '<b><i>Locked</i></b>'</dt> 
<dd>Turns mode lock on(1) or off(0) (only when using rigctld). Turning on will prevent all clients from changing the rig mode. For example this is useful when running CW Skimmer in FM mode on an IC-7300. Clicking spots in a spotting program will not change the VFOA mode when lock is on. So &quot;set_lock_mode 1&quot; when CW Skimmer is started and &quot;set_lock_mode 0&quot; when CW Skimmer is stopped.</dd> 
<dt><b>get_lock_mode</b></dt> 
<dd>Returns current lock mode status 1=On, 2=Off (only useful when using rigctld)</dd> 
<dt><b>send_raw</b> '<b><i>Terminator</i></b>' '<b><i>String</i></b>'</dt> 
<dd>Can send ASCII string or 0xnn values or xnn values -- there can be no spaces in the command string. Possible terminator values are CR, LF, ;, ICOM, 0-100 (bytes to read), or -1 meaning unknown (will timeout on read) Examples (note that a ; must be escaped in Unix/Linux):</dd>
<dd>For Windows &amp; Unix/Linux we have a new colon-separated format for hex digits <pre>  send_raw icom 0xFE:0xFE:0x94:0x03:0xFD Note: colon-separated does not have to be escaped on Unix/Linux
  send_raw -1 0xFE:0xFE:0x94:0x03:0xFD
  send_raw 14 0xFE:0xFE:0x94:0x03:0xFD
  Note that ASCII commands still require escaping the semicolon on Unix/Linux
  send_raw \; FA\;MD\;
    </pre> For Windows: <pre>  send_raw ; FA;MD;
  send_raw icom 0xFE;0xFE;0x94;0x03;0xFD
  send_raw -1 0xFE;0xFE;0x94;0x03;0xFD
  send_raw 14 0xFE;0xFE;0x94;0x03;0xFD
    </pre> For Unix/Linux <pre>  send_raw icom 0xFE;0xFE;0x94;0x03;0xFD
  send_raw \; FA\;MD\;
  send_raw -1 0xFE;0xFE;0x94;0x03;0xFD
  send_raw 14 0xFE;0xFE;0x94;0x03;0xFD
    </pre> </dd></dl>
<dl> 
<dt><b>client_version</b> '<b><i>String</i></b>'</dt> 
<dd>Client can send its version to <b>rigctld</b> and get feedback on compatibility, deprecation, and alternatives</dd> 
<dt><b>hamlib_version</b></dt> 
<dd>Returns Hamlib version with ISO8601 date/time</dd> 
<dt><b>test</b></dt> 
<dd>Performs test routines. Under development.</dd> 
<dt><b>set_gpio</b> '<b><i>GPIO#</i></b>' '<b><i>0/1</i></b>'</dt> 
<dd>Sets GPIO1, GPIO2, GPIO3, GPIO4 on the GPIO ptt port Can also use 1,2,3,4</dd> 
<dt><b>get_gpio</b> '<b><i>GPIO#</i></b>'</dt> 
<dd>Reads GPIO1, GPIO2, GPIO3, GPIO4 on the GPIO ptt port Can also use 1,2,3,4</dd> 
<dt><b>skip_init</b></dt> 
<dd>Skips rig initialization -- useful when executing commands with rigctl to speed up things</dd>
</dl> <h2>PROTOCOL</h2>
<p>There are two protocols in use by <b>rigctld</b>, the <b>Default Protocol</b> and the <b>Extended Response Protocol</b>.</p>
<p>The <b>Default Protocol</b> is intended primarily for the communication between <b>Hamlib</b> library functions and <b>rigctld</b> (“NET rigctl”, available using radio model ‘2’).</p>
<p>The <b>Extended Response Protocol</b> is intended to be used with scripts or other programs interacting directly with <b>rigctld</b> as consistent feedback is provided.</p> <h3>Default Protocol</h3>
<p>The <b>Default Protocol</b> is intentionally simple. Commands are entered on a single line with any needed values. In practice, reliable results are obtained by terminating each command string with a newline character, ‘\n’.</p>
<p>Example set frequency and mode commands (Perl code (typed text shown in bold)):</p>

<pre><b>print $socket &quot;F 14250000\n&quot;;</b>
<b>print $socket &quot;\\set_mode LSB 2400\n&quot;;</b>   # escape leading '\'
</pre><p>A one line response will be sent as a reply to <b>set</b> commands, “RPRT <i>x</i>\n” where <i>x</i> is the Hamlib error code with ‘0’ indicating success of the command.</p>
<p>Responses from <b>rigctld</b> <b>get</b> commands are text values and match the same tokens used in the <b>set</b> commands. Each value is returned on its own line. On error the string “RPRT <i>x</i>\n” is returned where <i>x</i> is the Hamlib error code.</p>
<p>Example get frequency (Perl code):</p>

<pre><b>print $socket &quot;f\n&quot;;</b>
&quot;14250000\n&quot;
</pre><p>Most <b>get</b> functions return one to three values. A notable exception is the <b>dump_caps</b> command which returns many lines of <b>key</b>:<i>value</i> pairs.</p>
<p>This protocol is primarily used by the “NET rigctl” (rigctl model 2) backend which allows applications already written for Hamlib's C API to take advantage of <b>rigctld</b> without the need of rewriting application code. An application's user can select rotator model 2 (“NET rigctl”) and then set <b>rig_pathname</b> to “localhost:4532” or other network <i>host</i>:<i>port</i> (set by the <b>-T</b>/<b>-t</b> options, respectively, above).</p> <h3>Extended Response Protocol</h3>
<p>The Extended Response protocol adds several rules to the strings returned by <b>rigctld</b> and adds a rule for the command syntax.</p>
<p>1. The command received by <b>rigctld</b> is echoed with its long command name followed by the value(s) (if any) received from the client terminated by the specified response separator as the first record of the response.</p>
<p>2. The last record of each block is the string “RPRT <i>x</i>\n” where <i>x</i> is the numeric return value of the Hamlib backend function that was called by the command.</p>
<p>3. Any records consisting of data values returned by the radio backend are prepended by a string immediately followed by a colon then a space and then the value terminated by the response separator. e.g. “Frequency: 14250000\n” when the command was prepended by ‘+’.</p>
<p>4. All commands received will be acknowledged by <b>rigctld</b> with records from rules 1 and 2. Records from rule 3 are only returned when data values must be returned to the client.</p>
<p>An example response to a <b>set_mode</b> command sent from the shell prompt (note the prepended ‘+’):</p>

<pre>$ <b>echo &quot;+M USB 2400&quot; | nc -w 1 localhost 4532</b>
set_mode: USB 2400
RPRT 0
</pre><p>In this case the long command name and values are returned on the first line and the second line contains the end of block marker and the numeric radio backend return value indicating success.</p>
<p>An example response to a <b>get_mode</b> query:</p>

<pre>$ <b>echo &quot;+\get_mode&quot; | nc -w 1 localhost 4532</b>
get_mode:
Mode: USB
Passband: 2400
RPRT 0
</pre><dl> 
 
<dd><b>Note</b>: The ‘\’ is still required for the long command name even with the ERP character.</dd>
</dl>
<p>In this case, as no value is passed to <b>rigctld</b>, the first line consists only of the long command name. The final line shows that the command was processed successfully by the radio backend.</p>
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
<dd>Reserved for help in <b>rigctl</b>.</dd> 
<dt>‘<b>_</b>’</dt> 
<dd>Reserved for <b>get_info</b> short command</dd> 
<dt>‘<b>#</b>’</dt> 
<dd>Reserved for comments when reading a command file script.</dd>
<dd><b>Note</b>: Other punctuation characters have not been tested! Use at your own risk.</dd></dl>
<p>For example, invoking a <b>get_mode</b> query with a leading ‘;’ returns:</p>

<pre>get_mode:;Mode: USB;Passband: 2400;RPRT 0
</pre><p>Or, using the pipe character ‘|’ returns:</p>

<pre>get_mode:|Mode: USB|Passband: 2400|RPRT 0
</pre><p>And a <b>set_mode</b> command prepended with a ‘|’ returns:</p>

<pre>set_mode: USB 2400|RPRT 0
</pre><p>Such a format will allow reading a response as a single event using a preferred response separator. Other punctuation characters have not been tested!</p>
<p>The following commands have been tested with the Extended Response protocol and the included <b>testctld.pl</b> Perl script:</p>
<dl> 
 
<dd><b>set_freq</b>, <b>get_freq</b>, <b>set_split_freq</b>, <b>get_split_freq</b>, <b>set_mode</b>, <b>get_mode</b>, <b>set_split_mode</b>, <b>get_split_mode</b>, <b>set_vfo</b>, <b>get_vfo</b>, <b>set_split_vfo</b>, <b>get_split_vfo</b>, <b>set_rit</b>, <b>get_rit</b>, <b>set_xit</b>, <b>get_xit</b>, <b>set_ptt</b>, <b>get_ptt</b>, <b>power2mW</b>, <b>mW2power</b>, <b>dump_caps</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXAMPLES</h2>
<p>Start <b>rigctld</b> for a Yaesu FT-920 using a USB-to-serial adapter and backgrounding:</p>

<pre>$<b> rigctld -m 1014 -r /dev/ttyUSB1 &amp;</b>
</pre><p>Start <b>rigctld</b> for a Yaesu FT-920 using a USB-to-serial adapter while setting baud rate and stop bits, and backgrounding:</p>

<pre>$<b> rigctld -m 1014 -r /dev/ttyUSB1 -s 4800 -C stop_bits=2 &amp;</b>
</pre><p>Start <b>rigctld</b> for an Elecraft K3 using COM2 on MS Windows:</p>

<pre>$<b> rigctld -m 2029 -r COM2</b>
</pre><p>Connect to the already running <b>rigctld</b> and set the frequency to 14.266 MHz with a 1 second read timeout using the default protocol from the shell prompt:</p>

<pre>$ <b>echo &quot;\set_freq 14266000&quot; | nc -w 1 localhost 4532</b>
</pre><p>Connect to a running <b>rigctld</b> with <b>rigctl</b> on the local host:</p>

<pre>$<b> rigctl -m2</b>
</pre><h2>SECURITY</h2>
<p>No authentication whatsoever; DO NOT leave this TCP port open wide to the Internet. Please ask if stronger security is needed or consider using a Secure Shell (<b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)) tunnel.</p>
<p>As <b>rigctld</b> does not need any greater permissions than <b>rigctl</b>, it is advisable to not start <b>rigctld</b> as “root” or another system user account in order to limit any vulnerability.</p> <h2>BUGS</h2>
<p>The daemon is not detaching and backgrounding itself.</p>
<p>Multiple clients using the daemon may experience contention with the connected radio.</p>
<p>Report bugs to:</p>
<dl> 
 
<dd> <pre><a href="mailto:hamlib-developer@lists.sourceforge.net">
Hamlib Developer mailing list</a></pre> </dd>
</dl> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2010 Stephane Fillod <br/> Copyright © 2000-2018 the Hamlib Group (various contributors) <br/> Copyright © 2011-2020 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
