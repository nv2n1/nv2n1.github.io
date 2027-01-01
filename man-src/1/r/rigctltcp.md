---
title: "rigctltcp(1)"
name: "rigctltcp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rigctltcp/"
description: "rigctltcp – TCP multicast control of radio transceivers and receivers"
---

<p>rigctltcp – TCP multicast control of radio transceivers and receivers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rigctltcp</code></td> <td>[<b>-hlLuoVR</b>] [<b>-m</b> <i>id</i>] [<b>-r</b> <i>device</i>] [<b>-p</b> <i>device</i>] [<b>-d</b> <i>device</i>] [<b>-P</b> <i>type</i>] [<b>-D</b> <i>type</i>] [<b>-s</b> <i>baud</i>] [<b>-c</b> <i>id</i>] [<b>-S</b> <i>char</i>] [<b>-C</b> <i>parm=val</i>] [<b>-T</b> <i>ipaddr</i>] [<b>-t</b> <i>num</i>] [<b>-M</b> <i>addr</i>] [<b>-n</b> <i>port</i>] [<b>-W</b> <i>secs</i>] [<b>-w</b> <i>secs</i>] [<b>-x</b> <i>option</i>] [<b>-A</b> <i>password</i>] [<b>-v</b>[<b>-Z</b>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Network daemon enabling UDP multicast broadcasts containing rig snapshot data. Supports bidirectional rig control and status. Broadcast data can be either <b>rigctld</b>(1) token pairs or <i>JSON</i>.</p>
<p>All packets are tagged with a unique <i>id</i> string so multiple rigs can broadcast/rx on the same port. Will eventually be able to set frequency, mode, passband width, PTT status, satmode, and split status to start since those are common to many apps. More functions plan to be added as time goes on.</p>
<p>Broadcast packet contents are based on <i>get_rig_info</i> output and may contain multiple VFO lines. See <b>EXAMPLES</b> below.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax. Short options that take an argument may have the value follow immediately or be separated by a space. Long options starting with two dashes (‘-’) require an ‘=’ between the option and any argument.</p>
<p>Here is a summary of the supported options:</p>
<dl> 
<dt><b>-m</b>, <b>--model</b>=<b><i>ID</i></b></dt> 
<dd>Select radio model number. Defaults to Dummy, <i>ID</i> <b>1</b>.</dd>
<dd>See model list (use “rigctltcp -l”).</dd> 
 
<dd><b>Note</b>: <b>rigctltcp</b> (or third party software using the C API) will use <i>ID</i> <b>2</b> for <b>NET rigctl</b> (communicating with <b>rigctld</b>).</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--rig-file</b>=<b><i>DEVICE</i></b></dt> 
<dd>Use <i>DEVICE</i> as the file name of the port connected to the radio.</dd>
<dd>Typically <i>/dev/ttyS0</i>, <i>/dev/ttyS1</i>, <i>/dev/ttyUSB0</i>, etc. on Linux, <i>COM1</i>, <i>COM2</i>, etc. on MS Windows. The BSD flavors and MacOS have their own device names. See your system's documentation.</dd> 
 
<dd>Can be a network address:port, e.g. <i>127.0.0.1:12345</i></dd> 
 
<dd>The special string “uh-rig” may be given to enable micro-ham device support.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--ptt-file</b>=<b><i>DEVICE</i></b></dt> 
<dd>Use <i>DEVICE</i> as the file name of the Push To Talk device using a device filename as described in <b>-r</b> above.</dd> 
<dt><b>-d</b>, <b>--dcd-file</b>=<b><i>DEVICE</i></b></dt> 
<dd>Use <i>DEVICE</i> as the file name of the Data Carrier Detect device using a device filename as described in <b>-r</b> above.</dd> 
<dt><b>-P</b>, <b>--ptt-type</b>=<b><i>TYPE</i></b></dt> 
<dd>Use <i>TYPE</i> of Push To Talk device.</dd>
<dd>Supported types are ‘RIG’ (CAT command), ‘DTR’, ‘RTS’, ‘PARALLEL’, ‘CM108’, ‘GPIO’, ‘GPION’, ‘NONE’, overriding PTT type defined in the rig's backend.</dd> 
 
<dd>Some side effects of this command are that when type is set to DTR, read PTT state comes from the <b>Hamlib</b> frontend, not read from the radio. When set to NONE, PTT state cannot be read or set even if rig backend supports reading/setting PTT status from the rig.</dd></dl>
<dl> 
<dt><b>-D</b>, <b>--dcd-type</b>=<b><i>TYPE</i></b></dt> 
<dd>Use <i>TYPE</i> of Data Carrier Detect device.</dd>
<dd>Supported types are ‘RIG’ (CAT command), ‘DSR’, ‘CTS’, ‘CD’, ‘PARALLEL’, ‘CM108’, ‘GPIO’, ‘GPION’, ‘NONE’.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--serial-speed</b>=<b><i>BAUD</i></b></dt> 
<dd>Set serial speed to <i>BAUD</i> rate.</dd>
<dd>Uses maximum serial speed from radio backend capabilities (set by <b>-m</b> above) as the default.</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--civaddr</b>=<b><i>ID</i></b></dt> 
<dd>Use <i>ID</i> as the CI–V address to communicate with the rig.</dd>
<dd>Only useful for Icom and some Ten–Tec rigs.</dd> 
 
<dd><b>Note</b>: The <i>id</i> is in decimal notation, unless prefixed by <i>0x</i>, in which case it is hexadecimal.</dd></dl>
<dl> 
<dt><b>-S</b>, <b>--separator</b>=<b><i>CHAR</i></b></dt> 
<dd>Use <i>CHAR</i> as separator instead of line feed.</dd>
<dd>The default is <i>\n</i>. Recommend using <i>$</i> or <i>@</i> as they work on both POSIX and MS Windows.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--show-conf</b></dt> 
<dd>List all config parameters for the radio defined with <b>-m</b> above. Will exit if no <b>-r</b> is given. <b>Note</b> the dummy device has no serial parameters.</dd> 
<dt><b>-C</b>, <b>--set-conf</b>=<b><i>PARM=val</i></b>[<b><i>,PARM=val</i></b>]</dt> 
<dd>Set configuration parameter(s). Some common ones are: <br/> <b>async</b>: <i>True</i> enables asynchronous data transfer for backends that support it. This allows use of transceive and spectrum data. <br/> <b>auto_power_on</b>: <i>True</i> enables compatible rigs to be powered up on open. <br/> <b>auto_power_off</b>: <i>True</i> enables compatible rigs to be powered down on close. <br/> <b>auto_disable_screensaver</b>: <i>True</i> enables compatible rigs to have their screen saver disabled on open. <br/> <b>dcd_type</b>: Data Carrier Detect (or squelch) interface type override. <br/> <b>dcd_pathname</b>: Path name to the device file of the Data Carrier Detect (or squelch). <br/> <b>disable_yaesu_bandselect</b>: <i>True</i> disables the automatic band select on band change for Yaesu rigs. <br/> <b>dtr_state</b>: <i>ON</i> turns on DTR, <i>OFF</i> turns it off, disabled when not set. <br/> <b>freq_skip</b>: !=<i>0</i> skips setting freq on TX_VFO when in RX and on RX_VFO when in TX—for use with gpredict and rigs that do not have TARGETABLE_VFO. <br/> <b>lo_freq</b>: Frequency to add to the VFO frequency for use with a transverter. <br/> <b>post_write_delay</b>: Delay in ms between each command sent out. <br/> <b>ptt_share</b>: <i>True</i> enables ptt port to be shared with other apps. <br/> <b>ptt_type</b>: Push–To–Talk interface type override. <br/> <b>ptt_pathname</b>: Path name to the device file of the Push–To–Talk. <br/> <b>ptt_bitnum</b>: Push–To–Talk GPIO bit number. <br/> <b>retry</b>: Max number of retries. <br/> <b>rts_state</b>: <i>ON</i> turns on DTR, <i>OFF</i> turns it off, disabled when not set. <br/> <b>twiddle_timeout</b>: For satellite ops when VFOB is twiddled will pause VFOB commands until timeout. <br/> <b>twiddle_rit</b>: Suppress get_freq on VFOB for RIT tuning satellites. <br/> <b>timeout</b>: Timeout in ms. <br/> <b>write_delay</b>: Delay in mS between each byte sent out. <br/> <b>tuner_control_pathname</b>: Path name to a script/program to control a tuner with 1 argument of <i>0</i>/<i>1</i> for Tuner <i>Off</i>/<i>On</i>.</dd>
<dd>Use the <b>-L</b> option above for a list of configuration parameters for a given model number.</dd></dl>
<dl> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all model numbers defined in <b>Hamlib</b> and exit.</dd>
<dd>The list is sorted by model number.</dd> 
 
<dd><b>Note</b>: The list can be scrolled back using <b>Shift-PageUp</b>/<b>Shift-PageDown</b>, or using the scrollbars of a terminal emulator in X/Wayland or the cmd window in MS Windows. The output can be piped to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1), e.g. “rigctltcp -l | more”.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--dump-caps</b></dt> 
<dd>Dump capabilities for the radio defined with <b>-m</b> above and exit.</dd> 
<dt><b>-o</b>, <b>--vfo</b></dt> 
<dd>Enable vfo mode.</dd>
<dd>An extra VFO argument will be required in front of each appropriate command (except <b>set_vfo</b>). Otherwise, ‘currVFO’ is used when this option is not set and an extra VFO argument is not used.</dd> 
 
<dd>See <b>chk_vfo</b> below.</dd></dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbose mode, cumulative (see <b>DIAGNOSTICS</b> below).</dd> 
<dt><b>-T</b>, <b>--listen-addr</b>=<b><i>IPADDR</i></b></dt> 
<dd>Use <i>IPADDR</i> as the listening IP address.</dd>
<dd>The default is ANY (0.0.0.0).</dd></dl>
<dl> 
<dt><b>-t</b>, <b>--port</b>=<b><i>NUM</i></b></dt> 
<dd>Use <i>NUM</i> as the TCP listening port.</dd>
<dd>The default is 4531.</dd></dl>
<dl> 
<dt><b>-M</b>, <b>--multicast-addr</b>=<b><i>ADDR</i></b></dt> 
<dd>Use <i>ADDR</i> as the multicast IP address.</dd>
<dd>The default is OFF (0.0.0.0).</dd> 
 
<dd>Recommended IPv4 setting is 224.0.1.1.</dd></dl>
<dl> 
<dt><b>-n</b>, <b>--multicast-port</b>=<b><i>PORT</i></b></dt> 
<dd>Use <i>number</i> as the TCP listening port.</dd>
<dd>The default is 4532.</dd></dl>
<dl> 
<dt><b>-W</b>, <b>--twiddle_timeout</b>=<b><i>SECONDS</i></b></dt> 
<dd>Enables timeout when VFO twiddling is detected. Some functions will be ignored.</dd>
<dd>Should only be needed when controlling software should be &quot;paused&quot; so you can move the VFO. Continuous movement extends the timeout.</dd></dl>
<dl> 
<dt><b>-w</b>, <b>--twiddle_rit</b>=<b><i>SECONDS</i></b></dt> 
<dd>Suppress VFOB <b>get_freq</b> so RIT can be twiddled.</dd> 
<dt><b>-x</b>, <b>--uplink</b>=<b><i>OPTION</i></b></dt> 
<dd><i>1</i>=Sub, <i>2</i>=Main.</dd>
<dd>For GPredict use this option to ignore <b>get_freq</b> for Sub or Main uplink VFO.</dd> 
 
<dd>Should allow downlink VFO movement without confusing GPredict or the uplink.</dd></dl>
<dl> 
<dt><b>-Z</b>, <b>--debug-time-stamps</b></dt> 
<dd>Enable time stamps for the debug messages.</dd>
<dd>Use only in combination with the <b>-v</b> option as it generates no output on its own.</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--password</b>=<b><i>PASSWORD</i></b></dt> 
<dd>Sets a password on <b>rigctltcp</b> which requires Hamlib to use <b>rig_set_password</b> and clients to use <i>PASSWORD</i> to access rigctltcp. A 32 character shared secret will be displayed to be used on the client side.</dd>
<dd><b>(NOT IMPLEMENTED)</b></dd></dl>
<dl> 
<dt><b>-R</b>, <b>--rigctltcp-idle</b></dt> 
<dd>Will make <b>rigctltcp</b> close the rig when no clients are connected. Normally remains connected to speed up connects.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of <b>rigctltcp</b> and exit.</dd>
</dl>
<p><b>Note</b>: Some options may not be implemented by a given backend and will return an error. This is most likely to occur with the <b>--set-conf</b> and <b>--show-conf</b> options.</p>
<p>Please note that the backend for the radio to be controlled, or the radio itself may not support some commands. In that case, the operation will fail with a <b>Hamlib</b> error code.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b>, <b>--verbose</b> option allows different levels of diagnostics to be output to <b>stderr</b> and correspond to -v for <b>BUG</b>, -vv for <b>ERR</b>, -vvv for <b>WARN</b>, -vvvv for <b>VERBOSE</b>, or -vvvvv for <b>TRACE</b>.</p>
<p>A given verbose level is useful for providing needed debugging information to the email address below. For example, TRACE output shows all of the values sent to and received from the radio which is very useful for radio backend library development and may be requested by the developers.</p> <h2>EXIT STATUS</h2>
<p><b>rigctltcp</b> exits with:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if all operations completed normally;</dd> 
<dt><b>1</b></dt> 
<dd>if there was an invalid command line option or argument;</dd> 
<dt><b>2</b></dt> 
<dd>if an error was returned by <b>Hamlib</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This is an example of a multicast packet as of 2023-10-20.</p>

<pre>{
  &quot;app&quot;: &quot;Hamlib&quot;,
  &quot;version&quot;: &quot;4.6~git 2023-10-20T16:52:59Z SHA=d87671&quot;,
  &quot;seq&quot;: 183,
  &quot;time&quot;: &quot;2023-10-20T20:13:53.139869-0000&quot;,
  &quot;crc&quot;: 0,
  &quot;rig&quot;: {
    &quot;id&quot;: &quot;FLRig:127.0.0.1:12345:30508&quot;,
    &quot;status&quot;: &quot;OK&quot;,
    &quot;errorMsg&quot;: &quot;&quot;,
    &quot;name&quot;: &quot;FLRig&quot;,
    &quot;split&quot;: false,
    &quot;splitVfo&quot;: &quot;VFOA&quot;,
    &quot;satMode&quot;: false,
    &quot;modelist&quot;: &quot;AM CW USB LSB FM CWR PKTLSB PKTUSB &quot;
  },
  &quot;vfos&quot;: [
    {
      &quot;name&quot;: &quot;VFOA&quot;,
      &quot;freq&quot;: 14074270,
      &quot;mode&quot;: &quot;PKTUSB&quot;,
      &quot;width&quot;: 3,
      &quot;ptt&quot;: false,
      &quot;rx&quot;: true,
      &quot;tx&quot;: true
    },
    {
      &quot;name&quot;: &quot;VFOB&quot;,
      &quot;freq&quot;: 14074500,
      &quot;mode&quot;: &quot;&quot;,
      &quot;width&quot;: 0,
      &quot;ptt&quot;: false,
      &quot;rx&quot;: false,
      &quot;tx&quot;: false
    }
  ],
  &quot;spectra&quot;: [
    {
      &quot;id&quot;: 0,
      &quot;name&quot;: &quot;?&quot;,
      &quot;type&quot;: &quot;FIXED&quot;,
      &quot;minLevel&quot;: 0,
      &quot;maxLevel&quot;: 0,
      &quot;minStrength&quot;: 0,
      &quot;maxStrength&quot;: 0,
      &quot;centerFreq&quot;: 0,
      &quot;span&quot;: 0,
      &quot;lowFreq&quot;: 0,
      &quot;highFreq&quot;: 0,
      &quot;length&quot;: 0,
      &quot;data&quot;: &quot;&quot;
    }
  ]
}
</pre> <h2>BUGS</h2>
<p>This woefully incomplete document.</p> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2011 Stephane Fillod <br/> Copyright © 2000-2026 the Hamlib Group (various contributors) <br/> Copyright © 2010-2026 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
