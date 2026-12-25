---
title: "ciscodump(1)"
name: "ciscodump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ciscodump/"
description: "ciscodump – Provide interfaces to capture from a remote Cisco device through SSH."
---

<p>ciscodump – Provide interfaces to capture from a remote Cisco device through SSH.</p> <h2>SYNOPSIS</h2>
<p>ciscodump [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --remote-host=&lt;IP address&gt; ] [ --remote-port=&lt;TCP port&gt; ] [ --remote-username=&lt;username&gt; ] [ --remote-password=&lt;password&gt; ] [ --remote-filter=&lt;filter&gt; ] [ --sshkey=&lt;public key path&gt; ] [ --remote-interface=&lt;interface&gt; ] [ --remote-count=&lt;count&gt; ]</p><p>ciscodump --extcap-interfaces</p><p>ciscodump --extcap-interface=ciscodump --extcap-dlts</p><p>ciscodump --extcap-interface=ciscodump --extcap-config</p><p>ciscodump --extcap-interface=ciscodump --fifo=&lt;path to file or pipe&gt; --capture --remote-host=remotedevice --remote-port=22 --remote-username=user --remote-interface=&lt;the device interface&gt; --remote-count=&lt;count&gt;</p><h2>DESCRIPTION</h2>
<p><b>Ciscodump</b> is an extcap tool that relies on Cisco EPC to allow a user to run a remote capture on a Cisco device in a SSH connection. It supports IOS, IOS-XE based device and ASA devices.</p>
<p>The tool configures capture on the device, reads data and removes configuration from the device. Provided credentials must allow the tool to configure the device.</p>
<p>When capture is started, packets are provided as they are received from the device. Capture stops when:</p>

<p>•requested count of packets is reached (<b>--remote-count</b> is mandatory)</p>

<p>•when capture finishes on the device (e.g. capture buffer is full)</p>

<p>•the capture is stopped by the user</p>
<p>Capture performance depends on a device type. The tool tries to read packets as soon as they received, but is usually slower than capturing device captures packets. Therefore packets are read in batches.</p>
<p>IOS/IOS-XE provides only access to all captured packets from the top. Therefore reading of second batch means to read all packets from first batch, but ignore them and then read new packets in second batch.</p>
<p>ASA provides access to specific packet so tool reads every packet just once.</p> <h3>SUPPORTED CISCO SOFTWARE</h3>
<p>The application supports IOS version is 12.4 and higher. The IOS version supporting capture feature is 12.4(20)T and higher. More details can be found here: <i></i> &lt;https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/ios-embedded-packet-capture/datasheet_c78-502727.html&gt;</p>
<p>The application supports IOS-XE version 16.1 and higher. Search for &quot;Embedded Packet Capture Configuration Guide, Cisco IOS XE&quot; to get more details.</p>
<p>The application supports ASA version 8.4 and higher. More details can be found here: <i></i> &lt;https://community.cisco.com/t5/security-documents/asa-using-packet-capture-to-troubleshoot-asa-firewall/ta-p/3129889&gt;</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Print program arguments.</p>
<p>--version</p>
<p>Print program version.</p>
<p>--extcap-interfaces</p>
<p>List available interfaces.</p>
<p>--extcap-interface=&lt;interface&gt;</p>
<p>Use specified interfaces.</p>
<p>--extcap-dlts</p>
<p>List DLTs of specified interface.</p>
<p>--extcap-config</p>
<p>List configuration options of specified interface.</p>
<p>--capture</p>
<p>Start capturing from specified interface and save it in place specified by --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--remote-host=&lt;remote host&gt;</p>
<p>The address of the remote host for capture.</p>
<p>--remote-port=&lt;remote port&gt;</p>
<p>The SSH port of the remote host.</p>
<p>--remote-username=&lt;username&gt;</p>
<p>The username for ssh authentication.</p>
<p>--remote-password=&lt;password&gt;</p>
<p>The password to use (if not ssh-agent and pubkey are used). WARNING: the passwords are stored in plaintext and visible to all users on this system. It is recommended to use keyfiles with a SSH agent.</p>
<p>--remote-filter=&lt;filter&gt;</p> <p>The remote filter on the device. This is a capture filter that follows the Cisco standards.</p>
<p>For IOS/IOS-XE see <i></i> &lt;https://www.cisco.com/c/en/us/support/docs/ip/access-lists/26448-ACLsamples.html&gt;.</p>
<p>For ASA see <i></i> &lt;https://www.cisco.com/c/en/us/td/docs/security/asa/asa96/configuration/firewall/asa-96-firewall-config/access-acls.html&gt;.</p>
<p>Multiple filters can be specified using a comma between them. BEWARE: when using a filter, the default behavior is to drop all the packets except the ones that fall into the filter.</p>
<p>Examples for IOS/IOS-XE:</p>
 <pre>permit ip host MYHOST any, permit ip any host MYHOST (capture the traffic for MYHOST)</pre>  <pre>deny ip host MYHOST any, deny ip any host MYHOST, permit ip any any (capture all the traffic except MYHOST)</pre> <p>Examples for ASA:</p>
 <pre>permit any4 host MYHOST, permit host MYHOST any4 (capture IPv4 traffic for MYHOST)</pre> 
