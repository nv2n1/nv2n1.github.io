---
title: "int6kuart(1)"
name: "int6kuart"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6kuart/"
description: "int6kuart – Qualcomm Atheros Serial Line Device Manager"
---

<p>int6kuart – Qualcomm Atheros Serial Line Device Manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6kuart [options] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Perform powerline device management operations over serial line interface.</p>

<p>Serial line commands are 7-bit ASCII character strings sent to the local powerline device over the host serial port. They can be sent using any terminal emulator but this program will, in many cases, reduce typing and simplify scripting. It is especially useful for downloading device parameters and uploading device parameters or firmware because those operations involve large volumes of data. Also, this program permits decimal integer arguments in many cases where the serial line commands require hexadecimal integer values. See the <b>COMMANDS</b> section (below) for a list of supported serial line commands.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>COMMENTS</h2>
<p>This program does not configure or reconfigure host serial port settings by default because most operating systems have their own serial port configuration utility. Be sure to configure host serial port settings before using this program because other programs may change them before or after use. Atheros factory default settings for UART-enabled powerline devices are <b>115200</b> baud, <b>8</b> data bits, <b>1</b> stop bit, <b>no</b> parity and <b>no</b> flow control. See option <b>-b</b> for a quick way to match host serial port settings the Qualcomm Atheros default settings.</p>

<p>On Windows, use the DOS <b>mode</b> command. The general form of this command is <b>mode</b>,<i>baud</i>,<i>parity</i>,<i>databits</i>,<i>stopbits</i>. The following example will set a Windows host to the default serial settings used by Atheros powerline devices.</p>

<p> <br/> # mode com3:115200,n,8,1</p>

<p>On Linux, use the <b>stty</b> utility to inspect and set serial port parameters. The following Linux command will configure serial device <b>/dev/ttyS0</b> speed to <b>115200</b> baud with <b>8</b> data bits, <b>1</b> stop bit, <b>no</b> parity bit and <b>no</b> flow control. Consult the <b>stty</b> man page for an explanation of these and other options.</p>

<p> <br/> # stty -F /dev/ttyS0 115200 cs8 cstopb -parenb -ixon</p>

<p>On Linux, you can also use the <b>minicom</b> terminal emulator to communicate using the underlying serial line commands described in the <b>COMMANDS</b> section. The minicom program reads default settings from configuration file <b>/etc/minicom/minirc.dfl</b> if present on startup. A basic configuration file looks like this:</p>

