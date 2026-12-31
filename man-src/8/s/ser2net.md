---

title: "ser2net(8)"
name: "ser2net"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ser2net/"
description: "ser2net – Serial to network proxy"
---

<p>ser2net – Serial to network proxy</p>
 <h2>SYNOPSIS</h2>
<pre><code>ser2net [-c configfile] [-C sysconfdir] [-Y configline] [-p controlport] [-n] [-d] [-b] [-v] [-P pidfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ser2net</b> daemon allows telnet and tcp sessions to be established with a unit's serial ports or with an IPMI Serial Over LAN (SOL) interface.</p>
<p>The program comes up normally as a daemon, opens the network ports specified in the configuration file, and waits for connections. Once a connection occurs, the program attempts to set up the connection and open the serial port. If another user is already using the connection or serial port, the connection is refused with an error message.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-c config-file</i></dt> 
<dd>Set the configuration file to one other than the default of <b>sysconfdir/ser2net/ser2net.yaml</b>. If the <b>config-file</b> is <b>-</b> then standard input is read as the config file. See -C for info on sysconfdir</dd> 
<dt><i>-C sysconfdir</i></dt> 
<dd>Set the directory where the configuration file and ssl keys are stored. This is generally /etc/ser2net on Unix-type systems, on Windows it is ../etc/ser2net from the executable's location by default.</dd> 
<dt><i>-a authdir</i></dt> 
<dd>Set the default directory where authentication information is stored. This is generally /usr/share/ser2net on Unix-type systems, on Windows it is ../share/ser2net from the executable's location by default. This can be overridden in the config file. See the ser2net.yaml.5 for info on what this does.</dd> 
<dt><i>-A admin-authdir</i></dt> 
<dd>Set the default directory where the administrator's authentication information is stores. This is <b>sysconfdir/auth</b> by default. This can be overridden in the config file. See the ser2net.yaml.5 for info on what this does.</dd> 
<dt><i>-Y yaml-config-string</i></dt> 
<dd>Add a yaml config string to the end of strings to be processed. This may be specified multiple times for multiple strings. These are appended onto the end of a yaml config file; though if this is specified, the default config file is disabled and you have to enable it with the -c option. <p>To make things easier to handle, any # in the config string that is not inside quotes (what would normally start a comment in yaml) is converted to a new line. Plus a new line is added after each separate config string. So, for instance:</p> <p> <br/> -Y 'connection: &amp;con01# accepter: tcp,2013' <br/> -Y ' connector: serialdev,/dev/ttyEcho0,9600n81,local' <br/> -Y ' options:# banner: &quot;### A Banner ###\r\n&quot;'</p> <p>can be put on the ser2net command line.</p> </dd> 
<dt><i>-n</i></dt> 
<dd>Stops the daemon from forking and detaching from the controlling terminal. This is useful for running from init.</dd> 
<dt><i>-d</i></dt> 
<dd>Like -n, but also sends the system logs to standard output. This is most useful for debugging purposes.</dd> 
<dt><i>-P pidfile</i></dt> 
<dd>If specified, put the process id (pid) of ser2net in the pidfile, replacing whatever was in that file previously. A pidfile is not created by default, you must specify this to create one. Note also that this filename must be specific with the full path, as ser2net will change directory to &quot;/&quot; when it becomes a daemon.</dd> 
<dt><i>-u</i></dt> 
<dd>If UUCP locking is enabled, this will disable the use of UUCP locks.</dd> 
<dt><i>-b</i></dt> 
<dd>Cisco IOS uses a different mechanism for specifying the baud rates than the mechanism described in RFC2217. This option sets the IOS version of setting the baud rates. The default is RFC2217's. Note that this capability is now handled automatically and this option is ignored.</dd> 
<dt><i>-v</i></dt> 
<dd>Prints the version of the program and exits.</dd> 
<dt><i>-t &lt;num threads&gt;</i></dt> 
<dd>Spawn the given number of threads for ser2net to use. The default is 1. Only valid if pthreads is enabled at build time.</dd> 
<dt><i>-p &lt;admin-accepter&gt;</i></dt> 
<dd>Enables the admin interface on the given accepter specification. See &quot;ADMIN CONNECTION&quot; in ser2net.yaml(5) for more details on how to configure this, and &quot;ADMIN INTERFACE&quot; below for details on how to use it.</dd> 
<dt><i>-s signature</i></dt> 
<dd>Specifies the default RFC2217 signature.  </dd>
</dl> <h2>ADMIN INTERFACE</h2>
<p>The admin interface provides a simple interface for controlling the ports and viewing their status. To accomplish this, it has the following commands:</p>
<dl> 
<dt><b>showport [&lt;network port&gt;]</b></dt> 
<dd>Show information about a port. If no port is given, all ports are displayed.</dd> 
<dt><b>showshortport [&lt;network port&gt;]</b></dt> 
<dd>Show information about a port, each port on one line. If no port is given, all ports are displayed. This can produce very wide output.</dd> 
<dt><b>help</b></dt> 
<dd>Display a short list and summary of commands.</dd> 
<dt><b>exit</b></dt> 
<dd>Disconnect from the control port.</dd> 
<dt><b>yaml</b></dt> 
<dd>Go into yaml output mode. See YAML MODES below.</dd> 
<dt><b>version</b></dt> 
<dd>Display the version of this program.</dd> 
<dt><b>monitor &lt;type&gt; &lt;network port&gt;</b></dt> 
<dd>Display all the input for a given port on the calling control port. Only one direction may be monitored at a time. The type field may be <i>tcp</i> or <i>term</i> and specifies whether to monitor data from the network port or from the serial port Note that data monitoring is best effort, if the controller port cannot keep up the data will be silently dropped. A controller may only monitor one thing and a port may only be monitored by one controller.</dd> 
<dt><b>monitor stop</b></dt> 
<dd>Stop the current monitor.</dd> 
<dt><b>disconnect &lt;network port&gt;</b></dt> 
<dd>Disconnect the tcp connection on the port.</dd> 
<dt><b>setporttimeout &lt;network port&gt; &lt;timeout&gt;</b></dt> 
<dd>Set the amount of time in seconds before the port connection will be shut down if no activity has been seen on the port.</dd> 
<dt><b>setportconfig &lt;network port&gt; &lt;config&gt;</b></dt> 
<dd>Set the port configuration as in the device configuration in the <b>/etc/ser2net/ser2net.yaml</b> file. If conflicting options are specified, the last option will be the one used. Note that these will not change until the port is disconnected and connected again. Options <i>300, 1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200</i> set the various baud rates. The following speed may be available if your system has the values defined and your hardware supports it: 230400, 460800, 500000, 576000, 921600, 1000000, 1152000, 1500000, 2000000, 2500000, 3000000, 3500000, 4000000. Parity, databits, and stopbits may be specified in the classical manner after the speed, as in 9600N81. This has the following format: <b>&lt;speed&gt;[N|E|O|M|S[5|6|7|8[1|2]]].</b> Setting serial options this way does not work on SOL, SOL has fixed N81 serial options. <i>EVEN, ODD, NONE (MARK and SPACE if supported)</i> set the parity. <i>1STOPBIT, 2STOPBITS</i> set the number of stop bits. <i>7DATABITS, 8DATABITS</i> set the number of data bits. <i>[-]XONXOFF</i> turns on (- off) XON/XOFF support. <i>[-]RTSCTS</i> turns on (- off) hardware flow control. <i>[-]LOCAL</i> ignores (- checks) the modem control lines (DCD, DTR, etc.)</dd> 
<dt><b>setportcontrol &lt;network port&gt; &lt;controls&gt;</b></dt> 
<dd>Modify dynamic port controls. These do not stay between connections. Controls are: <i>DTRHI, DTRLO</i> Turns on and off the DTR line. <i>RTSHI, RTSLO</i> Turns on and off the RTS line.</dd> 
<dt><b>setportenable &lt;network port&gt; &lt;enable state&gt;</b></dt> 
<dd>Sets the port operation state. Valid states are: <i>off</i> to shut the network port down, <i>raw</i> to enable the network port transfer all I/O as-is, <i>rawlp</i> to enable the network port input and device output without termios setting, and <i>telnet</i> to enable the network port is up run the telnet negotiation protocol on the port.</dd> 
<dt><b>reload</b></dt> 
<dd>Causes ser2net to reload its configuration. Any error output will come out in the output, along with going to syslog.</dd>
</dl> <h3>YAML MODES</h3>
<p>If the &quot;yaml&quot; command is issued, echo is turned off and all output is YAML compliant. The form is basically the same as the non-YAML output, with some minor adjustments to make it YAML compliant. In addition, all responses are in the form:</p>
<p> <br/> %YAML 1.1 <br/> --- <br/> response: <br/> &lt;response info here&gt; <br/> ...</p>
<p>If there is an error, it is returned in the response with the &quot;error&quot; key. If the command succeeded, no &quot;error&quot; key will be present in the response mapping. The &quot;...&quot; will be at the end of all responses.</p>
<p>The following commands are available in yaml output mode: exit, version, showport, disconnect, setporttimeout, setportenable, setportcontrol, reload,</p>
<p>If &quot;%YAML&quot; is seen in the input, YAML input and output modes are activated, echo is disabled, and all input is expected to be in the form:</p>
<p> <br/> --- <br/> command: <br/> name: &lt;command name&gt; <br/> id: &lt;optional id&gt; <br/> parms: [ parm1 [, parm2 [...]]] <br/> ...</p>
<p>The id is optional and will just be returned in the response. The parms are optional, too, unless the command requires them. Extra parms are ignored, along with unknown keys in the main mapping.</p>
<p>Note that you have to deal with the &quot;-&gt;&quot; that is issued when the connection is made, before going into YAML mode, YAML doesn't handle that well.</p>
<p>In YAML output mode, you will get asynchronous reports of connections and disconnections in the form:</p>
<p> <br/> %YAML 1.1 <br/> --- <br/> new connection: <br/> name: !!str 'con1' <br/> remaddr: !!str 'ipv6,::1,59072' <br/> ...</p>
<p> <br/> %YAML 1.1 <br/> --- <br/> disconnect: <br/> name: !!str 'con1' <br/> remaddr: !!str 'ipv6,::1,59072' <br/> ...</p> <h2>CONFIGURATION</h2>
<p>Configuration is accomplished through the file <b>/etc/ser2net/ser2net.yaml</b>. A file with another name or path may be specified using the <i>-c</i> option.</p>
<p>The yaml configuration file is described in ser2net.yaml(5)</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>If ser2net receives a SIGHUP, it will reread it configuration file and make the appropriate changes. If an in use connection is changed or deleted, the actual change will not occur until the port is disconnected, except that if you disable a connection it will kick the users off. <p>ser2net uses the name (the connection alias) of the connection to tell if it is new, changed or deleted. If the new configuration file has a connection with the same name, it is treated as a change.</p> <p>This has some unusual interactions with connections that allow more than one simultaneous connection. It works just like the other port, but the accepter is disabled and new connections will not be accepted until all the existing connections are closed.</p>  </dd>
</dl> <h2>ERRORS</h2>
<p>All error output after startup goes to syslog, not standard output, unless you use the -d option.</p>
 <h2>FILES</h2>
<p>/etc/ser2net/ser2net.yaml, /etc/ser2net/ser2net.key, /etc/ser2net/ser2net.crt, /usr/share/ser2net</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-telnet/">telnet</a>(1), ser2net.yaml(5), <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
