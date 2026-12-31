---

title: "tcpreen(1)"
name: "tcpreen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpreen/"
description: "tcpreen – TCP stream monitoring tool"
---

<p>tcpreen – TCP stream monitoring tool</p> <h2>SYNOPSIS</h2>
<pre><code>tcpreen [-cdflnqv] [-b maxbytes] [ -f format] [-F maxclients] [-m maxconnect] [ -o logfile] [-u user] [-a bindaddress] [ -s servername] [-p proto1/proto2] serverport [localport]</code></pre><h2>DESCRIPTON</h2>
<p><b>TCPreen</b> monitors and let the user analyse data transmitted between clients and servers via TCP connections. It focuses on the data stream and operates at the software layer, not on lower level transmission protocols as a packet sniffers do.</p>
<p>It works like a bridge between a server and clients that communicates through TCP sessions, and can display or save data that is sent either way.</p>
<p>In standard mode, <b>TCPreen</b> opens a listening socket (on port <b>localport</b> which is dynamically allocated by default), and waits until a client connects to it. Then, it connects to the server (on port <b>serverport</b>) and forwards data between each hosts until the session is closed by either side.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a interface</b>, <b>--accept interface</b> or <b>--bind interface</b></dt> 
<dd>Specify an interface that will be used to listen for client connections. By default, all network interfaces are used.  </dd> 
<dt><b>-b bytecount</b> or <b>--bytes bytecount</b></dt> 
<dd>Limit the length of a TCP session to <b>bytecount</b> bytes. If a session exceeds this quantity, it will be closed on the next data packet boundary.  </dd> 
<dt><b>-c</b> or <b>--connect</b></dt> 
<dd>Connect to the specified client instead of waiting for the client to connect. This is meant for expert users who know what they are doing only. If no hostname is specified, TCPreen will try to connect to the local host. <p>Use <b>-a address</b> to specify the client address to connect to.</p>  </dd> 
<dt><b>-d</b> or <b>--daemon</b></dt> 
<dd>Turn on <i>daemon mode</i>. When this option is selected, <b>TCPreen</b> will run in the background and send informations to <b>syslog</b> instead of the console. This enables <i>quiet mode</i> and <i>multiple clients mode</i> automatically. <p>You will probably want to use option -F as well.</p> <p><b>NOTE</b>: if you turn this feature on, log files will be created from the <b>root</b> directory, not from the current one. See <i><a href="/docs/linux/man/3-daemon/">daemon</a></i>(3) for more details.</p>  </dd> 
<dt><b>-f logformat</b> or <b>--format logformat</b></dt> 
<dd>Selects a format for output. Supported formats includes: <b>C</b> (C source strings-like encoding), <b>hex</b> (hexadecimal data dump), <b>count</b> (write quantities of data), <b>null</b> (only displays new connections addresses), <b>password</b> (basic password capture, unfinished yet), <b>raw</b> (write data as is, even if it is not 7-bit clean), <b>strip</b> (replace non printable characters with dots).  </dd> 
<dt><b>-F nproc</b> or <b>--fork nproc</b></dt> 
<dd>Specifies the maximum number of sessions that can be treated at the same time. By default, only one session is allowed at a time not so as to keep the program output easy to read.  </dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display some help and exit.  </dd> 
<dt><b>-l</b> or <b>--listen</b></dt> 
<dd>Listen for the &quot;server&quot; instead of connecting to it. This can be used by advanced users to run a human brain-powered server by telnet-ing to <b>TCPreen server</b> address. An optionnal listening interface address can be specified.  </dd> 
<dt><b>-m conn_num</b> or <b>--maxconn conn_num</b></dt> 
<dd>Handle <b>conn_num</b> consecutive client connections before exiting. When this option is not used, the program will run forever (until interrupted).  </dd> 
<dt><b>-n</b> or <b>--numeric</b></dt> 
<dd>Disable reverse DNS lookup and service name resolution. Node names and port numbers will appear in numeric form. This option will speed up connections a little.  </dd> 
<dt><b>-o logfile</b> or <b>--output logfile</b></dt> 
<dd>Save data to file <b>logfile</b>. If it already exists, it will be overwritten. &quot;-&quot; is used for <i>stdout</i>. <p>Multiple log files can be used (with different formats). For example:</p> <p>tcpreen -f hex -o hexafile.log -f C -o file.log smtp</p> <p>will save <i>hexafile.log</i> in hexadecimal and <i>file.log</i> in C encoding.</p>  </dd> 
<dt><b>-p</b> or <b>--protocol</b></dt> 
<dd>Specifies which network protocol(s) is/are going to be used. If a single protocol name is specified, it will be used both ways. Two different protocols can be used on each side by separating them with a slash like this: 'tcp/tcp6'. The first protocol will then be used to communicate with the server, the last one will be used to exchange data with the client. <p>The following protocols are currently recognized: <b>tcp</b> (TCP over IPv4), <b>tcp6</b> (TCP over IPv6) and <b>unix</b> or <b>local</b> (Unix interprocess streams). By default, <b>tcp</b> is used.</p>   </dd> 
<dt><b>-q</b> or <b>--quiet</b></dt> 
<dd>Turn on <i>quiet mode</i>: Do not write anything on the standard output (<i>stdout</i>).  </dd> 
<dt><b>-s hostname</b> or <b>--server hostname</b></dt> 
<dd>Connect to the specified server instead of the local host which is used by default.  </dd> 
<dt><b>-u user</b> or <b>--user user</b></dt> 
<dd>When run as super-user, drop privilege and set UID to that of <b>user</b> (it must be a valid username). That is highly recommended if <b>tcpreen</b> is to be bound to a reserved port, which only root can bind on Unix systems. <p>You must be root to use this option.</p>  </dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Increase program verbosity. This can be cumulated.  </dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Display program version and license and exit.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>These are common problems:</p>
<p>Nothing happens:</p>
<p>The client is communicating with the server correctly, but TCPreen stays quiet. Make sure you told the client to connect to TCPreen address rather than the actual server address.</p><p>Make sure you have enabled verbose mode.</p>
<p>Strange port names:</p><p>Have a look at <i>/etc/services</i> and you will realize what this means. Alternatively, you may want to use <b>-n</b>.</p> <h2>SECURITY</h2>
<p><b>tcpreen</b> requires <i>root</i> privileges to be bound to a reserved TCP port (under 1024). If you really need to do so, you may run <b>tcpreen</b> Set-UID <i>root</i>. In such circumstances, you must ensure that only trustworthy users can run <b>tcpreen</b>, as it could be used to divert traffic to <b>any</b> reserved ports on the system.</p>
<p><b>tcpreen</b> will automatically drop privileges as soon as it has allocated its listening socket(s) to limit exposure. Log files are always created with the default permission of the current user.</p>
<p>Care should be taken when using <b>tcpreen</b> as it could be used to access your network or system from the outside (that is why it will normally refuse to run as root).</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nc/">nc</a>(1), <a href="/docs/linux/man/1-nc6/">nc6</a>(1), <a href="/docs/linux/man/1-tcpflow/">tcpflow</a>(1), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), tethereal(1)</p>
 <h2>AUTHOR</h2>
<p>Remi Denis-Courmont &lt;rdenis at simphalempin.com&gt;</p>
<p>$Id: tcpreen.1 178 2006-03-18 18:10:23Z remi $</p>
<p>http://www.simphalempin.com/dev/tcpreen/</p>
