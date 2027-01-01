---

title: "knockd(1)"
name: "knockd"
section: "1"
letter: "k"
url: "/docs/linux/man/1-knockd/"
description: "knockd – port-knock server"
---

<p>knockd – port-knock server</p> <h2>SYNOPSIS</h2>
<pre><code>knockd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>knockd</b> is a <i>port-knock</i> server. It listens to all traffic on an ethernet (or PPP) interface, looking for special &quot;knock&quot; sequences of port-hits. A client makes these port-hits by sending a TCP (or UDP) packet to a port on the server. This port need not be open -- since knockd listens at the link-layer level, it sees all traffic even if it's destined for a closed port. When the server detects a specific sequence of port-hits, it runs a command defined in its configuration file. This can be used to open up holes in a firewall for quick access.</p> <h2>COMMANDLINE OPTIONS</h2>
<dl> 
<dt><b>-i, --interface &lt;int&gt;</b></dt> 
<dd>Specify an interface to listen on. The default is <i>eth0</i>.</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Become a daemon. This is usually desired for normal server-like operation.</dd> 
<dt><b>-c, --config &lt;file&gt;</b></dt> 
<dd>Specify an alternate location for the config file. Default is <i>/etc/knockd.conf</i>.</dd> 
<dt><b>-D, --debug</b></dt> 
<dd>Output debugging messages.</dd> 
<dt><b>-l, --lookup</b></dt> 
<dd>Lookup DNS names for log entries. This may be a security risk! See section <b>SECURITY NOTES</b>.</dd> 
<dt><b>-4, --only-ip-v4</b></dt> 
<dd>Ignore packets from IPv6 and handle only IPv4.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Output verbose status messages.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Syntax help.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>knockd reads all knock/event sets from a configuration file. Each knock/event begins with a title marker, in the form <b>[name]</b>, where <i>name</i> is the name of the event that will appear in the log. A special marker, <b>[options]</b>, is used to define global options.</p> <h2>Example #1:</h2>
<p>This example uses two knocks. The first will allow the knocker to access port 22 (SSH), and the second will close the port when the knocker is complete. As you can see, this could be useful if you run a very restrictive (DENY policy) firewall and would like to access it discreetly.</p>
<pre>[options]
	logfile = /var/log/knockd.log
[openSSH]
	sequence    = 7000,8000,9000
	seq_timeout = 10
	tcpflags    = syn
	command     = /sbin/iptables -A INPUT -s %IP% --dport 22 -j ACCEPT
[closeSSH]
	sequence    = 9000,8000,7000
	seq_timeout = 10
	tcpflags    = syn
	command     = /sbin/iptables -D INPUT -s %IP% --dport 22 -j ACCEPT
</pre> <h2>Example #2:</h2>
<p>This example uses a single knock to control access to port 22 (SSH). After receiving a successful knock, the daemon will run the <b>start_command</b>, wait for the time specified in <b>cmd_timeout</b>, then execute the <b>stop_command</b>. This is useful to automatically close the door behind a knocker. The knock sequence uses both UDP and TCP ports.</p>
<pre>[options]
	logfile = /var/log/knockd.log
[opencloseSSH]
	sequence      = 2222:udp,3333:tcp,4444:udp
	seq_timeout   = 15
	tcpflags      = syn,ack
	start_command = /usr/sbin/iptables -A INPUT -s %IP% -p tcp --syn -j ACCEPT
	cmd_timeout   = 5
	stop_command  = /usr/sbin/iptables -D INPUT -s %IP% -p tcp --syn -j ACCEPT
</pre> <h2>Example #3:</h2>
<p>This example doesn't use a single, fixed knock sequence to trigger an event, but a set of sequences taken from a sequence file (one time sequences), specified by the <b>one_time_sequences</b> directive. After each successful knock, the used sequence will be invalidated and the next sequence from the sequence file has to be used for a successful knock. This prevents an attacker from doing a replay attack after having discovered a sequence (eg, while sniffing the network).</p>
<pre>[options]
	logfile = /var/log/knockd.log
[opencloseSMTP]
	one_time_sequences = /etc/knockd/smtp_sequences
	seq_timeout        = 15
	tcpflags           = fin,!ack
	start_command      = /usr/sbin/iptables -A INPUT -s %IP% -p tcp --dport 25 -j ACCEPT
	cmd_timeout        = 5
	stop_command       = /usr/sbin/iptables -D INPUT -s %IP% -p tcp --dport 25 -j ACCEPT
	</pre> <h2>Example #4:</h2>
<p>Example to support IPv4 and IPv6. You can provide a dedicated command for each of the two protocols.</p>
<pre>[options]
	logfile = /var/log/knockd.log
[opencloseSMTP]
	one_time_sequences = /etc/knockd/smtp_sequences
	seq_timeout        = 15
	tcpflags           = fin,!ack
	start_command      = /usr/sbin/iptables -A INPUT -s %IP% -p tcp --dport 25 -j ACCEPT
	start_command_6    = /usr/sbin/ip6tables -A INPUT -s %IP% -p tcp --dport 25 -j ACCEPT
	cmd_timeout        = 5
	stop_command       = /usr/sbin/iptables -D INPUT -s %IP% -p tcp --dport 25 -j ACCEPT
	stop_command_6     = /usr/sbin/ip6tables -D INPUT -s %IP% -p tcp --dport 25 -j ACCEPT
	</pre> <h2>CONFIGURATION: GLOBAL DIRECTIVES</h2>
