---
title: "sshdump(1)"
name: "sshdump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshdump/"
description: "sshdump – Provide interfaces to capture packets from a remote host through SSH using a remote capture binary."
---

<p>sshdump – Provide interfaces to capture packets from a remote host through SSH using a remote capture binary.</p> <h2>SYNOPSIS</h2>
<p>sshdump [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --remote-host=&lt;IP address&gt; ] [ --remote-port=&lt;TCP port&gt; ] [ --remote-username=&lt;username&gt; ] [ --remote-password=&lt;password&gt; ] [ --sshkey=&lt;private key path&gt; ] [ --sshkey-passphrase=&lt;private key passphrase&gt; ] [ --proxycommand=&lt;SSH proxy command&gt; ] [ --remote-interface=&lt;interface&gt; ] [ --remote-capture-command-select=&lt;capture command selection&gt; ] [ --remote-capture-command=&lt;capture command&gt; ] [ --remote-priv=&lt;privilege elevation command selection&gt; ] [ --remote-priv-user=&lt;privileged user name&gt; ] [ --remote-noprom ] [ --remote-filter=&lt;remote capture filter&gt; ] [ --remote-count=&lt;number&gt; ]</p><p>sshdump --extcap-interfaces</p><p>sshdump --extcap-interface=&lt;interface&gt; --extcap-dlts</p><p>sshdump --extcap-interface=&lt;interface&gt; --extcap-config</p><p>sshdump --extcap-interface=&lt;interface&gt; --fifo=&lt;path to file or pipe&gt; --capture --remote-host=myremotehost --remote-port=22 --remote-username=user --remote-interface=eth2 --remote-capture-command='tcpdump -U -i eth0 -w-'</p><h2>DESCRIPTION</h2>
<p><b>Sshdump</b> is an extcap tool that allows one to run a remote capture tool over a SSH connection. The requirement is that the capture executable must have the capabilities to capture from the wanted interface.</p>
<p>The feature is functionally equivalent to run commands like</p>
 <pre>$ ssh remoteuser@remotehost -p 22222 'tcpdump -U -i IFACE -w -' &gt; FILE &amp;
$ wireshark FILE</pre>  <pre>$ ssh remoteuser@remotehost '/sbin/dumpcap -i IFACE -P -w - -f &quot;not port 22&quot;' &gt; FILE &amp;
$ wireshark FILE</pre>  <pre>$ ssh somehost dumpcap -P -w - -f udp | tshark -i -</pre> <p>Typically sshdump is not invoked directly. Instead it can be configured through the Wireshark graphical user interface or its command line. The following will start Wireshark and start capturing from host <b>remotehost</b>:</p>
 <pre>$ wireshark '-oextcap.sshdump.remotehost:&quot;remotehost&quot;' -i sshdump -k</pre> <p>To explicitly control the remote capture command:</p>
 <pre>$ wireshark '-oextcap.sshdump.remotehost:&quot;remotehost&quot;' \
            '-oextcap.sshdump.remotecapturecommand:&quot;tcpdump -i eth0 -Uw- not port 22&quot;' \
            -i sshdump -k</pre> <p>Supported interfaces:</p>

