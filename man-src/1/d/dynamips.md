---
title: "dynamips(1)"
name: "dynamips"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dynamips/"
description: "dynamips – Cisco router simulator"
---

<p>dynamips – Cisco router simulator</p> <h2>SYNOPSIS</h2>
<pre><code>dynamips [options] ios_image</code></pre><h2>DESCRIPTION</h2>
<p>Emulates Cisco routers on a traditional PC. You can use <b>dynamips</b> to create labs. It uses real Cisco IOS Images, which are not included in this package. Of course, this emulator cannot replace a real router. It is simply a complementary tool to real labs for administrators of Cisco networks or people wanting to pass their CCNA/CCNP/CCIE exams. <br/> The emulator currently supports Cisco 7200, Cisco 3745, Cisco 3725, Cisco 3600, Cisco 2691, Cisco 2600, and Cisco 1700 series. <br/> By default, a Cisco 7206VXR with NPE-200 (256 Mb of DRAM) is emulated. <br/> To emulate another platform, like the Cisco 3600 series, use the &quot;-P&quot; command line option. You can change the chassis type with &quot;-t&quot;. Don't forget to set it depending on your IOS image, a c3660 image will not run on c3640 hardware and vice-versa.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-H &lt;tcp_port&gt;</b></dt> 
<dd>Enable hypervisor mode. <br/> The hypervisor mode of dynamips allows you to run simultaneously many virtual router instances, and to simulate ATM, Ethernet or Frame‐Relay networks. <br/> You can connect directly to the TCP control port with telnet, or use <b>dynagen</b>(1), <b>dynagui</b>(1) that will pass commands transparently. The second method is highly recommended.</dd> 
<dt><b>-l &lt;log_file&gt;</b></dt> 
<dd>Set logging file (default is dynamips_log.txt)</dd> 
<dt><b>-j</b></dt> 
<dd>Disable the JIT compiler, very slow</dd> 
<dt><b>--exec-area &lt;size&gt;</b></dt> 
<dd>Set the exec area size (default: 64 Mb) <br/> The exec area is a pool of host memory used to store pages translated by the JIT (they contain the native code corresponding to MIPS code pages).  </dd> 
<dt><b>--idle-pc &lt;pc&gt;</b></dt> 
<dd>Set the idle PC (default: disabled) <br/> The &quot;idle PC&quot; feature allows you to run a router instance without having a 100% CPU load. This implies that you can run a larger number of instances per real machine. <br/> To determine the &quot;idle PC&quot;, start normally the emulator with your Cisco IOS image, and a totally IOS empty configuration (although not mandatory, this will give better results). When the image is fully booted, wait for the &quot;Press RETURN to get started!&quot; message prompt, but do not press Enter key. Wait about 5 seconds, then press &quot;Ctrl‐] + i&quot;. Some statistics will be gathered during 10 seconds. At the end, the emulator will display a list of possible values to pass to the &quot;--idle-pc&quot; option. You may have to try some values before finding the good one. To check if the idle PC value is good, just boot the Cisco IOS image, and check your CPU load when the console prompt is available. If it is low, you have found a good value, keep it preciously. <br/> Important remarks: <br/> * An &quot;idle PC&quot; value is *specific* to a Cisco IOS image. You cannot boot a different IOS image without proceeding as described above. <br/> * Do not run the process while having the &quot;autoconfiguration&quot; prompt.  </dd> 
<dt><b>--timer-itv &lt;val&gt;</b></dt> 
<dd>Timer IRQ interval check (default: 1000)</dd> 
<dt><b>-i &lt;instance&gt;</b></dt> 
<dd>Set instance ID</dd> 
<dt><b>-r &lt;ram_size&gt;</b></dt> 
<dd>Set the virtual RAM size (default: 256 Mb)</dd> 
<dt><b>-o &lt;rom_size&gt;</b></dt> 
<dd>Set the virtual ROM size (default: 4 Mb)</dd> 
<dt><b>-n &lt;nvram_size&gt;</b></dt> 
<dd>Set the NVRAM size (default: 128 Kb)</dd> 
<dt><b>-c &lt;conf_reg&gt;</b></dt> 
<dd>Set the configuration register (default: 0x2102)</dd> 
<dt><b>-m &lt;mac_addr&gt;</b></dt> 
<dd>Set the MAC address of the chassis (default: automatically generated)</dd> 
<dt><b>-C, --startup-config &lt;file&gt;</b></dt> 
<dd>Import IOS configuration file into NVRAM</dd> 
<dt><b>--private-config &lt;file&gt;</b></dt> 
<dd>Import IOS configuration file into NVRAM</dd> 
<dt><b>-X</b></dt> 
<dd>Do not use a file to simulate RAM (faster)</dd> 
<dt><b>-R &lt;rom_file&gt;</b></dt> 
<dd>Load an alternate ROM (default: embedded)</dd> 
<dt><b>-k &lt;clock_div&gt;</b></dt> 
<dd>Set the clock divisor (default: 4) <br/> Specify the clock divider (integer) based on the host clock. Alter the value to match the CISCO clock with the real time. The command &quot;show clock&quot; at the IOS' CLI will help you set this value.  </dd> 
<dt><b>-T &lt;port&gt;</b></dt> 
<dd>Console is on TCP &lt;port&gt;</dd> 
<dt><b>-U &lt;si_desc&gt;</b></dt> 
<dd>Console in on serial interface &lt;si_desc&gt; (default is on the terminal)</dd> 
<dt><b>-A &lt;port&gt;</b></dt> 
<dd>AUX is on TCP &lt;port&gt;</dd> 
<dt><b>-B &lt;si_desc&gt;</b></dt> 
<dd>AUX is on serial interface &lt;si_desc&gt; (default is no AUX port)</dd> 
<dt><b>--disk0 &lt;size&gt;</b></dt> 
<dd>Set PCMCIA ATA disk0: size (default: 64 Mb)</dd> 
<dt><b>--disk1 &lt;size&gt;</b></dt> 
<dd>Set PCMCIA ATA disk1: size (default: 0 Mb)</dd> 
<dt><b>-a &lt;cfg_file&gt;</b></dt> 
<dd>Virtual ATM switch configuration file.</dd> 
<dt><b>-f &lt;cfg_file&gt;</b></dt> 
<dd>Virtual Frame‐Relay switch configuration file.</dd> 
<dt><b>-E &lt;cfg_file&gt;</b></dt> 
<dd>Virtual Ethernet switch configuration file.</dd> 
<dt><b>-e</b></dt> 
<dd>Show network device list of the host machine.  </dd>
</dl> <h2>OPTIONS specific to the Cisco 7200 series</h2>
<dl> 
<dt><b>-t &lt;npe_type&gt;</b></dt> 
<dd>Select NPE type (default: &quot;npe‐200&quot;)</dd> 
<dt><b>-M &lt;midplane&gt;</b></dt> 
<dd>Select Midplane (&quot;std&quot; or &quot;vxr&quot;)</dd> 
<dt><b>-p &lt;pa_desc&gt;</b></dt> 
<dd>Define a Port Adapter</dd> 
<dt><b>-s &lt;pa_nio&gt;</b></dt> 
<dd>Bind a Network IO interface to a Port Adapter  </dd>
</dl> <h2>OPTIONS specific to the Cisco 3600 series</h2>
<dl> 
<dt><b>-t &lt;chassis_type&gt;</b></dt> 
<dd>Select Chassis type (default: &quot;3640&quot;)</dd> 
<dt><b>-p &lt;nm_desc&gt;</b></dt> 
<dd>Define a Network Module</dd> 
<dt><b>-s &lt;nm_nio&gt;</b></dt> 
<dd>Bind a Network IO interface to a Network Module  </dd>
</dl> <h2>Cisco 7200 Port Adapter Description &lt;pa_desc&gt;</h2>
<dl> 
<dt><b>Format</b></dt> 
<dd>slot:pa_driver</dd> 
<dt><b>slot</b></dt> 
<dd>the number of the physical slot (starts from 0)</dd> 
<dt><b>pa_driver</b></dt> 
<dd>the name of a Port Adapter driver in:</dd>
</dl> <dl> 
<dt>C7200‐IO‐FE</dt> 
<dd>(FastEthernet, slot 0 only)</dd> 
<dt>PA‐FE‐TX</dt> 
<dd>(FastEthernet, slots 1 to 6)</dd> 
<dt>PA‐4E</dt> 
<dd>(Ethernet, 4 ports)</dd> 
<dt>PA‐8E</dt> 
<dd>(Ethernet, 8 ports)</dd> 
<dt>PA‐4T+</dt> 
<dd>(Serial, 4 ports)</dd> 
<dt>PA‐8T</dt> 
<dd>(Serial, 8 ports)</dd> 
<dt>PA‐A1</dt> 
<dd>(ATM)</dd>
</dl> <h2>Cisco 3600 Network Module Description &lt;nm_desc&gt;</h2>
<dl> 
<dt><b>Format</b></dt> 
<dd>slot:nm_driver</dd> 
<dt><b>slot</b></dt> 
<dd>the number of the physical slot (starts from 0)</dd> 
<dt><b>nm_driver</b></dt> 
<dd>the name of a Network Module driver in:</dd>
</dl> <dl> 
<dt>NM‐1E</dt> 
<dd>(Ethernet, 1 port)</dd> 
<dt>NM‐4E</dt> 
<dd>(Ethernet, 4 ports)</dd> 
<dt>NM‐1FE‐TX</dt> 
<dd>(FastEthernet, 1 port)</dd> 
<dt>NM‐4T</dt> 
<dd>(Serial, 4 ports)</dd> 
<dt>Leopard‐2FE</dt> 
<dd>(Cisco 3660 FastEthernet in slot 0, automatically used)</dd>
</dl> <h2>NIO binding to Port Adapter &lt;pa_nio&gt; and Network Modules &lt;nm_nio&gt; :</h2>
<dl> 
<dt><b>Format</b></dt> 
<dd>slot:port:netio_type[:netio_parameters]</dd> 
<dt><b>slot</b></dt> 
<dd>the number of the physical slot (starts from 0)</dd> 
<dt><b>port</b></dt> 
<dd>the port in the specified slot (starts from 0)</dd> 
<dt><b>netio_type</b></dt> 
<dd>host interface for communication</dd>
</dl> <dl> 
<dt>unix:&lt;local_sock&gt;:&lt;remote_sock&gt;</dt> 
<dd>Use unix sockets for local communication. &lt;local_sock&gt; is created and represents the local NIC. &lt;remote_sock&gt; is the file used by the other interface. (ex. &quot;/tmp/local:/tmp/remote&quot;)</dd> 
<dt>vde:&lt;control_sock&gt;:&lt;local_sock&gt;</dt> 
<dd>For use with UML (User‐Mode‐Linux) or VDE switches. VDE stands for &quot;Virtual Distributed Ethernet&quot;. Please refer to : http://sourceforge.net/projects/vde/</dd> 
<dt>tap:&lt;tap_name&gt;</dt> 
<dd>Use a virtual ethernet device for communication. &lt;tap_name&gt; is the name of the tap device (ex. &quot;tap0&quot;)</dd> 
<dt>gen_eth:&lt;dev_name&gt;</dt> 
<dd>Use a real ethernet device for communication, using libpcap 0.9 or WinPcap. Works on Windows and Unix systems. <br/> &lt;dev_name&gt; is the name of the Ethernet device (ex. &quot;eth0&quot;) <br/> The device list can be found using the &quot;-e&quot; option.</dd> 
<dt>linux_eth:&lt;dev_name&gt;</dt> 
<dd>Use a real ethernet device for communication (Linux specific). &lt;dev_name&gt; is the name of the Ethernet device (ex. &quot;eth0&quot;)</dd> 
<dt>udp:&lt;local_port&gt;:&lt;remote_host&gt;:&lt;remote_port&gt;</dt> 
<dd>Use an UDP socket for connection between remote instances. &lt;local_port&gt; is the port we listen to. &lt;remote_host&gt; is the host listening the port you want to connect to. &lt;remote_port&gt; is the port you want to connect to. (ex. &quot;1000:somehost:2000&quot; and &quot;2000:otherhost:1000&quot; on the other side)</dd> 
<dt>tcp_cli:&lt;host&gt;:&lt;port&gt;</dt> 
<dd>Client side of a tcp connection. &lt;host&gt; is the ip address of the server. &lt;port&gt; is the port to connect to.</dd> 
<dt>tcp_ser:&lt;port&gt;</dt> 
<dd>Server side of a tcp connection. &lt;port&gt; is the port to listen to.</dd> 
<dt>null</dt> 
<dd>Dummy netio (used for testing/debugging), no parameters needed.</dd>
</dl> <h2>VTTY binding to real serial port device &lt;si_desc&gt;</h2>
<dl> 
<dt><b>Format</b></dt> 
<dd>&lt;device&gt;{:baudrate{:databits{:parity{:stopbits{:hwflow}}}}}}</dd>
</dl> <dl> 
<dt>device</dt> 
<dd>character device name, e.g. /dev/ttyS0</dd> 
<dt>baudrate</dt> 
<dd>baudrate</dd> 
<dt>databits</dt> 
<dd>number of databits</dd> 
<dt>parity</dt> 
<dd>data parity: N=none, O=odd, E=even</dd> 
<dt>stopbits</dt> 
<dd>number of stop bits</dd> 
<dt>hwflow</dt> 
<dd>hardware flow control (0=disable, 1=enable) <br/> Note that the device field is mandatory, however other fields are optional. (dynamips will default to 9600, 8, N, 1, no hardware flow control) <br/> Note that access to the escape commands (described below) through a serial port are deliberately prevented, as the escape commands interfere with serial encapsulation protocols.  </dd>
</dl> <h2>Escape commands</h2>
<p>You can press ^] (Ctrl + ]) at any time, followed by one of these characters:</p>
<dl> 
<dt><b>o</b></dt> 
<dd>Show the VM object list</dd> 
<dt><b>d</b></dt> 
<dd>Show the device list</dd> 
<dt><b>r</b></dt> 
<dd>Dump MIPS CPU registers</dd> 
<dt><b>t</b></dt> 
<dd>Dump MIPS TLB entries</dd> 
<dt><b>m</b></dt> 
<dd>Dump the latest memory accesses</dd> 
<dt><b>s</b></dt> 
<dd>Suspend CPU emulation</dd> 
<dt><b>u</b></dt> 
<dd>Resume CPU emulation</dd> 
<dt><b>q</b></dt> 
<dd>Quit the emulator</dd> 
<dt><b>b</b></dt> 
<dd>Dump the instruction block tree</dd> 
<dt><b>h</b></dt> 
<dd>JIT hash table statistics</dd> 
<dt><b>l</b></dt> 
<dd>MTS64 cache statistics</dd> 
<dt><b>c</b></dt> 
<dd>Write IOS configuration to disk (ios_cfg.txt)</dd> 
<dt><b>j</b></dt> 
<dd>Non‐JIT mode statistics</dd> 
<dt><b>x</b></dt> 
<dd>Experimentations (can crash the box!)</dd> 
<dt><b>^]</b></dt> 
<dd>Send ^] <br/> If you press an unrecognized key, help will be shown. Note: on Windows, it may be the &quot;Ctrl + $&quot; sequence.</dd>
</dl> <h2>Virtual Bridge</h2>
<p>The virtual bridge is used to emulate a shared network between emulator instances. Any emulator instance can act as a virtual bridge. <br/> The configuration file (specified by the &quot;-b&quot; option) contains a list of NetIO descriptors, with the following syntax:</p>
<dl> 
<dt><b>interface_name:netio_type[:netio_parameters]</b></dt> 
 