<dl> 
<dt><b>UseSyslog</b></dt> 
<dd>Log action messages through syslog(). This will insert log entries into your /var/log/messages or equivalent.</dd> 
<dt><b>LogFile = /path/to/file</b></dt> 
<dd>Log actions directly to a file, usually /var/log/knockd.log.</dd> 
<dt><b>PidFile = /path/to/file</b></dt> 
<dd>Pidfile to use when in daemon mode, default: /var/run/knockd.pid.</dd> 
<dt><b>Interface = &lt;interface_name&gt;</b></dt> 
<dd>Network interface to listen on. Only its name has to be given, not the path to the device (eg, &quot;eth0&quot; and not &quot;/dev/eth0&quot;). Default: eth0.</dd>
</dl> <h2>CONFIGURATION: KNOCK/EVENT DIRECTIVES</h2>
<dl> 
<dt><b>Sequence = &lt;port1&gt;[:&lt;tcp|udp&gt;],&lt;port2&gt;[:&lt;tcp|udp&gt;][,&lt;port3&gt;[:&lt;tcp|udp&gt;] ...]</b></dt> 
<dd>Specify the sequence of ports in the special knock. If a wrong port with the same flags is received, the knock is discarded. Optionally, you can define the protocol to be used on a per-port basis (default is TCP).</dd> 
<dt><b>One_Time_Sequences = /path/to/one_time_sequences_file</b></dt> 
<dd>File containing the one time sequences to be used. Instead of using a fixed sequence, knockd will read the sequence to be used from that file. After each successful knock attempt this sequence will be disabled by writing a '#' character at the first position of the line containing the used sequence. That used sequence will then be replaced by the next valid sequence from the file. <p>Because the first character is replaced by a '#', it is recommended that you leave a space at the beginning of each line. Otherwise the first digit in your knock sequence will be overwritten with a '#' after it has been used.</p> <p>Each line in the one time sequences file contains exactly one sequence and has the same format as the one for the <b>Sequence</b> directive. Lines beginning with a '#' character will be ignored.</p> <p><b>Note</b>: Do not edit the file while knockd is running!</p> </dd> 
<dt><b>Seq_Timeout = &lt;timeout&gt;</b></dt> 
<dd>Time to wait for a sequence to complete in seconds. If the time elapses before the knock is complete, it is discarded.</dd> 
<dt><b>TCPFlags = fin|syn|rst|psh|ack|urg</b></dt> 
<dd>Only pay attention to packets that have this flag set. When using TCP flags, knockd will IGNORE tcp packets that don't match the flags. This is different than the normal behavior, where an incorrect packet would invalidate the entire knock, forcing the client to start over. Using &quot;TCPFlags = syn&quot; is useful if you are testing over an SSH connection, as the SSH traffic will usually interfere with (and thus invalidate) the knock. <p>Separate multiple flags with commas (eg, TCPFlags = syn,ack,urg). Flags can be explicitly excluded by a &quot;!&quot; (eg, TCPFlags = syn,!ack).</p> </dd> 
<dt><b>Target = &lt;ip-address&gt;</b></dt> 
<dd>Use the specified IP address instead of the address determined for the <b>Interface</b> when matching the <b>Sequence</b>. This is useful if knockd is running on a router and you want to do something in response to an actual connection attempt to a routed host - e.g., invoking etherwake to send the host a WOL packet.</dd> 
<dt><b>Start_Command = &lt;command&gt;</b></dt> 
<dd>Specify the command to be executed when a client makes the correct port-knock with IPv4. All instances of <b>%IP%</b> will be replaced with the knocker's IP address. The <b>Command</b> directive is an alias for <b>Start_Command</b>.</dd> 
<dt><b>Start_Command_6 = &lt;command&gt;</b></dt> 
<dd>Specify the command to be executed when a client makes the correct port-knock with IPv6. All instances of <b>%IP%</b> will be replaced with the knocker's IP address. The <b>Command_6</b> directive is an alias for <b>Start_Command_6</b>. If not present it will automatically fallback onto the same IPV4 <b>Start_Command</b> value. You can use empty value to force doing nothing.</dd> 
<dt><b>Cmd_Timeout = &lt;timeout&gt;</b></dt> 
<dd>Time to wait (in seconds) between <b>Start_Command</b> and <b>Stop_Command</b>. This directive is optional, only required if <b>Stop_Command</b> is used.</dd> 
<dt><b>Stop_Command = &lt;command&gt;</b></dt> 
<dd>Specify the command to be executed when <b>Cmd_Timeout</b> seconds have passed since <b>Start_Command</b> has been executed. All instances of <b>%IP%</b> will be replaced with the knocker's IP address. This directive is optional.</dd> 
<dt><b>Stop_Command_6 = &lt;command&gt;</b></dt> 
<dd>Specify the command to be executed when <b>Cmd_Timeout</b> seconds have passed since <b>Start_Command_6</b> has been executed. All instances of <b>%IP%</b> will be replaced with the knocker's IP address. This directive is optional. If not present it will automatically fallback onto the same IPV4 <b>Stop_Command</b> value. You can use empty value to force doing nothing.</dd>
</dl> <h2>SECURITY NOTES</h2>
<p>Using the <b>-l</b> or <b>--lookup</b> commandline option to resolve DNS names for log entries may be a security risk! An attacker may find out the first port of a sequence if he can monitor the DNS traffic of the host running knockd. Also a host supposed to be stealth (eg, dropping packets to closed TCP ports instead of replying with an ACK+RST packet) may give itself away by resolving a DNS name if an attacker manages to hit the first (unknown) port of a sequence.</p> <h2>SEE ALSO</h2>
<p><b>knock</b> is the accompanying port-knock client, though <b>telnet</b> or <b>netcat</b> could be used for simple TCP knocks instead. For more advanced knocks, see <b>hping</b>, <b>sendip</b> or <b>packit</b>.</p> <h2>AUTHOR</h2>
<pre>Judd Vinet &lt;jvinet@zeroflux.org&gt;</pre>
