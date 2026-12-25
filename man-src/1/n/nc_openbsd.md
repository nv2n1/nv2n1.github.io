---

title: "nc_openbsd(1)"
name: "nc_openbsd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nc_openbsd/"
description: "nc – arbitrary TCP and UDP connections and listens"
---

<p><code>nc</code> – arbitrary TCP and UDP connections and listens</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nc</code></td> <td>[<code>-46bCDdFhklNnrStUuvZz</code>] [<code>-I</code> <var>length</var>] [<code>-i</code> <var>interval</var>] [<code>-M</code> <var>ttl</var>] [<code>-m</code> <var>minttl</var>] [<code>-O</code> <var>length</var>] [<code>-P</code> <var>proxy_username</var>] [<code>-p</code> <var>source_port</var>] [<code>-q</code> <var>seconds</var>] [<code>-s</code> <var>sourceaddr</var>] [<code>-T</code> <var>keyword</var>] [<code>-V</code> <var>rtable</var>] [<code>-W</code> <var>recvlimit</var>] [<code>-w</code> <var>timeout</var>] [<code>-X</code> <var>proxy_protocol</var>] [<code>-x</code> <var>proxy_address</var>[:<var>port</var>]] [<var>destination</var>] [<var>port</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>nc</code> (or <code>netcat</code>) utility is used for just about anything under the sun involving TCP, UDP, or UNIX-domain sockets. It can open TCP connections, send UDP packets, listen on arbitrary TCP and UDP ports, do port scanning, and deal with both IPv4 and IPv6. Unlike <a href="/docs/linux/man/1-telnet/">telnet</a>(1), <code>nc</code> scripts nicely, and separates error messages onto standard error instead of sending them to standard output, as <a href="/docs/linux/man/1-telnet/">telnet</a>(1) does with some.</p>
<p>Common uses include:</p>

<ul> <li>simple TCP proxies</li> <li>shell-script based HTTP clients and servers</li> <li>network daemon testing</li> <li>a SOCKS or HTTP ProxyCommand for <a href="/docs/linux/man/1-ssh/">ssh</a>(1)</li> <li>and much, much more</li>
</ul>
<p>The options are as follows:</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Use IPv4 addresses only.</dd> 
<dt><code>-6</code></dt> 
<dd>Use IPv6 addresses only.</dd> 
<dt><code>-b</code></dt> 
<dd>Allow broadcast.</dd> 
<dt><code>-C</code></dt> 
<dd>Send CRLF as line-ending. Each line feed (LF) character from the input data is translated into CR+LF before being written to the socket. Line feed characters that are already preceded with a carriage return (CR) are not translated. Received data is not affected.</dd> 
<dt><code>-D</code></dt> 
<dd>Enable debugging on the socket.</dd> 
<dt><code>-d</code></dt> 
<dd>Do not attempt to read from stdin.</dd> 
<dt><code>-F</code></dt> 
<dd>Pass the first connected socket using <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) to stdout and exit. This is useful in conjunction with <code>-X</code> to have <code>nc</code> perform connection setup with a proxy but then leave the rest of the connection to another program (e.g. <a href="/docs/linux/man/1-ssh/">ssh</a>(1) using the <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) <code>ProxyUseFdpass</code> option). Cannot be used with <code>-U</code>.</dd> 
<dt><code>-h</code></dt> 
<dd>Print out the <code>nc</code> help text and exit.</dd> 
<dt><code>-I</code> <var>length</var></dt> 
<dd>Specify the size of the TCP receive buffer.</dd> 
<dt><code>-i</code> <var>interval</var></dt> 
<dd>Sleep for <var>interval</var> seconds between lines of text sent and received. Also causes a delay time between connections to multiple ports.</dd> 
<dt><code>-k</code></dt> 
<dd>When a connection is completed, listen for another one. Requires <code>-l</code>. When used together with the <code>-u</code> option, the server socket is not connected and it can receive UDP datagrams from multiple hosts.</dd> 
<dt><code>-l</code></dt> 
<dd>Listen for an incoming connection rather than initiating a connection to a remote host. The <var>destination</var> and <var>port</var> to listen on can be specified either as non-optional arguments, or with options <code>-s</code> and <code>-p</code> respectively. Cannot be used together with <code>-x</code> or <code>-z</code>. Additionally, any timeouts specified with the <code>-w</code> option are ignored.</dd> 
<dt><code>-M</code> <var>ttl</var></dt> 
<dd>Set the TTL / hop limit of outgoing packets.</dd> 
<dt><code>-m</code> <var>minttl</var></dt> 
<dd>Ask the kernel to drop incoming packets whose TTL / hop limit is under <var>minttl</var>.</dd> 
<dt><code>-N</code></dt> 
<dd><a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) the network socket after EOF on the input. Some servers require this to finish their work.</dd> 
<dt><code>-n</code></dt> 
<dd>Do not perform domain name resolution. If a name cannot be resolved without DNS, an error will be reported.</dd> 
<dt><code>-O</code> <var>length</var></dt> 
<dd>Specify the size of the TCP send buffer.</dd> 
<dt><code>-P</code> <var>proxy_username</var></dt> 
<dd>Specifies a username to present to a proxy server that requires authentication. If no username is specified then authentication will not be attempted. Proxy authentication is only supported for HTTP CONNECT proxies at present.</dd> 
<dt><code>-p</code> <var>source_port</var></dt> 
<dd>Specify the source port <code>nc</code> should use, subject to privilege restrictions and availability.</dd> 
<dt><code>-q</code> <var>seconds</var></dt> 
<dd>after EOF on stdin, wait the specified number of <var>seconds</var> and then quit. If <var>seconds</var> is negative, wait forever (default). Specifying a non-negative <var>seconds</var> implies <code>-N</code>.</dd> 
<dt><code>-r</code></dt> 
<dd>Choose source and/or destination ports randomly instead of sequentially within a range or in the order that the system assigns them.</dd> 
<dt><code>-S</code></dt> 
<dd>Enable the RFC 2385 TCP MD5 signature option.</dd> 
<dt><code>-s</code> <var>sourceaddr</var></dt> 
<dd>Set the source address to send packets from, which is useful on machines with multiple interfaces. For UNIX-domain datagram sockets, specifies the local temporary socket file to create and use so that datagrams can be received. Cannot be used together with <code>-x</code>.</dd> 
<dt><code>-T</code> <var>keyword</var></dt> 
<dd>Change the IPv4 TOS/IPv6 traffic class value. <var>keyword</var> may be one of <code>critical</code>, <code>inetcontrol</code>, <code>lowcost</code>, <code>lowdelay</code>, <code>netcontrol</code>, <code>throughput</code>, <code>reliability</code>, or one of the DiffServ Code Points: <code>ef</code>, <code>af11</code> ... <code>af43</code>, <code>cs0</code> ... <code>cs7</code>; or a number in either hex or decimal.</dd> 
<dt><code>-t</code></dt> 
<dd>Send RFC 854 DON'T and WON'T responses to RFC 854 DO and WILL requests. This makes it possible to use <code>nc</code> to script telnet sessions.</dd> 
<dt><code>-U</code></dt> 
<dd>Use UNIX-domain sockets. Cannot be used together with <code>-F</code> or <code>-x</code>. On Linux, if the name starts with an at symbol (`@') it is read as an abstract namespace socket: the leading `@' is replaced with a <b>NUL</b> byte before binding or connecting. For details, see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7).</dd> 
<dt><code>-u</code></dt> 
<dd>Use UDP instead of TCP. Cannot be used together with <code>-x</code>. For UNIX-domain sockets, use a datagram socket instead of a stream socket. If a UNIX-domain socket is used, a temporary receiving socket is created in /tmp unless the <code>-s</code> flag is given.</dd> 
<dt><code>-V</code> <var>rtable</var></dt> 
<dd>Set the routing table to be used.</dd> 
<dt><code>-v</code></dt> 
<dd>Produce more verbose output.</dd> 
<dt><code>-W</code> <var>recvlimit</var></dt> 
<dd>Terminate after receiving <var>recvlimit</var> packets from the network.</dd> 
<dt><code>-w</code> <var>timeout</var></dt> 
<dd>Connections which cannot be established or are idle timeout after <var>timeout</var> seconds. The <code>-w</code> flag has no effect on the <code>-l</code> option, i.e. <code>nc</code> will listen forever for a connection, with or without the <code>-w</code> flag. The default is no timeout.</dd> 
<dt><code>-X</code> <var>proxy_protocol</var></dt> 
<dd>Use <var>proxy_protocol</var> when talking to the proxy server. Supported protocols are <code>4</code> (SOCKS v.4), <code>4A</code> (SOCKS v.4A), <code>5</code> (SOCKS v.5) and <code>connect</code> (HTTPS proxy). If the protocol is not specified, SOCKS version 5 is used. Note that the SOCKS v.4 protocol is very limited and can only be used when the destination host can be resolved to an IPv4 address. The other protocols pass the destination as a string to be interpreted by the remote proxy and do not have this limitation.</dd> 
<dt><code>-x</code> <var>proxy_address</var>[:<var>port</var>]</dt> 
<dd>Connect to <var>destination</var> using a proxy at <var>proxy_address</var> and <var>port</var>. If <var>port</var> is not specified, the well-known port for the proxy protocol is used (1080 for SOCKS, 3128 for HTTPS). An IPv6 address can be specified unambiguously by enclosing <var>proxy_address</var> in square brackets. A proxy cannot be used with any of the options <code>-lsuU</code>.</dd> 
<dt><code>-Z</code></dt> 
<dd>DCCP mode.</dd> 
<dt><code>-z</code></dt> 
<dd>Only scan for listening daemons, without sending any data to them. Cannot be used together with <code>-l</code>.</dd>
</dl>
<p><var>destination</var> can be a numerical IP address or a symbolic hostname (unless the <code>-n</code> option is given). In general, a destination must be specified, unless the <code>-l</code> option is given (in which case the local host is used). For UNIX-domain sockets, a destination is required and is the socket path to connect to (or listen on if the <code>-l</code> option is given).</p>
<p><var>port</var> can be specified as a numeric port number or as a service name. Port ranges may be specified as numeric port numbers of the form <var>nn</var>-<var>mm</var>. In general, a destination port must be specified, unless the <code>-U</code> option is given. For some options, the value 0 requests that the system choose a port number.</p> <h2>CLIENT/SERVER MODEL</h2>
<p>It is quite simple to build a very basic client/server model using <code>nc</code>. On one console, start <code>nc</code> listening on a specific port for a connection. For example:</p>

<p><code>$ nc -l 1234</code></p>
<p><code>nc</code> is now listening on port 1234 for a connection. On a second console (or a second machine), connect to the machine and port being listened on:</p>

<p><code>$ nc -N 127.0.0.1 1234</code></p>
<p>There should now be a connection between the ports. Anything typed at the second console will be concatenated to the first, and vice-versa. After the connection has been set up, <code>nc</code> does not really care which side is being used as a ‘server’ and which side is being used as a ‘client’. The connection may be terminated using an <code>EOF</code> (‘^D’), as the <code>-N</code> flag was given.</p>
<p>There is no <code>-c</code> or <code>-e</code> option in this netcat, but you still can execute a command after connection being established by redirecting file descriptors. Be cautious here because opening a port and let anyone connected execute arbitrary command on your site is DANGEROUS. If you really need to do this, here is an example:</p>
<p>On ‘server’ side:</p>

<p><code>$ rm -f /tmp/f; mkfifo /tmp/f</code></p>
<p><code>$ cat /tmp/f | /bin/sh -i 2&gt;&amp;1 | nc -l 127.0.0.1 1234 &gt; /tmp/f</code></p>
<p>On ‘client’ side:</p>

<p><code>$ nc host.example.com 1234</code></p>
<p><code>$ (shell prompt from host.example.com)</code></p>
<p>By doing this, you create a fifo at /tmp/f and make nc listen at port 1234 of address 127.0.0.1 on ‘server’ side, when a ‘client’ establishes a connection successfully to that port, /bin/sh gets executed on ‘server’ side and the shell prompt is given to ‘client’ side.</p>
<p>When connection is terminated, <code>nc</code> quits as well. Use <code>-k</code> if you want it keep listening, but if the command quits this option won't restart it or keep <code>nc</code> running. Also don't forget to remove the file descriptor once you don't need it anymore:</p>

<p><code>$ rm -f /tmp/f</code></p> <h2>DATA TRANSFER</h2>
<p>The example in the previous section can be expanded to build a basic data transfer model. Any information input into one end of the connection will be output to the other end, and input and output can be easily captured in order to emulate file transfer.</p>
<p>Start by using <code>nc</code> to listen on a specific port, with output captured into a file:</p>

<p><code>$ nc -l 1234 &gt; filename.out</code></p>
<p>Using a second machine, connect to the listening <code>nc</code> process, feeding it the file which is to be transferred:</p>

<p><code>$ nc -N host.example.com 1234 &lt; filename.in</code></p>
<p>After the file has been transferred, the connection will close automatically.</p> <h2>TALKING TO SERVERS</h2>
<p>It is sometimes useful to talk to servers “by hand” rather than through a user interface. It can aid in troubleshooting, when it might be necessary to verify what data a server is sending in response to commands issued by the client. For example, to retrieve the home page of a web site:</p> <pre>$ printf &quot;GET / HTTP/1.0\r\n\r\n&quot; | nc host.example.com 80</pre> <p>Note that this also displays the headers sent by the web server. They can be filtered, using a tool such as <a href="/docs/linux/man/1-sed/">sed</a>(1), if necessary.</p>
<p>More complicated examples can be built up when the user knows the format of requests required by the server. As another example, an email may be submitted to an SMTP server using:</p> <pre>$ nc [-C] localhost 25 &lt;&lt; EOF
HELO host.example.com
MAIL FROM:&lt;user@host.example.com&gt;
RCPT TO:&lt;user2@host.example.com&gt;
DATA
Body of email.
.
QUIT
EOF</pre> <h2>PORT SCANNING</h2>
<p>It may be useful to know which ports are open and running services on a target machine. The <code>-z</code> flag can be used to tell <code>nc</code> to report open ports, rather than initiate a connection. Usually it's useful to turn on verbose output to stderr by use this option in conjunction with <code>-v</code> option.</p>
<p>For example:</p> <pre>$ nc -zv host.example.com 20-30
Connection to host.example.com 22 port [tcp/ssh] succeeded!
Connection to host.example.com 25 port [tcp/smtp] succeeded!</pre> <p>The port range was specified to limit the search to ports 20 - 30, and is scanned by increasing order (unless the <code>-r</code> flag is set).</p>
<p>You can also specify a list of ports to scan, for example:</p> <pre>$ nc -zv host.example.com http 20 22-23
nc: connect to host.example.com 80 (tcp) failed: Connection refused
nc: connect to host.example.com 20 (tcp) failed: Connection refused
Connection to host.example.com port [tcp/ssh] succeeded!
nc: connect to host.example.com 23 (tcp) failed: Connection refused</pre> <p>The ports are scanned by the order you given (unless the <code>-r</code> flag is set).</p>
<p>Alternatively, it might be useful to know which server software is running, and which versions. This information is often contained within the greeting banners. In order to retrieve these, it is necessary to first make a connection, and then break the connection when the banner has been retrieved. This can be accomplished by specifying a small timeout with the <code>-w</code> flag, or perhaps by issuing a &quot;<code>QUIT</code>&quot; command to the server:</p> <pre>$ echo &quot;QUIT&quot; | nc host.example.com 20-30
SSH-1.99-OpenSSH_3.6.1p2
Protocol mismatch.
220 host.example.com IMS SMTP Receiver Version 0.84 Ready</pre> <h2>EXAMPLES</h2>
<p>Open a TCP connection to port 42 of host.example.com, using port 31337 as the source port, with a timeout of 5 seconds:</p>

<p><code>$ nc -p 31337 -w 5 host.example.com 42</code></p>
<p>Open a UDP connection to port 53 of host.example.com:</p>

<p><code>$ nc -u host.example.com 53</code></p>
<p>Open a TCP connection to port 42 of host.example.com using 10.1.2.3 as the IP for the local end of the connection:</p>

<p><code>$ nc -s 10.1.2.3 host.example.com 42</code></p>
<p>Create and listen on a UNIX-domain stream socket:</p>

<p><code>$ nc -lU /var/tmp/dsocket</code></p>
<p>Connect to port 42 of host.example.com via an HTTP proxy at 10.2.3.4, port 8080. This example could also be used by <a href="/docs/linux/man/1-ssh/">ssh</a>(1); see the <code>ProxyCommand</code> directive in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information.</p>

<p><code>$ nc -x10.2.3.4:8080 -Xconnect host.example.com 42</code></p>
<p>The same example again, this time enabling proxy authentication with username “ruser” if the proxy requires it:</p>

<p><code>$ nc -x10.2.3.4:8080 -Xconnect -Pruser host.example.com 42</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cat/">cat</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1)</p> <h2>AUTHORS</h2>
<p>Original implementation by *Hobbit* &lt;<a href="mailto:hobbit@avian.org">hobbit@avian.org</a>&gt;. <br/> Rewritten with IPv6 support by <br/> Eric Jackson &lt;<a href="mailto:ericj@monkey.org">ericj@monkey.org</a>&gt;. <br/> Modified for Debian port by Aron Xu ⟨aron@debian.org⟩.</p> <h2>CAVEATS</h2>
<p>UDP port scans using the <code>-uz</code> combination of flags will always report success irrespective of the target machine's state. However, in conjunction with a traffic sniffer either on the target machine or an intermediary device, the <code>-uz</code> combination could be useful for communications diagnostics. Note that the amount of UDP traffic generated may be limited either due to hardware resources and/or configuration settings.</p>