<p><br/>
<b>Note</b></p><p>Different capture types support or do not support specific ACL keywords. The tool is not able to check it, just tries to configure it. If error occurs, the tool just reports it and terminates. Debris are left in configuration in this case.</p>
 <p>--sshkey=&lt;SSH private key path&gt;</p>
<p>The path to a private key for authentication.</p>
<p>--remote-interface=&lt;remote interface&gt;</p> <p>The remote network interface to capture from. One interface or list of interface names can be used. Interfaces are separated by comma. Interface names must be supported by the device.</p>
<p>There are interface names causing different capture types. They are specific to used Cisco software.</p>
<p><b>IOS special names</b></p>

<p>•process-switched - capture process switched packets in both directions</p>

<p>•from-us - capture process switched packets originating at the device</p>
<p><b>IOS-XE special names</b></p>

<p>•control-plane - captures in/out packets touching control plane</p>
<p><b>ASA special names</b></p>

<p>•asp-drop - capture packets dropped by all asp categories</p>

<p>•TYPE---ifname - syntax to refer ASA capture types, see <i></i> &lt;https://www.cisco.com/c/en/us/td/docs/security/asa/asa-cli-reference/A-H/asa-command-ref-A-H/ca-cld-commands.html#wp2435483314&gt;</p>
<p>•isakmp---ifname - capture isakmp packets</p>

<p>•lacp---ifname - capture lacp packets (just physical interfaces are supported)</p>

<p>•tls-proxy---ifname - capture tls-proxy packets</p>

<p>•inline-tag---ifname - capture all SGT tagged packets</p>

<p>•raw-data---ifname - same as ifname</p> 
<p>•syntax to capture decrypted traffic for some of capture types:</p>
<p>•isakmp/decrypted---ifname - capture isakmp packets including decrypted payload</p>

<p>•tls-proxy/decrypted---ifname - capture tls-proxy packets including decrypted payload</p>

<p>•inline-tag/decrypted---ifname - capture inline-tag packets including decrypted payload</p>

<p>•raw-data/decrypted---ifname - capture raw-data packets including decrypted payload</p> <p>Use e. g. isakmp/decrypted---outside to capture encrypted and decrypted isakmp traffic on outside interface.</p> <p>--remote-count=&lt;count&gt;</p>
<p>Count of packets to capture. Capture is stopped when count is reached.</p>
<p>--extcap-capture-filter=&lt;capture filter&gt;</p>
<p>Unused (compatibility only).</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>ciscodump --help</pre> <p>To see program version:</p>
 <pre>ciscodump --version</pre> <p>To see interfaces:</p>
 <pre>ciscodump --extcap-interfaces</pre> <p>Only one interface (ciscodump) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=ciscodump}{display=SSH remote capture}</pre> <p>To see interface DLTs:</p>
 <pre>ciscodump --extcap-interface=ciscodump --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=147}{name=ciscodump}{display=Remote capture dependent DLT}</pre> <p>To see interface configuration options:</p>
 <pre>ciscodump --extcap-interface=ciscodump --extcap-config</pre> <p><b>Example output</b></p>
 <pre>ciscodump --extcap-interface=ciscodump --extcap-config
arg {number=0}{call=--remote-host}{display=Remote SSH server address}
    {type=string}{tooltip=The remote SSH host. It can be both an IP address or a hostname}
    {required=true}{group=Server}
arg {number=1}{call=--remote-port}{display=Remote SSH server port}
    {type=unsigned}{default=22}{tooltip=The remote SSH host port (1-65535)}
    {range=1,65535}{group=Server}