<dt>Example:</dt> 
<dd> <pre># Connection to instance &quot;I0&quot;
I0:udp:10000:127.0.0.1:10001
# Connection to instance &quot;I1&quot;
I1:udp:10002:127.0.0.1:10003
# Connection to instance &quot;I2&quot;
I2:udp:10004:127.0.0.1:10005</pre> </dd>
</dl>
<p>The &quot;I0&quot; instance would be launched with the following parameters:</p>
<dl> 
<dt>dynamips ios.bin -p 1:PA-FE-TX -s 1:0:udp:10001:127.0.0.1:10000</dt> 

</dl> <h2>Virtual Ethernet switch</h2>
<p>The virtual ethernet switch is used to emulate an Ethernet network between emulator instances. This switch supports access and trunk ports (802.1Q). ISL will be available in a future release. <br/> Any emulator instance can act as a virtual ethernet switch. <br/> The configuration file (specified by the &quot;-E&quot; option) contains a list of NetIO descriptors (representing interfaces) and a list of interface properties (access/trunk port, VLAN info...) <br/> The interface definition is similar to Port Adapters:</p>
<dl> 
<dt><b>IF:interface_name:netio_type[:netio_parameters]</b></dt> 
 
<dt><b>Access Port</b></dt> 
<dd>ACCESS:interface_name:vlan_id</dd> 
<dt><b>802.1Q Trunk Port</b></dt> 
<dd>DOT1Q:interface_name:native_vlan</dd>
</dl>
<p>The native VLAN is not tagged. On Cisco devices, by default the native VLAN is VLAN 1.</p>
<dl> 
<dt>Example of configuration file:</dt> 
<dd> <pre>IF:E0:udp:10000:127.0.0.1:10001
IF:E1:udp:10002:127.0.0.1:10003
IF:E2:gen_eth:eth0
DOT1Q:E0:1
ACCESS:E1:4
DOT1Q:E2:1</pre>  </dd>
</dl> <h2>Virtual ATM switch</h2>
<p>The virtual ATM switch fabric is used to emulate an ATM backbone between emulator instances. The use of this virtual switch is not mandatory, you can directly connect emulator instances for point‐to‐point ATM connections. Please note that only basic VP/VC switching is supported, there is no support for ILMI/QSAAL/... or other specific ATM protocols. <br/> Any emulator instance can act as a virtual ATM switch.</p>
<dl> 
<dt>Example of configuration file (specified by the &quot;-a&quot; option):</dt> 
<dd> <pre># Virtual Interface List
IF:A0:udp:10001:127.0.0.1:10000
IF:A1:udp:10002:127.0.0.1:10003
IF:A2:udp:10004:127.0.0.1:10005
# VP connection between I0 and I1
VP:A0:10:A1:20
VP:A1:20:A0:10
# VP connection between I0 and I2
VP:A0:11:A2:30
VP:A2:30:A0:11
# VC connection between I1 and I2
VC:A1:5:2:A2:7:3
VC:A2:7:3:A1:5:2</pre> </dd>
</dl>
<p>In this example, we have 3 virtual interfaces, A0, A1 and A2. The syntax for interface definition is similar to Port Adapters:</p>
<dl> 
<dt><b>IF:interface_name:netio_type[:netio_parameters]</b></dt> 
<dd>You can do VP switching or VC switching:</dd> 
<dt><b>VP switching</b></dt> 
<dd>VP:input_if:input_vpi:output_if:output_vpi</dd> 
<dt><b>VC switching</b></dt> 
<dd>VC:input_if:input_vpi:input_vci:output_if:output_vpi:output_vci  </dd>
</dl> <h2>Testing the Virtual ATM switch with one dynamips instance</h2>
<dl> 
<dt>Virtual ATM switch configuration file (&quot;atm.cfg&quot;):</dt> 
<dd> <pre>IF:A0:udp:10003:127.0.0.1:10001
IF:A1:udp:10004:127.0.0.1:10002
# a0/vpi=1/vci=100 connects to a1/vpi=2/vci=200
VC:A0:1:100:A1:2:200
VC:A1:2:200:A0:1:100</pre> </dd> 
<dt>Invoking dynamips:</dt> 
<dd><b>./dynamips -p 1:PA-A1 -s 1:0:udp:10001:127.0.0.1:10003 -p 2:PA-A1 -s 2:0:udp:10002:127.0.0.1:10004 -a atm.cfg IOS.BIN</b> <br/> (note input ports of IOS interfaces are output ports of ATM switch interfaces, and vice versa).</dd> 
<dt>IOS Configuration:</dt> 
<dd> <pre>ip cef
ip vrf test
 rd 1:1
 route-target both 1:1