<p>1.sshdump</p> <h2>OPTIONS</h2>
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
<p>--extcap-capture-filter=&lt;capture filter&gt;</p>
<p>The capture filter. It corresponds to the value provided via the <b>tshark -f</b> option, and the Capture Filter field next to the interfaces list in the Wireshark interface.</p>
<p>--capture</p>
<p>Start capturing from specified interface and write raw packet data to the location specified by --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--remote-host=&lt;remote host&gt;</p>
<p>The address of the remote host for capture.</p>
<p>--remote-port=&lt;remote port&gt;</p>
<p>The SSH port of the remote host.</p>
<p>--remote-username=&lt;username&gt;</p>
<p>The username for SSH authentication.</p>
<p>--remote-password=&lt;password&gt;</p>
<p>The password to use (if not ssh-agent and pubkey are used). WARNING: the passwords are stored in plaintext and visible to all users on this system. It is recommended to use keyfiles with a SSH agent.</p>
<p>--sshkey=&lt;SSH private key path&gt;</p>
<p>The path to a private key for authentication. NOTE: Only OPENSSH key/value pair format is supported.</p>
<p>--sshkey-passphrase=&lt;SSH private key passphrase&gt;</p>
<p>The passphrase for the private key for authentication.</p>
<p>--proxycommand=&lt;proxy command&gt;</p>
<p>The command to use as proxy for the SSH connection.</p>
<p>--remote-interface=&lt;remote interface&gt;</p>
<p>The remote network interface to capture from.</p>
<p>--remote-capture-command-select=&lt;capture command-selection&gt;</p> <p>The selection of the build-in support for remote capture commands. Either <b>dumpcap</b> for a remote capture command using dumpcap, <b>tcpdump</b> for a remote capture command using tcpdump, or <b>other</b>, where the remote capture command is to be given with the <b>--remote-capture-command</b> option.</p>
<p>Note that selecting dumpcap allows for specifying multiple capture interfaces as a whitespace separated list, while tcpdump does not.</p> <p>--remote-capture-command=&lt;capture command&gt;</p> <p>A custom remote capture command that produces the remote stream that is shown in Wireshark. The command must be able to produce a PCAP stream written to STDOUT. See below for more examples.</p>
<p>If using tcpdump, use the <b>-w-</b> option to ensure that packets are written to standard output (stdout). Include the <b>-U</b> option to write packets as soon as they are received.</p>
<p>When specified, this command will be used as is, options such as the capture filter (<b>--extcap-capture-filter</b>) will not be appended.</p> <p>--remote-priv=&lt;privilege elevation command selection&gt;</p>
<p>The command to use to achieve privilege elevation to capture on the remote host. Either none, sudo or doas.</p>
<p>--remote-priv-user=&lt;privileged user name&gt;</p>
<p>If a command is used to achieve privilege elevation to capture on the remote host this may require a user name. If needed use this option to give that user name.</p>
<p>--remote-filter=&lt;capture filter&gt;</p>
<p>The remote capture filter. It corresponds to the value provided via the <b>tshark -f</b> option, and the Capture Filter field next to the interfaces list in the Wireshark interface.</p>
<p>--remote-count=&lt;number&gt;</p>
<p>The number of packets to capture.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>sshdump --help</pre> <p>To see program version:</p>
 <pre>sshdump --version</pre> <p>To see interfaces:</p>
 <pre>sshdump --extcap-interfaces</pre> <p>Only one interface (sshdump) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=sshdump}{display=SSH remote capture}</pre> <p>To see interface DLTs:</p>
 <pre>sshdump --extcap-interface=sshdump --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=147}{name=sshdump}{display=Remote capture dependent DLT}</pre> <p>To see interface configuration options:</p>
 <pre>sshdump --extcap-interface=sshdump --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--remote-host}{display=Remote SSH server address}{type=string}
    {tooltip=The remote SSH host. It can be both an IP address or a hostname}{required=true}{group=Server}
arg {number=1}{call=--remote-port}{display=Remote SSH server port}{type=unsigned}{default=22}
    {tooltip=The remote SSH host port (1-65535)}{range=1,65535}{group=Server}
arg {number=2}{call=--remote-username}{display=Remote SSH server username}{type=string}
    {tooltip=The remote SSH username. If not provided, the current user will be used}{group=Authentication}
arg {number=3}{call=--remote-password}{display=Remote SSH server password}{type=password}
    {tooltip=The SSH password, used when other methods (SSH agent or key files) are unavailable.}{group=Authentication}
arg {number=4}{call=--sshkey}{display=Path to SSH private key}{type=fileselect}
    {tooltip=The path on the local filesystem of the private SSH key (OpenSSH format)}{mustexist=true}{group=Authentication}
arg {number=5}{call=--sshkey-passphrase}{display=SSH key passphrase}{type=password}
    {tooltip=Passphrase to unlock the SSH private key}{group=Authentication}
