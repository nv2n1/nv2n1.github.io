---

title: "ncat(1)"
name: "ncat"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncat/"
description: "ncat – Concatenate and redirect sockets"
---

<p>ncat – Concatenate and redirect sockets</p> <h2>SYNOPSIS</h2>
<pre><code>ncat [OPTIONS...] [hostname] [port]</code></pre><h2>DESCRIPTION</h2>
<p>Ncat is a feature-packed networking utility which reads and writes data across networks from the command line. Ncat was written for the Nmap Project and is the culmination of the currently splintered family of Netcat incarnations. It is designed to be a reliable back-end tool to instantly provide network connectivity to other applications and users. Ncat will not only work with IPv4 and IPv6 but provides the user with a virtually limitless number of potential uses.</p>
<p>Among Ncat's vast number of features there is the ability to chain Ncats together; redirection of TCP, UDP, and SCTP ports to other sites; SSL support; and proxy connections via SOCKS4, SOCKS5 or HTTP proxies (with optional proxy authentication as well). Some general principles apply to most applications and thus give you the capability of instantly adding networking support to software that would normally never support it.</p> <h2>OPTIONS SUMMARY</h2> <pre>Ncat 7.99 ( https://nmap.org/ncat )
Usage: ncat [options] [hostname] [port]
Options taking a time assume seconds. Append 'ms' for milliseconds,
's' for seconds, 'm' for minutes, or 'h' for hours (e.g. 500ms).
  -4                         Use IPv4 only
  -6                         Use IPv6 only
  -U, --unixsock             Use Unix domain sockets only
      --vsock                Use vsock sockets only
  -C, --crlf                 Use CRLF for EOL sequence
  -c, --sh-exec &lt;command&gt;    Executes the given command via /bin/sh
  -e, --exec &lt;command&gt;       Executes the given command
      --lua-exec &lt;filename&gt;  Executes the given Lua script
  -g hop1[,hop2,...]         Loose source routing hop points (8 max)
  -G &lt;n&gt;                     Loose source routing hop pointer (4, 8, 12, ...)
  -m, --max-conns &lt;n&gt;        Maximum &lt;n&gt; simultaneous connections
  -h, --help                 Display this help screen
  -d, --delay &lt;time&gt;         Wait between read/writes
  -o, --output &lt;filename&gt;    Dump session data to a file
  -x, --hex-dump &lt;filename&gt;  Dump session data as hex to a file
  -i, --idle-timeout &lt;time&gt;  Idle read/write timeout
  -p, --source-port port     Specify source port to use
  -s, --source addr          Specify source address to use (doesn't affect -l)
  -l, --listen               Bind and listen for incoming connections
  -k, --keep-open            Accept multiple connections in listen mode
  -n, --nodns                Do not resolve hostnames via DNS
  -t, --telnet               Answer Telnet negotiations
  -u, --udp                  Use UDP instead of default TCP
      --sctp                 Use SCTP instead of default TCP
  -v, --verbose              Set verbosity level (can be used several times)
  -w, --wait &lt;time&gt;          Connect timeout
  -z                         Zero-I/O mode, report connection status only
      --append-output        Append rather than clobber specified output files
      --send-only            Only send data, ignoring received; quit on EOF
      --recv-only            Only receive data, never send anything
      --no-shutdown          Continue half-duplex when receiving EOF on stdin
  -q &lt;time&gt;                  After EOF on stdin, wait &lt;time&gt; then quit.
      --allow                Allow only given hosts to connect to Ncat
      --allowfile            A file of hosts allowed to connect to Ncat
      --deny                 Deny given hosts from connecting to Ncat
      --denyfile             A file of hosts denied from connecting to Ncat
      --broker               Enable Ncat's connection brokering mode
      --chat                 Start a simple Ncat chat server
      --proxy &lt;addr[:port]&gt;  Specify address of host to proxy through
      --proxy-type &lt;type&gt;    Specify proxy type (&quot;http&quot;, &quot;socks4&quot;, &quot;socks5&quot;)
      --proxy-auth &lt;auth&gt;    Authenticate with HTTP or SOCKS proxy server
      --proxy-dns &lt;type&gt;     Specify where to resolve proxy destination
      --ssl                  Connect or listen with SSL
      --ssl-cert             Specify SSL certificate file (PEM) for listening
      --ssl-key              Specify SSL private key (PEM) for listening
      --ssl-verify           Verify trust and domain name of certificates
      --ssl-trustfile        PEM file containing trusted SSL certificates
      --ssl-ciphers          Cipherlist containing SSL ciphers to use
      --ssl-servername       Request distinct server name (SNI)
      --ssl-alpn             ALPN protocol list to use
      --version              Display Ncat's version information and exit
See the ncat(1) manpage for full options, descriptions and usage examples</pre>  <h2>CONNECT MODE AND LISTEN MODE</h2>
<p>Ncat operates in one of two primary modes: connect mode and listen mode. Other modes, such as the HTTP proxy server, act as special cases of these two. In connect mode, Ncat works as a client. In listen mode it is a server.</p>
<p>In connect mode, the <b></b><i>hostname</i> and <b></b><i>port</i> arguments tell what to connect to. <b></b><i>hostname</i> is required, and may be a hostname or IP address. If <b></b><i>port</i> is supplied, it must be a decimal port number. If omitted, it defaults to 31337.</p>
<p>In listen mode, <b></b><i>hostname</i> and <b></b><i>port</i> control the address the server will bind to. Both arguments are optional in listen mode. If <b></b><i>hostname</i> is omitted, it defaults to listening on all available addresses over IPv4 and IPv6. If <b></b><i>port</i> is omitted, it defaults to 31337.</p> <h2>PROTOCOL OPTIONS</h2>
<p><b>-4</b> (IPv4 only)</p>
<p>Force the use of IPv4 only.</p>
<p><b>-6</b> (IPv6 only)</p>
<p>Force the use of IPv6 only.</p>
<p><b>-U</b>, <b>--unixsock</b> (Use Unix domain sockets)</p>
<p>Use Unix domain sockets rather than network sockets. This option may be used on its own for stream sockets, or combined with <b>--udp</b> for datagram sockets. A description of <b>-U</b> mode is in the section called “UNIX DOMAIN SOCKETS”.</p>
<p><b>-u</b>, <b>--udp</b> (Use UDP)</p>
<p>Use UDP for the connection (the default is TCP).</p>
<p><b>--sctp</b> (Use SCTP)</p>
<p>Use SCTP for the connection (the default is TCP). SCTP support is implemented in TCP-compatible mode.</p>
<p><b>--vsock</b> (Use AF_VSOCK sockets)</p>
<p>Use AF_VSOCK sockets rather than the default TCP sockets (Linux only). This option may be used on its own for stream sockets or combined with <b>--udp</b> for datagram sockets. A description of <b>--vsock</b> mode is in the section called “AF_VSOCK SOCKETS”.</p> <h2>CONNECT MODE OPTIONS</h2>
<p><b>-g </b><b></b><i>hop1</i><b>[,</b><i>hop2</i>,...] (Loose source routing)</p>
<p>Sets hops for IPv4 loose source routing. You can use <b>-g</b> once with a comma-separated list of hops, use <b>-g</b> multiple times with single hops to build the list, or combine the two. Hops can be given as IP addresses or hostnames.</p>
<p><b>-G </b><b></b><i>ptr</i> (Set source routing pointer)</p>
<p>Sets the IPv4 source route “pointer” for use with <b>-g</b>. The argument must be a multiple of 4 and no more than 28. Not all operating systems support setting this pointer to anything other than four.</p>
<p><b>-p </b><b></b><i>port</i>, <b>--source-port </b><b></b><i>port</i> (Specify source port)</p>
<p>Set the port number for Ncat to bind to.</p>
<p><b>-s </b><b></b><i>host</i>, <b>--source </b><b></b><i>host</i> (Specify source address)</p>
<p>Set the address for Ncat to bind to.</p> <h2>LISTEN MODE OPTIONS</h2>
<p>See the section called “ACCESS CONTROL OPTIONS” for information on limiting the hosts that may connect to the listening Ncat process.</p>
<p><b>-l</b>, <b>--listen</b> (Listen for connections)</p>
<p>Listen for connections rather than connecting to a remote machine</p>
<p><b>-m </b><b></b><i>numconns</i>, <b>--max-conns </b><b></b><i>numconns</i> (Specify maximum number of connections)</p>
<p>The maximum number of simultaneous connections accepted by an Ncat instance. 100 is the default (60 on Windows).</p>
<p><b>-k</b>, <b>--keep-open</b> (Accept multiple connections, do not quit on socket EOF)</p>
<p>Normally a listening server accepts only one connection and then quits when the connection is closed. This option makes it accept multiple simultaneous connections and wait for more connections after they have all been closed. It must be combined with <b>--listen</b>. In this mode there is no way for Ncat to know when its network input is finished, so it will keep running until interrupted. This also means that it will never close its output stream, so any program reading from Ncat and looking for end-of-file will also hang.</p><p>In connect mode, the <b>-k</b> option has a different meaning: when the remote end of a TCP connection shuts down its side of the connection, Ncat will keep running and sending any available data. This was the default behavior in Ncat 7.95 and earlier, but it was changed to better align with existing netcat implementations. TCP is the only transport that supports this option in connect mode.</p> <p><b>--broker</b> (Connection brokering)</p>
<p>Allow multiple parties to connect to a centralised Ncat server and communicate with each other. Ncat can broker communication between systems that are behind a NAT or otherwise unable to directly connect. This option is used in conjunction with <b>--listen</b>, which causes the <b>--listen</b> port to have broker mode enabled.</p>
<p><b>--chat</b> (Ad-hoc “chat server”)</p>
<p>The <b>--chat</b> option enables chat mode, intended for the exchange of text between several users. In chat mode, connection brokering is turned on. Ncat prefixes each message received with an ID before relaying it to the other connections. The ID is unique for each connected client. This helps distinguish who sent what. Additionally, non-printing characters such as control characters are escaped to keep them from doing damage to a terminal.</p> <h2>SSL OPTIONS</h2>
<p><b>--ssl</b> (Use SSL)</p>
<p>In connect mode, this option transparently negotiates an SSL session with an SSL server to securely encrypt the connection. This is particularly handy for talking to SSL enabled HTTP servers, etc.</p><p>In server mode, this option listens for incoming SSL connections, rather than plain untunneled traffic.</p>
<p>In UDP mode, this option enables Datagram TLS (DTLS).</p> <p><b>--ssl-verify</b> (Verify server certificates)</p>
<p>In client mode, <b>--ssl-verify</b> is like <b>--ssl</b> except that it also requires verification of the server certificate. Ncat comes with a default set of trusted certificates in the file ca-bundle.crt. Some operating systems provide a default list of trusted certificates; these will also be used if available. Use <b>--ssl-trustfile</b> to give a custom list. Use <b>-v</b> one or more times to get details about verification failures. Ncat does not check for revoked certificates.</p><p>This option has no effect in server mode.</p> <p><b>--ssl-cert </b><b></b><i>certfile.pem</i> (Specify SSL certificate)</p>
<p>This option gives the location of a PEM-encoded certificate files used to authenticate the server (in listen mode) or the client (in connect mode). Use it in combination with <b>--ssl-key</b>.</p>
<p><b>--ssl-key </b><b></b><i>keyfile.pem</i> (Specify SSL private key)</p>
<p>This option gives the location of the PEM-encoded private key file that goes with the certificate named with <b>--ssl-cert</b>.</p>
<p><b>--ssl-trustfile </b><b></b><i>cert.pem</i> (List trusted certificates)</p>
<p>This option sets a list of certificates that are trusted for purposes of certificate verification. It has no effect unless combined with <b>--ssl-verify</b>. The argument to this option is the name of a PEM file containing trusted certificates. Typically, the file will contain certificates of certification authorities, though it may also contain server certificates directly. When this option is used, Ncat does not use its default certificates.</p>
<p><b>--ssl-ciphers </b><b></b><i>cipherlist</i> (Specify SSL ciphersuites)</p>
<p>This option sets the list of ciphersuites that Ncat will use when connecting to servers or when accepting SSL connections from clients. The syntax is described in the OpenSSL ciphers(1) man page, and defaults to ALL:!aNULL:!eNULL:!LOW:!EXP:!RC4:!MD5:@STRENGTH</p>
<p><b>--ssl-servername </b><b></b><i>name</i> (Request distinct server name)</p>
<p>In client mode, this option sets the TLS SNI (Server Name Indication) extension, which tells the server the name of the logical server Ncat is contacting. This is important when the target server hosts multiple virtual servers at a single underlying network address. If the option is not provided, the TLS SNI extension will be populated with the target server hostname.</p>
<p><b>--ssl-alpn </b><b></b><i>ALPN list</i> (Specify ALPN protocol list)</p>
<p>This option allows you to specify a comma-separated list of protocols to send via the Application-Layer Protocol Negotiation (ALPN) TLS extension. Not supported by all versions of OpenSSL.</p> <h2>PROXY OPTIONS</h2>
<p><b>--proxy </b><b></b><i>host</i><b>[:</b><i>port</i>] (Specify proxy address)</p>
<p>Requests proxying through <i>host</i>:<i>port</i>, using the protocol specified by <b>--proxy-type</b>.</p><p>If no port is specified, the proxy protocol's well-known port is used (1080 for SOCKS and 3128 for HTTP). When specifying an IPv6 HTTP proxy server using the IP address rather than the hostname, the square-bracket notation (for example [2001:db8::1]:8080) MUST be used to separate the port from the IPv6 address. If the proxy requires authentication, use <b>--proxy-auth</b>.</p> <p><b>--proxy-type </b><b></b><i>proto</i> (Specify proxy protocol)</p>
<p>In connect mode, this option requests the protocol <i>proto</i> to connect through the proxy host specified by <b>--proxy</b>. In listen mode, this option has Ncat act as a proxy server using the specified protocol.</p><p>The currently available protocols in connect mode are http (CONNECT), socks4 (SOCKSv4), and socks5 (SOCKSv5). The only server currently supported is http. If this option is not used, the default protocol is http.</p> <p><b>--proxy-auth </b><b></b><i>user</i><b>[:</b><i>pass</i>] (Specify proxy credentials)</p>
<p>In connect mode, gives the credentials that will be used to connect to the proxy server. In listen mode, gives the credentials that will be required of connecting clients. For use with <b>--proxy-type http</b> or <b>--proxy-type socks5</b>, the form should be username:password. For <b>--proxy-type socks4</b>, it should be a username only.</p><p>These credentials can be alternatively passed onto Ncat by setting environment variable <b>NCAT_PROXY_AUTH</b>, which reduces the risk of the credentials being captured in process logs. (Option <b>--proxy-auth</b> takes precedence.)</p> <p><b>--proxy-dns </b><b></b><i>type</i> (Specify where to resolve proxy destination)</p>
<p>In connect mode, it provides control over whether proxy destination hostnames are resolved by the remote proxy server or locally, by Ncat itself. Possible values for <i>type</i> are:</p><p>local - Hostnames are resolved locally on the Ncat host. Ncat exits with error if the hostname cannot be resolved.</p>
<p>remote - Hostnames are passed directly onto the remote proxy server. This is the default behavior.</p>
<p>both - Hostname resolution is first attempted on the Ncat host. Unresolvable hostnames are passed onto the remote proxy server.</p>
<p>none - Hostname resolution is completely disabled. Only a literal IPv4 or IPv6 address can be used as the proxy destination.</p>
<p>Local hostname resolution generally respects IP version specified with options <b>-4</b> or <b>-6</b>, except for SOCKS4, which is incompatible with IPv6.</p> <h2>COMMAND EXECUTION OPTIONS</h2>
<p><b>-e </b><b></b><i>command</i>, <b>--exec </b><b></b><i>command</i> (Execute command)</p>
<p>Execute the specified command after a connection has been established. The command must be specified as a full pathname. All input from the remote client will be sent to the application and responses sent back to the remote client over the socket, thus making your command-line application interactive over a socket. Combined with <b>--keep-open</b>, Ncat will handle multiple simultaneous connections to your specified port/application like inetd. Ncat will only accept a maximum, definable, number of simultaneous connections controlled by the <b>-m</b> option. By default this is set to 100 (60 on Windows).</p>
<p><b>-c </b><b></b><i>command</i>, <b>--sh-exec </b><b></b><i>command</i> (Execute command via sh)</p>
<p>Same as <b>-e</b>, except it tries to execute the command via /bin/sh. This means you don't have to specify the full path for the command, and shell facilities like environment variables are available.</p>
<p><b>--lua-exec </b><b></b><i>file</i> (Execute a .lua script)</p>
<p>Runs the specified file as a Lua script after a connection has been established, using a built-in interpreter. Both the script's standard input and the standard output are redirected to the connection data streams.</p>
<p>All exec options add the following variables to the child's environment:</p>
<p><b>NCAT_REMOTE_ADDR</b>, <b>NCAT_REMOTE_PORT</b></p>
<p>The IP address and port number of the remote host. In connect mode, it's the target's address; in listen mode, it's the client's address.</p>
<p><b>NCAT_LOCAL_ADDR</b>, <b>NCAT_LOCAL_PORT</b></p>
<p>The IP address and port number of the local end of the connection.</p>
<p><b>NCAT_PROTO</b></p>
<p>The protocol in use: one of TCP, UDP, and SCTP.</p> <h2>ACCESS CONTROL OPTIONS</h2>
<p><b>--allow </b><b></b><i>host</i><b>[,</b><i>host</i>,...] (Allow connections)</p>
<p>The list of hosts specified will be the only hosts allowed to connect to the Ncat process. All other connection attempts will be disconnected. In case of a conflict between <b>--allow</b> and <b>--deny</b>, <b>--allow</b> takes precedence. Host specifications follow the same syntax used by Nmap.</p>
<p><b>--allowfile </b><b></b><i>file</i> (Allow connections from file)</p>
<p>This has the same functionality as <b>--allow</b>, except that the allowed hosts are provided in a new-line delimited allow file, rather than directly on the command line.</p>
<p><b>--deny </b><b></b><i>host</i><b>[,</b><i>host</i>,...] (Deny connections)</p>
<p>Issue Ncat with a list of hosts that will not be allowed to connect to the listening Ncat process. Specified hosts will have their session silently terminated if they try to connect. In case of a conflict between <b>--allow</b> and <b>--deny</b>, <b>--allow</b> takes precedence. Host specifications follow the same syntax used by Nmap.</p>
<p><b>--denyfile </b><b></b><i>file</i> (Deny connections from file)</p>
<p>This is the same functionality as <b>--deny</b>, except that excluded hosts are provided in a new-line delimited deny file, rather than directly on the command line.</p> <h2>TIMING OPTIONS</h2>
<p>These options accept a time parameter. This is specified in seconds by default, though you can append ms, s, m, or h to the value to specify milliseconds, seconds, minutes, or hours.</p>
<p><b>-d </b><b></b><i>time</i>, <b>--delay </b><b></b><i>time</i> (Specify line delay)</p>
<p>Set the delay interval for lines sent. This effectively limits the number of lines that Ncat will send in the specified period. This may be useful for low-bandwidth sites, or have other uses such as coping with annoying <b>iptables --limit</b> options.</p>
<p><b>-i </b><b></b><i>time</i>, <b>--idle-timeout </b><b></b><i>time</i> (Specify idle timeout)</p>
<p>Set a fixed timeout for idle connections. If the idle timeout is reached, the connection is terminated.</p>
<p><b>-q </b><b></b><i>time</i> (Delay quit after EOF on stdin)</p>
<p>After EOF on stdin, wait the specified amount of time, then quit. If <i>time</i> is negative, wait forever. Ncat may still quit based on idle timeout or EOF on the socket.</p>
<p><b>-w </b><b></b><i>time</i>, <b>--wait </b><b></b><i>time</i> (Specify connect timeout)</p>
<p>Set a fixed timeout for connection attempts.</p> <h2>OUTPUT OPTIONS</h2>
<p><b>-o </b><b></b><i>file</i>, <b>--output </b><b></b><i>file</i> (Save session data)</p>
<p>Dump session data to a file</p>
<p><b>-x </b><b></b><i>file</i>, <b>--hex-dump </b><b></b><i>file</i> (Save session data in hex)</p>
<p>Dump session data in hex to a file.</p>
<p><b>--append-output</b> (Append output)</p>
<p>Issue Ncat with <b>--append-ouput</b> along with <b>-o</b> and/or <b>-x</b> and it will append the resulted output rather than truncating the specified output files.</p>
<p><b>-v</b>, <b>--verbose</b> (Be verbose)</p>
<p>Issue Ncat with <b>-v</b> and it will be verbose and display all kinds of useful connection based information. Use more than once (<b>-vv</b>, <b>-vvv</b>...) for greater verbosity.</p> <h2>MISC OPTIONS</h2>
<p><b>-C</b>, <b>--crlf</b> (Use CRLF as EOL)</p>
<p>This option tells Ncat to convert LF line endings to CRLF when taking input from standard input. This is useful for talking to some stringent servers directly from a terminal in one of the many common plain-text protocols that use CRLF for end-of-line.</p>
<p><b>-h</b>, <b>--help</b> (Help screen)</p>
<p>Displays a short help screen with common options and parameters, and then exits.</p>
<p><b>--recv-only</b> (Only receive data)</p>
<p>If this option is passed, Ncat will only receive data and will not try to send anything.</p>
<p><b>--send-only</b> (Only send data)</p>
<p>If this option is passed, then Ncat will only send data and will ignore anything received. This option also causes Ncat to close the network connection and terminate after EOF is received on standard input.</p>
<p><b>--no-shutdown</b> (Do not shutdown into half-duplex mode)</p>
<p>If this option is passed, Ncat will not invoke shutdown on a socket after seeing EOF on stdin. This is provided for backward-compatibility with OpenBSD netcat, which exhibits this behavior when executed with its '-d' option.</p>
<p><b>-n</b>, <b>--nodns</b> (Do not resolve hostnames)</p>
<p>Completely disable hostname resolution across all Ncat options, such as the destination, source address, source routing hops, and the proxy. All addresses must be specified numerically. (Note that resolution of proxy destinations is controlled separately via option <b>--proxy-dns</b>.)</p>
<p><b>-t</b>, <b>--telnet</b> (Answer Telnet negotiations)</p>
<p>Handle DO/DONT WILL/WONT Telnet negotiations. This makes it possible to script Telnet sessions with Ncat.</p>
<p><b>--version</b> (Display version)</p>
<p>Displays the Ncat version number and exits.</p> <h2>UNIX DOMAIN SOCKETS</h2>
<p>The <b>-U</b> option (same as <b>--unixsock</b>) causes Ncat to use Unix domain sockets rather than network sockets. Unix domain sockets exist as an entry in the filesystem. You must give the name of a socket to connect to or to listen on. For example, to make a connection,</p>
<p><b>ncat -U ~/unixsock</b></p>
<p>To listen on a socket:</p>
<p><b>ncat -l -U ~/unixsock</b></p>
<p>Listen mode will create the socket if it doesn't exist. The socket will continue to exist after the program ends.</p>
<p>Both stream and datagram domain sockets are supported. Use <b>-U</b> on its own for stream sockets, or combine it with <b>--udp</b> for datagram sockets. Datagram sockets require a source socket to connect from. By default, a source socket with a random filename will be created as needed, and deleted when the program ends. Use the <b>--source</b> with a path to use a source socket with a specific name.</p> <h2>AF_VSOCK SOCKETS</h2>
<p>The <b>--vsock</b> option causes Ncat to use AF_VSOCK sockets rather than network sockets. A CID must be given instead of a hostname or IP address. For example, to make a connection to the host,</p>
<p><b>ncat --vsock 2 1234</b></p>
<p>To listen on a socket:</p>
<p><b>ncat -l --vsock 1234</b></p>
<p>Both stream and datagram domain sockets are supported, but socket type availability depends on the hypervisor. Use <b>--vsock</b> on its own for stream sockets, or combine it with <b>--udp</b> for datagram sockets.</p> <h2>EXAMPLES</h2>
<p>Connect to example.org on TCP port 8080.</p>
<p><b>ncat example.org 8080</b></p>
<p>Listen for connections on TCP port 8080.</p>
<p><b>ncat -l 8080</b></p>
<p>Redirect TCP port 8080 on the local machine to host on port 80.</p>
<p><b>ncat --sh-exec &quot;ncat example.org 80&quot; -l 8080 --keep-open</b></p>
<p>Bind to TCP port 8081 and attach /bin/bash for the world to access freely.</p>
<p><b>ncat --exec &quot;/bin/bash&quot; -l 8081 --keep-open</b></p>
<p>Bind a shell to TCP port 8081, limit access to hosts on a local network, and limit the maximum number of simultaneous connections to 3.</p>
<p><b>ncat --exec &quot;/bin/bash&quot; --max-conns 3 --allow 192.168.0.0/24 -l 8081 --keep-open</b></p>
<p>Connect to smtphost:25 through a SOCKS4 server on port 1080.</p>
<p><b>ncat --proxy socks4host --proxy-type socks4 --proxy-auth joe smtphost 25</b></p>
<p>Connect to smtphost:25 through a SOCKS5 server on port 1080.</p>
<p><b>ncat --proxy socks5host --proxy-type socks5 --proxy-auth joe:secret smtphost 25</b></p>
<p>Create an HTTP proxy server on localhost port 8888.</p>
<p><b>ncat -l --proxy-type http localhost 8888</b></p>
<p>Send a file over TCP port 9899 from host2 (client) to host1 (server).</p>
<p>HOST1$ <b>ncat -l 9899 &gt; outputfile</b></p><p>HOST2$ <b>ncat HOST1 9899 &lt; inputfile</b></p> <p>Transfer in the other direction, turning Ncat into a “one file” server.</p>
<p>HOST1$ <b>ncat -l 9899 &lt; inputfile</b></p><p>HOST2$ <b>ncat HOST1 9899 &gt; outputfile</b></p> <h2>EXIT CODE</h2>
<p>The exit code reflects whether a connection was made and completed successfully. 0 means there was no error. 1 means there was a network error of some kind, for example “Connection refused” or “Connection reset”. 2 is reserved for all other errors, like an invalid option or a nonexistent file.</p> <h2>BUGS</h2>
<p>Like its authors, Ncat isn't perfect. But you can help make it better by sending bug reports or even writing patches. If Ncat doesn't behave the way you expect, first upgrade to the latest version available from <b>https://nmap.org</b>. If the problem persists, do some research to determine whether it has already been discovered and addressed. Try Googling the error message or browsing the nmap-dev archives at <b>https://seclists.org/</b>.</p>
<p>Read this full manual page as well. If nothing comes of this, mail a bug report to &lt;dev@nmap.org&gt;. Please include everything you have learned about the problem, as well as what version of Ncat you are running and what operating system version it is running on. Problem reports and Ncat usage questions sent to dev@nmap.org are far more likely to be answered than those sent to Fyodor directly.</p>
<p>Code patches to fix bugs are even better than bug reports. Basic instructions for creating patch files with your changes are available at <b>https://svn.nmap.org/nmap/HACKING</b>. Patches may be sent to nmap-dev (recommended) or to Fyodor directly.</p> <h2>AUTHORS</h2>
<p>•Chris Gibson &lt;chris@linuxops.net&gt;</p>

<p>•Gordon Lyon (Fyodor)&lt;fyodor@nmap.org&gt; (<b>http://insecure.org</b>)</p>

<p>•Kris Katterjohn &lt;katterjohn@gmail.com&gt;</p>

<p>•Mixter &lt;mixter@gmail.com&gt;</p>
<p>The original Netcat was written by *Hobbit* &lt;hobbit@avian.org&gt;. While Ncat isn't built on any code from the “traditional” Netcat (or any other implementation), Ncat is most definitely based on Netcat in spirit and functionality.</p> <h2>LEGAL NOTICES</h2> <h3>Ncat Copyright and Licensing</h3>
<p>Ncat is (C) 2005–2022 Nmap Software LLC. It is distributed as free and open source software under the same license terms as our Nmap software. Precise terms and further details are available from <b>https://nmap.org/man/man-legal.html</b>.</p> <h3>Creative Commons License for this Ncat Guide</h3>
<p>This Ncat Reference Guide is (C) 2005–2022 Nmap Software LLC. It is hereby placed under version 3.0 of the <b>Creative Commons Attribution License</b>[1]. This allows you redistribute and modify the work as you desire, as long as you credit the original source. Alternatively, you may choose to treat this document as falling under the same license as Ncat itself (discussed previously).</p> <h3>Source Code Availability and Community Contributions</h3>
<p>Source is provided to this software because we believe users have a right to know exactly what a program is going to do before they run it. This also allows you to audit the software for security holes (none have been found so far).</p>
<p>Source code also allows you to port Nmap (which includes Ncat) to new platforms, fix bugs, and add new features. You are highly encouraged to send your changes to &lt;dev@nmap.org&gt; for possible incorporation into the main distribution. By sending these changes to Fyodor or one of the Insecure.Org development mailing lists, it is assumed that you are offering the Nmap Project (Nmap Software LLC) the unlimited, non-exclusive right to reuse, modify, and relicense the code. Nmap will always be available open source, but this is important because the inability to relicense code has caused devastating problems for other Free Software projects (such as KDE and NASM). We also occasionally relicense the code to third parties as discussed in the Nmap man page. If you wish to specify special license conditions of your contributions, just say so when you send them.</p> <h3>No Warranty</h3>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the Nmap Public Source License for more details at <b>https://nmap.org/npsl/</b>, or in the LICENSE file included with Nmap.</p> <h3>Inappropriate Usage</h3>
<p>Ncat should never be installed with special privileges (e.g. suid root). That would open up a major security vulnerability as other users on the system (or attackers) could use it for privilege escalation.</p> <h3>Third-Party Software</h3>
<p>This product includes software developed by the <b>Apache Software Foundation</b>[2]. A modified version of the <b>Libpcap portable packet capture library</b>[3] is distributed along with Ncat. The Windows version of Ncat utilized the Libpcap-derived <b>Npcap library</b>[4] instead. Certain raw networking functions use the <b>Libdnet</b>[5] networking library, which was written by Dug Song. A modified version is distributed with Ncat. Ncat can optionally link with the <b>OpenSSL cryptography toolkit</b>[6] for SSL version detection support. All of the third-party software described in this paragraph is freely redistributable under BSD-style software licenses.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Creative Commons Attribution License</dd>
</dl>
<p>http://creativecommons.org/licenses/by/3.0/</p>
<dl> 
<dt> 2.</dt> 
<dd>Apache Software Foundation</dd>
</dl>
<p>http://www.apache.org</p>
<dl> 
<dt> 3.</dt> 
<dd>Libpcap portable packet capture library</dd>
</dl>
<p>http://www.tcpdump.org</p>
<dl> 
<dt> 4.</dt> 
<dd>Npcap library</dd>
</dl>
<p>https://npcap.com</p>
<dl> 
<dt> 5.</dt> 
<dd>Libdnet</dd>
</dl>
<p>http://libdnet.sourceforge.net</p>
<dl> 
<dt> 6.</dt> 
<dd>OpenSSL cryptography toolkit</dd>
</dl>
<p>http://www.openssl.org</p>