int a1/0
 no shut
int a1/0.2 p
 ip addr 1.1.1.1 255.255.255.0
 pvc 1/100
interface a2/0
 no shut
interface a2/0.2 p
 ip vrf forwarding test
 ip addr 1.1.1.2 255.255.255.0
 pvc 2/200
!</pre>  </dd>
</dl> <h2>Virtual Frame‐Relay switch</h2>
<p>The virtual Frame‐Relay switch fabric is used to emulate a Frame‐Relay backbone between emulator instances. The use of this virtual switch is not mandatory, you can directly connect emulator instances with appropriate IOS configuration. <br/> Any emulator instance can act as a virtual Frame‐Relay switch. There is only a basic implementation of the LMI protocol (ANSI Annex D), which is probably not conforming but works with Cisco IOS. Fortunately, Cisco IOS is able to detect automatically the LMI protocol.</p>
<dl> 
<dt>Example of configuration file (specified by the &quot;-f&quot; option):</dt> 
<dd> <pre># Virtual Interface List
IF:S0:udp:10001:127.0.0.1:10000
IF:S1:udp:10002:127.0.0.1:10003
# DLCI switching between S0 and S1
VC:S0:200:S1:100
VC:S1:100:S0:200</pre> </dd>
</dl>
<p>In this example, we have 2 virtual interfaces, S0 and S1. The syntax for interface definition is similar to Port Adapters:</p>
<dl> 
<dt><b>IF:interface_name:netio_type[:netio_parameters]</b></dt> 
 
