---
title: "wifidump(1)"
name: "wifidump"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wifidump/"
description: "wifidump – Provides an interface to capture Wi-Fi frames from a remote host through SSH."
---

<p>wifidump – Provides an interface to capture Wi-Fi frames from a remote host through SSH.</p> <h2>SYNOPSIS</h2>
<p>wifidump [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --remote-host=&lt;IP address&gt; ] [ --remote-port=&lt;TCP port&gt; ] [ --remote-username=&lt;username&gt; ] [ --remote-password=&lt;password&gt; ] [ --sshkey=&lt;public key path&gt; ] [ --remote-interface=&lt;interface&gt; ] [ --remote-channel-frequency=&lt;channel frequency&gt; ] [ --remote-channel-width=&lt;channel width&gt; ]</p><p>wifidump --extcap-interfaces</p><p>wifidump --extcap-interface=&lt;interface&gt; --extcap-dlts</p><p>wifidump --extcap-interface=&lt;interface&gt; --extcap-config</p><p>wifidump --extcap-interface=&lt;interface&gt; --fifo=&lt;path to file or pipe&gt; --capture --remote-host=myremotehost --remote-port=22 --remote-username=user --remote-interface=eth2 --remote-channel-frequency=5180 --remote-channel-width=40</p><h2>DESCRIPTION</h2>
<p><b>Wifidump</b> is an extcap tool that allows you to capture Wi-Fi traffic from a remote host over an SSH connection using <b>tcpdump</b>. The requirement to capture Wi-Fi frames is that the remote host must have the necessary binaries to manage and put the wanted interface into monitor mode. Such binaries include: <b>ip</b>, <b>iw</b>, and <b>iwconfig</b>. Also, because using monitor mode and managing the Wi-Fi interface requires root privileges, the system must be configured to allow the wanted user to run these binaries using sudo without entering a password.</p>
<p>Typically wifidump is not invoked directly. Instead it can be configured through the Wireshark graphical user interface or its command line. The following will start Wireshark and start capturing from host <b>remotehost</b>:</p>
 <pre>$ wireshark '-oextcap.wifidump.remotehost:remotehost' -i wifidump -k</pre> <p>To explicitly control the remote capture command:</p>
 <pre>$ wireshark '-oextcap.wifidump.remotehost:remotehost' \
            '-oextcap.wifidump.remotechannelfrequency:5180' \
            '-oextcap.wifidump.remotechannelwidth:40' \
            -i wifidump -k</pre> <p>Supported interfaces:</p>

<p>1.wifidump</p> <h2>OPTIONS</h2>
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
<p>Start capturing from specified interface and write raw packet data to the location specified by --fifo.</p>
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
<p>--sshkey=&lt;SSH private key path&gt;</p>
<p>The path to a private key for authentication.</p>
<p>--remote-interface=&lt;remote interface&gt;</p>
<p>The remote network interface to capture from.</p>
<p>--remote-channel-frequency=&lt;channel frequency&gt;</p>
<p>The remote channel frequency in MHz.</p>
<p>--remote-channel-width=&lt;channel width&gt;</p>
<p>The remote channel width in MHz.</p>
<p>--extcap-capture-filter=&lt;capture filter&gt;</p>
<p>The capture filter. It corresponds to the value provided via the <b>tshark -f</b> option, and the Capture Filter field next to the interfaces list in the Wireshark interface.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>wifidump --help</pre> <p>To see program version:</p>
 <pre>wifidump --version</pre> <p>To see interfaces:</p>
 <pre>wifidump --extcap-interfaces</pre> <p>Only one interface (wifidump) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=wifidump}{display=Wi-Fi remote capture}</pre> <p>To see interface DLTs:</p>
 <pre>wifidump --extcap-interface=wifidump --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=147}{name=wifidump}{display=Remote capture dependent DLT}</pre> <p>To see interface configuration options:</p>
 <pre>wifidump --extcap-interface=wifidump --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--remote-host}{display=Remote SSH server address}{type=string}
    {tooltip=The remote SSH host. It can be both an IP address or a hostname}{required=true}{group=Server}
arg {number=1}{call=--remote-port}{display=Remote SSH server port}{type=unsigned}
    {tooltip=The remote SSH host port (1-65535)}{range=1,65535}{group=Server}
arg {number=2}{call=--remote-username}{display=Remote SSH server username}{type=string}
    {tooltip=The remote SSH username. If not provided, the current user will be used}{group=Authentication}
arg {number=3}{call=--remote-password}{display=Remote SSH server password}{type=password}
    {tooltip=The SSH password, used when other methods (SSH agent or key files) are unavailable.}{group=Authentication}
arg {number=4}{call=--sshkey}{display=Path to SSH private key}{type=fileselect}
    {tooltip=The path on the local filesystem of the private ssh key}{mustexist=true}{group=Authentication}
arg {number=5}{call=--sshkey-passphrase}{display=SSH key passphrase}{type=password}
    {tooltip=Passphrase to unlock the SSH private key}{group=Authentication}
arg {number=6}{call=--remote-interface}{display=Remote interface}{type=string}
    {tooltip=The remote network interface used to capture}{default=auto}{group=Capture}
arg {number=7}{call=--remote-channel-frequency}{display=Remote channel}{type=selector}
    {tooltip=The remote channel used to capture}{group=Capture}
arg {number=8}{call=--remote-channel-width}{display=Remote channel width}{type=selector}
    {tooltip=The remote channel width used to capture}{group=Capture}
arg {number=9}{call=--remote-filter}{display=Remote capture filter}{type=string}
    {tooltip=The remote capture filter}{group=Capture}
arg {number=10}{call=--remote-count}{display=Packets to capture}{type=unsigned}
    {tooltip=The number of remote packets to capture.}{group=Capture}
arg {number=11}{call=--log-level}{display=Set the log level}{type=selector}
    {tooltip=Set the log level}{required=false}{group=Debug}
arg {number=12}{call=--log-file}{display=Use a file for logging}{type=fileselect}
    {tooltip=Set a file where log messages are written}{required=false}{group=Debug}</pre> <p>To capture:</p>
 <pre>wifidump --extcap-interface=wifidump --fifo=/tmp/wifidump.pcap --capture --remote-host 192.168.1.10 --remote-username user --remote-channel-frequency 5180 --remote-channel-width 40</pre> 
<p><br/>
<b>Note</b></p><p>To stop capturing CTRL+C/kill/terminate application.</p>
 <p>The wifidump binary can be renamed to support multiple instances. For instance if we want wifidump to show up twice in wireshark (for instance to handle multiple profiles), we can copy wifidump to wifidump-host1 and wifidump-host2. Each binary will show up an interface name same as the executable name. Those executables not being &quot;wifidump&quot; will show up as &quot;custom version&quot; in the interface description.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), extcap(4), tcpdump(1)</p> <h2>NOTES</h2>
<p><b>Wifidump</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Adrian Granados &lt;adrian[AT]intuitibits.com&gt;</p>