<p> <br/> pu port /dev/ttyUSB0 <br/> pu baudrate 115200 <br/> pu bits 8 <br/> pu parity N <br/> pu stopbits 1 <br/> pu rtscts No</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>b</b></dt> 
<dd>Set host serial port to the default settings mentioned above. The original host serial port settings are not restored when the program terminates. You must restore them manually or by other means. Changing host serial port settings will break serial communications with the local powerline device if the device is not using the same settings.  </dd> 
<dt>-<b>c </b><i>command</i></dt> 
<dd>Send a custom serial line command to the local powerline device over the host serial interface. Argument <i>command</i> is sent as specified but will be terminated with a carriage return. The command must be enclosed in quotes if it contains spaces or special characters. This option can be used to send serial line commands that are not supported by this program.  </dd> 
<dt>-<b>C </b><i>module</i></dt> 
<dd>Commit downloaded parameters and/or firmware to NVM using the <b>ATWNV</b> serial line command. Argument <i>module</i> is one hexadecimal octet. The low-order nibble contains the module number. The high-order nibble contains optional control bits. Acceptable <i>module</i> values are <b>0x01</b>=Firmware, <b>0x02</b>=Parameters, <b>0x10</b>=Force Flash and <b>0x20</b>=Do Not Reboot. The default value is 0x00 which has no effect. The <b>0x</b> prefix is optional.  </dd> 
<dt>-<b>d</b></dt> 
<dd>Read and display the destination device address using the <b>ATDST</b> serial line command. This option is similar to option <b>-D</b> but substitutes <b>?</b> for the device address.  </dd> 
<dt>-<b>D </b><i>address</i></dt> 
<dd>Set the destination device address for <b>Transparent Mode</b> using the <b>ATDST</b> serial line command. This address will supercede the default destination device address, stored in the PIB, until the device is reset. Multicast address values are not permitted by the device. Argument <i>address</i> is six hexadecimal octets optionally separated by colons.  </dd> 
<dt>-<b>F </b><i>filename</i></dt> 
<dd>Read the named frame description file and send it over powerline as an Atheros vendor-specific management message using the <b>ATM</b> serial line command. Unlike program <b>efsu</b>, only the first file frame is sent. Any subsequent frames defined in the file are ignored.  </dd> 
<dt>-<b>H</b></dt> 
<dd>Exit <b>Command Mode</b> and enter <b>High Speed Command Mode</b> using the <b>ATHSC</b> serial line command.  </dd> 
<dt>-<b>i</b></dt> 
<dd>Get and display network information using the <b>ATNI</b> serial line command. The information includes the TEI, MAC address, receive rate and transmit rate for each remote device on the network.  </dd> 
<dt>-<b>I</b></dt> 
<dd>Get and display the PIB version and device MAC address using the <b>ATRPM</b> serial line command.  </dd> 
<dt>-<b>m</b></dt> 
<dd>Read and display the <b>Network Membership Key</b> of the local powerline device using the <b>ATSK</b> serial line command. This option is similar to option <b>-M</b> but substitutes <b>?</b> for the membership key.  </dd> 
<dt>-<b>M </b><i>key</i></dt> 
<dd>Set the <b>Network Membership Key</b> of the local powerline device using the <b>ATSK</b> serial line command. The <i>key</i> consists of 16 hexadecimal octets optionally separated by colons.  </dd> 
<dt>-<b>N </b><i>filename</i></dt> 
<dd>Open the named firmware file on the local host and write it to the local device using multiple <b>ATWPF</b> serial line commands. There is no default filename or extension. The file is assumed to contain a valid firmware image.  </dd> 
<dt>-<b>O</b></dt> 
<dd>Exit <b>Command Mode</b> and enter <b>Transparent Mode</b> using the <b>ATO</b> serial line command. Subsequent serial data will be transmitted over the powerline to the destination device address as raw data. Use option <b>-d</b> to set the destination device address.  </dd> 
<dt>-<b>p </b><i>filename</i></dt> 
<dd>Read the parameter block from the local powerline device and write it to the named file on the local host using multiple <b>ATRP</b> serial line commands. Required <i>length</i> and <i>offset</i> values are automatically computed for each serial line command sent. There is no default filename or extention.  </dd> 
<dt>-<b>P </b><i>filename</i></dt> 
<dd>Open the parameter file on the local host and write it to the local powerline device using multiple <b>ATWPF</b> serial line commands. Required <i>length</i> and <i>offset</i> values are automatically computed for each serial line command sent. There is no default filename or extention. The named file is assumed to contain a valid parameter block.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppress progress and error information on stderr.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Read and display the local powerline device hardware identifier and firmware version string using the <b>ATRV</b> serial line command.  </dd> 
<dt>-<b>R</b></dt> 
<dd>Reset the local device using the <b>ATZ</b> serial line command  </dd> 
<dt>-<b>s </b><i>tty</i></dt> 
<dd>Communicate with the local powerline device over the named serial interface on the local host. The program default is &quot;/dev/ttyUSB0&quot; for Linux and &quot;com1:&quot; for Windows. The program default is replaced if environment variable <b>PLCUART</b> is defined. This option over-rides those default settings.  </dd> 
<dt>-<b>S</b></dt> 
<dd>Place the local power line device in <b>Power Save Mode</b> using the <b>ATPS</b> serial line command.  </dd> 
<dt>-<b>t</b></dt> 
<dd>Test device using the <b>AT</b> serial line command. The device will respond with &quot;OK&quot; when in <b>Command Mode</b>.  </dd> 
<dt>-<b>T</b></dt> 
<dd>Restore factory defaults on the local power line device using the <b>ATFD</b> serial line command. Among other things, this will restore the destination device address stored in the factory PIB. Any destination device address previously set using option -d will be lost.  </dd> 
<dt>-<b>u</b></dt> 
<dd>Force default host port settings to match the default setting for UART-enabled Atheros powerline devices. The setting are <b>115200</b> baud, <b>8</b> data bits, <b>no</b> parity bits and <b>1</b> stop bit. These settings will remain active when the program terminates and will not change unless changed by some other means, perhaps by another application. This option is an easy means of establishg an initial serial connection with a powerline device, unless it's settings have been changed.</dd> 
<dt>-<b>v</b></dt> 
<dd>Display actual serial line commands and responses on stdout.</dd> 
<dt>-<b>w</b></dt> 
<dd>Place the local powerline device in <b>Command Mode</b> using the <b>+++</b> serial line command. The device will remain in command mode until it is reset or forced into <b>Transparaent Mode</b> or <b>High Speed Command Mode</b>.</dd> 
<dt>-<b>W </b><i>timeout</i></dt> 
<dd>Set the <b>Transparent Mode</b> aggregation <i>timeout</i> using the <b>ATTO</b> serial line command. The <i>timeout</i> is expressed in decimal milliseconds. Valid values are <b>1</b> through <b>2000</b>.</dd> 
<dt>-<b>z</b></dt> 
<dd>Get the <b>Transparent Mode</b> buffer size using the <b>ATBSZ</b> serial line command. This option is similar to option <b>-B</b> but substitutes <b>?</b> for the buffer size.</dd> 
<dt>-<b>Z </b><i>size</i></dt> 
<dd>Set the <b>Transparent Mode</b> buffer size using the <b>ATBSZ</b> serial line command. The <i>size</i> in bytes is specified in decimal here and converted to hexadecimal for transmission. Valid values range from <b>46</b> to <b>1500</b>. The default is <b>500</b> bytes.</dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.</dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p> <h2>COMMANDS</h2>
<p>This section lists serial line commands recognized by local powerline devices when in <b>Command Mode</b>. Commands can be issued interactively using a terminal emulator, like <b>minicom</b> on Linux or <b>HyperTerminal</b> on Windows or stored as text and copied to the serial port using system utilities, like <b>cat</b> on Linux or <b>type</b> on Windows. This program merely converts the command line options and arguments described above into one or more of the serial line commands shown below.</p>
<dl> 
<dt><b>+++</b></dt> 
<dd>Exit <b>Transparent Mode</b> and enter <b>Command Mode</b>. See option <b>-w</b> above.</dd> 
<dt><b>AT</b></dt> 
<dd>Test for <b>Command Mode</b> by doing nothing, successfully. See option <b>-t</b> above.</dd> 
<dt><b>ATBR</b><i>mode</i><b>,</b><i>baudrate</i><b>,</b><i>databits</i><b>,</b><i>parity</i><b>,</b><i>stopbits</i><b>,</b><i>flowctrl</i></dt> 
<dd>Set serial line parameters on the local powerline device. Beware that this will break the existing serial connection when the new parameters differ from those of the local host.</dd> 
<dt><b>ATBSZ</b><i>?</i></dt> 
<dd>Get <b>Transparent Mode</b> buffer size. See option <b>-z</b> above.</dd> 
<dt><b>ATBSZ</b><i>size</i></dt> 
<dd>Set <b>Transparent Mode</b> buffer size. See option <b>-Z</b> above.</dd> 
<dt><b>ATDST</b><i>?</i></dt> 
<dd>Get <b>Transparent Mode</b> destination device address. See option <b>-d</b> above.</dd> 
<dt><b>ATDST</b><i>address</i></dt> 
<dd>Set <b>Transparent Mode</b> destination device address. See option <b>-D</b> above.</dd> 
<dt><b>ATFD</b></dt> 
<dd>Reset local device to factory defaults. See option <b>-T</b> above.</dd> 
<dt><b>ATHSC</b></dt> 
<dd>Exit Command Mode and enter <b>High Speed Command Mode</b>. Once the <b>OK</b> response is received, the local host should send commands to the device at successively higher speeds until a valid response is received.</dd> 
<dt><b>ATM</b><i>message</i></dt> 
<dd>Send an Atheros vendor-specific management message over powerline. The message is expressed as a series of hexadecimal digits.</dd> 
<dt><b>ATNI</b><i>?</i></dt> 
<dd>Read nework information and store the information internally. Return the number of associated stations and information about the first associated station. The information includes the peer station device address, TX rate and RX rate.</dd> 
<dt><b>ATNI</b><i>station</i></dt> 
<dd>Extract and display previously stored network information for a specific peer <i>station</i>. The information returned is that previosly stored using a <b>ATNI</b> serial line command query.</dd> 
<dt><b>ATO</b></dt> 
<dd>Exit <b>Command Mode</b> and enter <b>Transparent Mode</b>. Successful switch requires a valid destination MAC address, buffer size and aggregation timeout value. Use serial line commands <b>ATDST</b> and <b>ATBSZ</b> to get and/or set the first two values. Use serial line command <b>ATTO</b> to set the timeout value.</dd> 
<dt><b>ATPS</b><i>time</i></dt> 
<dd>Place the device in Power Save Mode for a specified <i>time</i> in seconds. Valid values are <b>1</b> to <b>384</b> seconds. The default time is <b>A</b> seconds.</dd> 
<dt><b>ATRP</b><i>length</i><b>,</b><i>offset</i></dt> 
<dd>Read and display a parameter block segment where <i>length</i> is the number of bytes read and <i>offset</i> is the relative position, in bytes, from the start of the parameter block. Valid <b>length</b> values are <b>0</b> through <b>400</b> hexadecimal. See option <b>-p</b> above to read and save an entire parameter block.</dd> 
<dt><b>ATRPM</b></dt> 
<dd>Get PIB version and device MAC address.</dd> 
<dt><b>ATRV</b></dt> 
<dd>Get hardware and firmware revision. See option <b>-r</b> above.</dd> 
<dt><b>ATSK</b><i>?</i></dt> 
<dd>Get device Network Membership Key. See option <b>-m</b> above.</dd> 
<dt><b>ATSK</b><i>key</i></dt> 
<dd>Set device Network Membership Key. See option <b>-M</b> above.</dd> 
<dt><b>ATTO</b><i>?</i></dt> 
<dd>Get the <b>Transparent Mode</b> aggregation <i>timeout</i> in milliseconds.</dd> 
<dt><b>ATTO</b><i>timeout</i></dt> 
<dd>Set the <b>Transparent Mode</b> aggregation <i>timeout</i> in milliseconds. See option <b>-W</b> above.</dd> 
<dt><b>ATWNV</b><i>module</i></dt> 
<dd>Update NVM with PIB and/or Firmware module. See option <b>-C</b> above.</dd> 
<dt><b>ATWPF</b><i>module</i><b>,</b><i>length</i><b>,</b><i>offset</i><b>,</b><i>checksum</i><b>,</b><i>data</i></dt> 
<dd>Write a parameter block or firmware segment to the local powerline device where <i>module</i> is the module identifier, <i>length</i> is the number of bytes to write, <i>offset</i> is the relative position from the start of the module, <i>checksum</i> is the 1's complement of the data and <i>data</i> is the data to be written. Valid module identifiers are <b>1</b>=<b>FW</b> and <b>2</b>=<b>PIB</b>. Valid <i>length</i> values are <b>0</b> up to <b>400</b> hexadecimal. See options <b>-N</b> and <b>-P</b> above to write an entire parameter block or firmware images.  </dd> 
<dt><b>ATZ</b></dt> 
<dd>Reset device. See option <b>-R</b> above.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros serial line commands are proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify command line syntax or command functionality in future firmware releases without any obligation to notify or compensate product or program users.</p>
 <h2>EXAMPLES</h2>
<p>The following example places the device in <b>Command Mode</b> (wakeup). Serial line commands are ignored unless the device is in this mode so this is often the first command issued.</p>

<p> <br/> # int6kuart -w</p>

<p>The next example sets the destination device address on the local powerline device to <b>00B052BABE12</b>. The destination device can be any remote powerline device on the same logical network as the local device.</p>

<p> <br/> # int6kuart -D 00:B0:52:BA:BE:12</p>

<p>The next example places the device in <b>Transparent Mode</b> where serial line output is sent over powerline to the destination powerline device and forwarded the remote host connected to it.</p>

<p> <br/> # int6kuart -O</p>

<p>The next example sends the serial line command &quot;ATSK?&quot; to the local powerline device.</p>

<p> <br/> # int6kuart -c &quot;ATSK?&quot;</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kbaud</b>(<b>1</b>), <b>ttysig</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