<dt><b>DLCI switching syntax:</b></dt> 

</dl> <dl> 
<dt>VC:input_if:input_dlci:output_if:output_dlci</dt> 

</dl><p><br/>
In the example above, the switch is configured to switch packets received on interface S0 with DLCI 200 to interface S1 with DLCI 100, and vice‐versa.</p> <h2>BUGS</h2>
<dl> 
<dt>See RELEASE-NOTES.</dt> 

</dl> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="https://github.com/GNS3/dynamips/issues">https://github.com/GNS3/dynamips/issues</a></p> <h2>SEE ALSO</h2>
<p><b>nvram_export</b>(1), <b>hypervisor_mode</b>(7), <b>dynagen</b>(1), <b>dynagui</b>(1) <br/> <a href="http://www.gns3.net/dynamips/">http://www.gns3.net/dynamips/</a> <br/> <a href="http://forum.gns3.net/">http://forum.gns3.net/</a> <br/> <a href="https://github.com/GNS3/dynamips">https://github.com/GNS3/dynamips</a></p> <h2>OLD WEBSITES</h2>
<p><a href="http://www.ipflow.utc.fr/index.php/">http://www.ipflow.utc.fr/index.php/</a> <br/> <a href="http://www.ipflow.utc.fr/blog/">http://www.ipflow.utc.fr/blog/</a> <br/> <a href="http://hacki.at/7200emu/index.php">http://hacki.at/7200emu/index.php</a></p> <h2>AUTHOR</h2>
<p><b>dynamips</b> is being maintained by Flávio J. Saraiva &lt;flaviojs2005@gmail.com&gt;. This manual page was initially written by Erik Wenzel &lt;erik@debian.org&gt; for the Debian GNU/Linux system.</p>