arg {number=6}{call=--proxycommand}{display=ProxyCommand}{type=string}
    {tooltip=The command to use as proxy for the SSH connection}{group=Authentication}
arg {number=7}{call=--remote-interface}{display=Remote interface}{type=string}
    {tooltip=The remote network interface used for capture}{group=Capture}
arg {number=8}{call=--remote-capture-command-select}{display=Remote capture command selection}{type=radio}
    {tooltip=The remote capture command to build a command line for}{group=Capture}
    value {arg=8}{value=dumpcap}{display=dumpcap}
    value {arg=8}{value=tcpdump}{display=tcpdump}{default=true}
    value {arg=8}{value=other}{display=Other:}
arg {number=9}{call=--remote-capture-command}{display=Remote capture command}{type=string}
    {tooltip=The remote command used to capture}{group=Capture}
arg {number=10}{call=--remote-priv}{display=Gain capture privilege on the remote machine}{type=radio}
    {tooltip=Optionally prepend the capture command with sudo or doas on the remote machine}{group=Capture}
    value {arg=10}{value=none}{display=none}{default=true}
    value {arg=10}{value=sudo}{display=sudo}
    value {arg=10}{value=doas -n}{display=doas}
arg {number=11}{call=--remote-priv-user}{display=Privileged user name for sudo or doas}{type=string}
    {tooltip=User name of privileged user to execute the capture command on the remote machine}{group=Capture}
arg {number=12}{call=--remote-noprom}{display=No promiscuous mode}{type=boolflag}
    {tooltip=Don't use promiscuous mode on the remote machine}{group=Capture}
arg {number=13}{call=--remote-filter}{display=Remote capture filter}{type=string}
    {tooltip=The remote capture filter}{default=not ((host myhost) and port 22)}{group=Capture}
arg {number=14}{call=--remote-count}{display=Packets to capture}{type=unsigned}{default=0}
    {tooltip=The number of remote packets to capture. (Default: inf)}{group=Capture}
arg {number=15}{call=--log-level}{display=Set the log level}{type=selector}
    {tooltip=Set the log level}{required=false}{group=Debug}
    value {arg=14}{value=message}{display=Message}{default=true}
    value {arg=14}{value=info}{display=Info}
    value {arg=14}{value=debug}{display=Debug}
    value {arg=14}{value=noisy}{display=Noisy}
arg {number=16}{call=--log-file}{display=Use a file for logging}{type=fileselect}
    {tooltip=Set a file where log messages are written}{required=false}{group=Debug}</pre> <p>To capture:</p>
 <pre>sshdump --extcap-interface=sshdump --fifo=/tmp/ssh.pcap --capture --remote-host 192.168.1.10
--remote-username user --remote-filter &quot;not port 22&quot;</pre> <p>To use different capture binaries:</p>
 <pre>sshdump --extcap-interface=sshdump --fifo=/tmp/ssh.pcap --capture --remote-host 192.168.1.10
--remote-username user --remote-priv sudo --remote-capture-command-select tcpdump
--remote-interface eth0 --remote-noprom</pre>  <pre>sshdump --extcap-interface=sshdump --fifo=/tmp/ssh.pcap --capture --remote-host 192.168.1.10
--remote-capture-command='dumpcap -i eth0 -P -w -'</pre>  <pre>sshdump --extcap-interface=sshdump --fifo=/tmp/ssh.pcap --capture --remote-host 192.168.1.10
--remote-capture-command='sudo tcpdump -i eth0 -U -w -'</pre> 
<p><br/>
<b>Note</b></p><p>To stop capturing CTRL+C/kill/terminate the application.</p>
 <p>The sshdump binary can be renamed to support multiple instances. For instance if we want sshdump to show up twice in wireshark (for instance to handle multiple profiles), we can copy sshdump to sshdump-host1 and sshdump-host2. Each binary will show up an interface name same as the executable name. Those executables not being &quot;sshdump&quot; will show up as &quot;custom version&quot; in the interface description.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4), tcpdump(1)</p> <h2>NOTES</h2>
<p><b>Sshdump</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Dario Lombardo &lt;lomato[AT]gmail.com&gt;</p>
