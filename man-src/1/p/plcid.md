---
title: "plcID(1)"
name: "plcid"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcid/"
description: "plcID – Echo Device Key"
---

<p>plcID – Echo Device Key</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcID [options] [device] [device] [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This program prints a single powerline device key or HFID on stdout. It can be used to dynamically define environment variables or insert command line arguments in scripts at runtime. It is intended to echo a specific key read from a single device but it can be used to echo a specific key type read from several devices by specifying either the Qualcomm Atheros Local Management Address or a broadcast address.</p>

<p>This program is, in some sense, the inverse of <b>modpib</b> but it reads the key and HFID directly from the powerline device instead of reading from a PIB file.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>A</b></dt> 
<dd>Prints the Ethernet address (MAC) for each specified device. This option and options -<b>D</b>, -<b>M</b>, -<b>N</b>, -<b>S</b> and -<b>U</b> are mutually exclusive.  </dd> 
<dt>-<b>c</b> <i>c</i></dt> 
<dd>When used with more than a single device, then the given character is used to separate the individual output strings. By default, a newline is used.  </dd> 
<dt>-<b>D</b></dt> 
<dd>Prints the Device Access Key (DAK) for each specified device. This option and options -<b>A</b>, -<b>M</b>, -<b>N</b>, -<b>S</b> and -<b>U</b> are mutually exclusive.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i</b> <i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>n</b></dt> 
<dd>Append a newline to the end of each key. Newlines are omitted by default so that program output can be used as the raw input to another program. If you want the newline then you must request it with this option.  </dd> 
<dt>-<b>M</b></dt> 
<dd>Prints the Network Membership Key (NMK) for each specified device. This option and options -<b>A</b>, -<b>D</b>, -<b>N</b>, -<b>S</b> and -<b>U</b> are mutually exclusive.  </dd> 
<dt>-<b>N</b></dt> 
<dd>Prints the network HFID string for each specified device. This option and options -<b>A</b>, -<b>D</b>, -<b>M</b>, -<b>S</b> and -<b>U</b> are mutually exclusive.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>S</b></dt> 
<dd>Prints the manufacturer HFID string for each specified device. This option and options -<b>A</b>, -<b>D</b>, -<b>M</b>, -<b>N</b> and -<b>U</b> are mutually exclusive.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>U</b></dt> 
<dd>Prints the user HFID string for each specified device. This option and options -<b>A</b>, -<b>D</b>, -<b>M</b>, -<b>N</b> and -<b>S</b> are mutually exclusive.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Cause the program to exit on the first error instead of continuing with remaining iterations, operations or devices. Normally, the program reports errors and moves on to the next operation, iteration or device depending on the command line.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. See <b>DEVICES</b> for information about symbolic device addresses.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline devices use Ethernet Media Access Control (MAC) addresses. A MAC address is a 48-bit value entered as 12 hexadecimal digits in upper, lower or mixed character case. Octets may be separated with colons for clarity. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>The following MAC addresses are special and may be entered by name instead of number.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Same as &quot;broadcast&quot;.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign recognize messages sent to this address. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices recognize this address but remote and foreign devices do not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example prints the <b>DAK</b> of the local device on stdout. The local device is interrogated because no MAC address was specified. The default interface, <b>eth1</b> on Linux and <b>2</b> on Windows, is used unless environment variable <b>PLC</b> is defined. The DAK is always printed by default. Depending on your system, you may want to use option -<b>n</b> when using this program interactively.</p>

<p> <br/> # plcID <br/> 00:11:22:33:44:55:66:77:88:99:AA:DD:CC:DD:EE:FF</p>

<p>The following example prints the <b>NMK</b> of device <b>00:B0:52:DA:DA:57</b> connected to interface <b>eth2</b> on a Linux system. Several devices could be specified but that is not a common request.</p>

<p> <br/> # DAK -Mi eth2 00:B0:52:DA:DA:57 <br/> F4:23:71:4A:51:39:C2:2D:E5:EA:87:43:99:A1:37:81</p>

<p>The following example dynamically inserts the DAK and NMK of the previous device on the command line of another program. In this example, we want to insert the DAK and NMK into PIB file <b>abc.pib</b> using program <b>modpib</b>. See the <b>modpib</b> man page for an explanation of command line syntax. See the GNU bash manuals for an explanation of why this works.</p>

<p> <br/> # modpib abc.pib -D $(plcID -Di eth2 00:B0:52:DA:DA:57) -N $(plcID -Mi eth2 00:B0:52:DA:DA:57)</p>

<p>The following example is an alternate way of accomplishing the same thing using shell script variables. This method may be easier to read and maintain. Notice that we 'squished' all the options together for brevity.</p>

<p> <br/> # PLC=00:B0:52:DA:DA:57 <br/> # DAK=$(plcID -Dieth2 ${PLC}) <br/> # NMK=$(plcID -Mieth2 ${PLC}) <br/> # modpib abc.pib -D ${DAK} -N ${NMK}</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>plcboot</b>(<b>1</b>), <b>plcinit</b>(<b>1</b>), <b>plctool</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
