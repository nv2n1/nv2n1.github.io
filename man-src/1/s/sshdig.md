---
title: "sshdig(1)"
name: "sshdig"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshdig/"
description: "sshdig – Provide interfaces to capture system calls from a remote host through SSH using a remote capture binary."
---

<p>sshdig – Provide interfaces to capture system calls from a remote host through SSH using a remote capture binary.</p> <h2>SYNOPSIS</h2>
<p>sshdig [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --remote-host=&lt;IP address&gt; ] [ --remote-port=&lt;TCP port&gt; ] [ --remote-username=&lt;username&gt; ] [ --remote-password=&lt;password&gt; ] [ --sshkey=&lt;private key path&gt; ] [ --sshkey-passphrase=&lt;private key passphrase&gt; ] [ --proxycommand=&lt;SSH proxy command&gt; ] [ --remote-capture-command-select=&lt;capture command selection&gt; ] [ --remote-capture-command=&lt;capture command&gt; ] [ --remote-priv=&lt;privilege elevation command selection&gt; ] [ --remote-priv-user=&lt;privileged user name&gt; ] [ --remote-filter=&lt;remote capture filter&gt; ] [ --remote-count=&lt;number&gt; ] [ --remote-modern-bpf ] [ --remote-io-snaplen=&lt;snapshot length&gt; ]</p><p>sshdig --extcap-interfaces</p><p>sshdig --extcap-interface=&lt;interface&gt; --extcap-dlts</p><p>sshdig --extcap-interface=&lt;interface&gt; --extcap-config</p><p>sshdig --extcap-interface=&lt;interface&gt; --fifo=&lt;path to file or pipe&gt; --capture --remote-host=myremotehost --remote-port=22 --remote-username=user --remote-capture-command='sysdig --unbuffered --write=-'</p><h2>DESCRIPTION</h2>
<p><b>Sshdig</b> is an extcap tool that allows one to capture system calls over a SSH connection. You must have permission to capture system calls on the remote system.</p>
<p>The feature is functionally equivalent to</p>
 <pre>$ ssh remoteuser@remotehost -p 22222 'sysdig --unbuffered -w -' &gt; FILE &amp;
$ stratoshark FILE</pre> <p>Typically sshdig is not invoked directly. Instead it can be configured through the Stratoshark graphical user interface or its command line. The following will start Stratoshark and start capturing from host <b>remotehost</b>:</p>
 <pre>$ stratoshark '-oextcap.sshdig.remotehost:myserver.home.arpa' -i sshdig -k</pre> <p>Supported interfaces:</p>

<p>1.sshdig</p> <h2>OPTIONS</h2>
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
<p>The capture filter. It corresponds to the value provided via the <b>tshark -f</b> option, and the Capture Filter field next to the interfaces list in the Stratoshark interface.</p>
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
<p>--remote-capture-command-select=&lt;capture command-selection&gt;</p>
<p>The command to run on the remote system. Either <b>sysdig</b> for a remote capture command using sysdig, or <b>other</b>, where the remote capture command must be provided with the <b>--remote-capture-command</b> option.</p>
<p>--remote-capture-command=&lt;capture command&gt;</p>
<p>A custom remote capture command that produces the remote stream that is shown in Stratoshark. The command must be able to produce a .scap stream written to STDOUT.</p>
<p>--remote-priv=&lt;privilege elevation command selection&gt;</p>
<p>The command to use to achieve privilege elevation to capture on the remote host. Either none, sudo or doas.</p>
<p>--remote-priv-user=&lt;privileged user name&gt;</p>
<p>If a command is used to achieve privilege elevation to capture on the remote host requires a user name it may be provided here.</p>
<p>--remote-filter=&lt;capture filter&gt;</p>
<p>The remote capture filter. This is passed to the remote capture program, and must comply with its syntax rules.</p>
<p>--remote-count=&lt;number&gt;</p>
<p>The number of events to capture.</p>
<p>--remote-modern-bpf</p>
<p>Capture using an eBPF probe instead of the kernel module.</p>
<p>--remote-io-snaplen=&lt;snapshot length&gt;</p>
<p>The number of bytes to capture in each I/O event.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>sshdig --help</pre> <p>To see program version:</p>
 <pre>sshdig --version</pre> <p>To see interfaces:</p>
 <pre>sshdig --extcap-interfaces</pre> <p>Only one interface (sshdig) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=sshdig}{display=SSH remote syscall capture}</pre> <p>To see interface DLTs:</p>
 <pre>sshdig --extcap-interface=sshdig --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=147}{name=sshdig}{display=Remote capture dependent DLT}</pre> <p>To see interface configuration options:</p>
 <pre>sshdig --extcap-interface=sshdig --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--remote-host}{display=Remote SSH server address}{type=string}{tooltip=The remote SSH host. It can be both an IP address or a hostname}{required=true}{group=Server}