arg {number=2}{call=--remote-username}{display=Remote SSH server username}
    {type=string}{default=&lt;current user&gt;}{tooltip=The remote SSH username. If not provided, the current user will be used}
    {group=Authentication}
arg {number=3}{call=--remote-password}{display=Remote SSH server password}
    {type=password}{tooltip=The SSH password, used when other methods (SSH agent or key files) are unavailable.}
    {group=Authentication}
arg {number=4}{call=--sshkey}{display=Path to SSH private key}
    {type=fileselect}{tooltip=The path on the local filesystem of the private ssh key}
    {group=Authentication}
arg {number=5}{call=--proxycommand}{display=ProxyCommand}
    {type=string}{tooltip=The command to use as proxy for the SSH connection}{group=Authentication}
arg {number=6}{call--sshkey-passphrase}{display=SSH key passphrase}
    {type=password}{tooltip=Passphrase to unlock the SSH private key}{group=Authentication
arg {number=7}{call=--remote-interface}{display=Remote interface}
    {type=string}{tooltip=The remote network interface used for capture}
    {required=true}{group=Capture}
arg {number=8}{call=--remote-filter}{display=Remote capture filter}
    {type=string}{tooltip=The remote capture filter}{default=&lt;filter to exclude current host&gt;}
    {group=Capture}
arg {number=9}{call=--remote-count}{display=Packets to capture}
    {type=unsigned}{tooltip=The number of remote packets to capture.}
    {required=true}{group=Capture}
arg {number=10}{call=--debug}{display=Run in debug mode}
    {type=boolflag}{default=false}{tooltip=Print debug messages}
    {required=false}{group=Debug}
arg {number=11}{call=--debug-file}{display=Use a file for debug}
    {type=string}{tooltip=Set a file where the debug messages are written}
    {required=false}{group=Debug}</pre> <p>To capture on IOS/IOS-XE:</p>
 <pre>ciscodump --extcap-interface ciscodump --fifo=/tmp/cisco.pcap --capture --remote-host 192.168.1.10
    --remote-username user --remote-interface gigabit0/0,gigabit0/1
    --remote-filter &quot;permit ip host 192.168.1.1 any, permit ip any host 192.168.1.1&quot;
    --remote-count=10</pre> <p>To capture on IOS/IOS-XE:</p>
 <pre>ciscodump --extcap-interface ciscodump --fifo=/tmp/cisco.pcap --capture --remote-host 192.168.1.10
    --remote-username user --remote-interface outside,dmz
    --remote-filter &quot;permit host 192.168.1.1 any4, permit any4 host 192.168.1.1&quot;
    --remote-count=10</pre>  <pre>ciscodump --extcap-interface ciscodump --fifo=/tmp/cisco.pcap --capture --remote-host 192.168.1.10
    --remote-username user --remote-interface raw-data/decrypted---outside
    --remote-filter &quot;permit host 192.168.1.1 any4, permit any4 host 192.168.1.1&quot;</pre> <h2>KNOWN ISSUES</h2>
<p>When capture stopped by the user before it finishes on Windows platform, configuration is not cleared on the device. Next run will probably fails because parts of configuration already exists on the device.</p>
<p>Reading performance on IOS/IOS-XE is poor because re-reading of capture buffer over and over.</p>
<p>The configuration of the capture on the device is a multi-step process. If the SSH connection is interrupted during it, the configuration can be in an inconsistent state. That can happen also if the capture is stopped and ciscodump can’t clean the configuration up. In this case it is necessary to log into the device and manually clean the configuration, removing configuration elements:</p>

<p>•IOS</p>
<p>•capture points WSC_P_&lt;number&gt; (depends on count of capture interfaces)</p>

<p>•the capture buffer WSC_B</p>

<p>•the capture capture acl WSC_ACL (if filter was used)</p> 
<p>•IOS-XE</p>
<p>•the capture WSC</p>

<p>•the capture capture acl WSC_ACL (if filter was used)</p> 
<p>•ASA</p>
<p>•the capture WSC</p>

<p>•the capture capture acl WSC_ACL (if filter was used)</p> <p>On IOS platforms, only IPv4 commands issued and only IPv4 packets are captured.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4), sshdump(1)</p> <h2>NOTES</h2>
<p><b>ciscodump</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Dario Lombardo &lt;lomato[AT]gmail.com&gt;</p>