arg {number=1}{call=--remote-port}{display=Remote SSH server port}{type=unsigned}{default=22}{tooltip=The remote SSH host port (1-65535)}{range=1,65535}{group=Server}
arg {number=2}{call=--remote-username}{display=Remote SSH server username}{type=string}{tooltip=The remote SSH username. If not provided, the current user will be used}{group=Authentication}
arg {number=3}{call=--remote-password}{display=Remote SSH server password}{type=password}{tooltip=The SSH password, used when other methods (SSH agent or key files) are unavailable.}{group=Authentication}
arg {number=4}{call=--sshkey}{display=Path to SSH private key}{type=fileselect}{tooltip=The path on the local filesystem of the private SSH key (OpenSSH format)}{mustexist=true}{group=Authentication}
arg {number=5}{call=--sshkey-passphrase}{display=SSH key passphrase}{type=password}{tooltip=Passphrase to unlock the SSH private key}{group=Authentication}
arg {number=6}{call=--proxycommand}{display=ProxyCommand}{type=string}{tooltip=The command to use as proxy for the SSH connection}{group=Authentication}
arg {number=7}{call=--ssh-sha1}{display=Support SHA-1 keys (deprecated)}{type=boolflag}{tooltip=Support keys and key exchange algorithms using SHA-1 (deprecated)}{group=Authentication}
arg {number=8}{call=--remote-capture-command-select}{display=Remote capture command selection}{type=radio}{tooltip=The remote capture command to build a command line for}{group=Capture}
value {arg=8}{value=sysdig}{display=sysdig}
value {arg=8}{value=other}{display=Other:}
arg {number=9}{call=--remote-capture-command}{display=Remote capture command}{type=string}{tooltip=The remote command used to capture}{group=Capture}
arg {number=10}{call=--remote-priv}{display=Gain capture privilege on the remote machine}{type=radio}{tooltip=Optionally prepend the capture command with sudo or doas on the remote machine}{group=Capture}
value {arg=10}{value=none}{display=none}{default=true}
value {arg=10}{value=sudo}{display=sudo}
value {arg=10}{value=doas -n}{display=doas}
arg {number=11}{call=--remote-priv-user}{display=Privileged user name for sudo or doas}{type=string}{tooltip=User name of privileged user to execute the capture command on the remote machine}{group=Capture}
{group=Capture}
arg {number=12}{call=--remote-count}{display=Packets to capture}{type=unsigned}{default=0}{tooltip=The number of remote packets to capture. (Default: inf)}{group=Capture}
arg {number=13}{call=--log-level}{display=Set the log level}{type=selector}{tooltip=Set the log level}{required=false}{group=Debug}
value {arg=13}{value=message}{display=Message}{default=true}
value {arg=13}{value=info}{display=Info}
value {arg=13}{value=debug}{display=Debug}
value {arg=13}{value=noisy}{display=Noisy}
arg {number=14}{call=--log-file}{display=Use a file for logging}{type=fileselect}{tooltip=Set a file where log messages are written}{required=false}{group=Debug}</pre> <p>To capture:</p>
 <pre>sshdig --extcap-interface=sshdig --fifo=/tmp/ssh.scap --capture --remote-host 192.168.1.10
--remote-username user</pre> 
<p><br/>
<b>Note</b></p><p>CTRL + C should be used to stop the capture in order to ensure clean termination.</p>
 <p>The sshdig binary can be renamed to support multiple instances. For instance if we want sshdig to show up twice in Stratoshark (for instance to handle multiple profiles), we can copy sshdig to sshdig-host1 and sshdig-host2. Each binary will show up an interface name same as the executable name. Those executables not being &quot;sshdig&quot; will show up as &quot;custom version&quot; in the capture source description.</p> <h2>SEE ALSO</h2>
<p>stratoshark(1), strato(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4)</p> <h2>NOTES</h2>
<p><b>Sshdig</b> is part of the <b>Stratoshark</b> distribution. The latest version of <b>Stratoshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Stratoshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Dario Lombardo &lt;lomato[AT]gmail.com&gt;</p>
