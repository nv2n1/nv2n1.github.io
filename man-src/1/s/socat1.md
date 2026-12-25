---
title: "socat1(1)"
name: "socat1"
section: "1"
letter: "s"
url: "/docs/linux/man/1-socat1/"
description: "socat – Multipurpose relay (SOcket CAT)"
---

<p>socat – Multipurpose relay (SOcket CAT)</p> <h2>SYNOPSIS</h2>
<pre><code>socat [options] &lt;address&gt;
    &lt;address&gt;
  
  socat -V
  
  socat -h[h[h]] | -?[?[?]]
  
  filan
  
  procan</code></pre><h2>DESCRIPTION</h2>
<p><b>Socat</b> is a command line based utility that establishes two bidirectional byte streams and transfers data between them. Because the streams can be constructed from a large set of different types of data sinks and sources (see address types), and because lots of address options may be applied to the streams, socat can be used for many different purposes.</p>
<p><b>Filan</b> is a utility that prints information about its active file descriptors to stdout. It has been written for debugging <b>socat</b>, but might be useful for other purposes too. Use the -h option to find more infos.</p>
<p><b>Procan</b> is a utility that prints information about process parameters to stdout. It has been written to better understand some UNIX process properties and for debugging <b>socat</b>, but might be useful for other purposes too.</p>
<p>The life cycle of a <b>socat</b> instance typically consists of four phases.</p>
<p>In the <i>init</i> phase, the command line options are parsed and logging is initialized.</p>
<p>During the <i>open</i> phase, <b>socat</b> opens the first address and afterwards the second address. These steps are usually blocking; thus, especially for complex address types like socks, connection requests or authentication dialogs must be completed before the next step is started.</p>
<p>In the <i>transfer</i> phase, <b>socat</b> watches both streams’ read and write file descriptors via select() , and, when data is available on one side <i>and</i> can be written to the other side, socat reads it, performs newline character conversions if required, and writes the data to the write file descriptor of the other stream, then continues waiting for more data in both directions.</p>
<p>When one of the streams effectively reaches EOF, the <i>closing</i> phase begins. <b>Socat</b> transfers the EOF condition to the other stream, i.e. tries to shutdown only its write stream, giving it a chance to terminate gracefully. For a defined time <b>socat</b> continues to transfer data in the other direction, but then closes all remaining channels and terminates.</p> <h2>OPTIONS</h2>
<p><b>Socat</b> provides some command line options that modify the behaviour of the program. They have nothing to do with so called address options that are used as parts of address specifications.</p>
<dl> 
<dt><b></b>-V<b></b></dt> 
<dd>Print version and available feature information to stdout, and exit.</dd> 
<dt><b></b>-h | -?<b></b></dt> 
<dd>Print a help text to stdout describing command line options and available address types, and exit.</dd> 
<dt><b></b>-hh | -??<b></b></dt> 
<dd>Like -h, plus a list of the short names of all available address options. Some options are platform dependent, so this output is helpful for checking the particular implementation.</dd> 
<dt><b></b>-hhh | -???<b></b></dt> 
<dd>Like -hh, plus a list of all available address option names.</dd> 
<dt><b></b>-d<b></b></dt> 
<dd>Without this option, only fatal, error, and warning messages are printed; applying this option also prints notice messages. See DIAGNOSTICS for more information.</dd> 
<dt><b></b>-d0<b></b></dt> 
<dd>With this option, only fatal and error messages are printed; this restores the behaviour of <b>socat</b> up to version 1.7.4.</dd> 
<dt><b></b>-d -d | -dd | -d2<b></b></dt> 
<dd>Prints fatal, error, warning, and notice messages.</dd> 
<dt><b></b>-d -d -d | -ddd | -d3<b></b></dt> 
<dd>Prints fatal, error, warning, notice, and info messages.</dd> 
<dt><b></b>-d -d -d -d | -dddd | -d4<b></b></dt> 
<dd>Prints fatal, error, warning, notice, info, and debug messages.</dd> 
<dt><b></b>-D<b></b></dt> 
<dd>Logs information about file descriptors before starting the transfer phase.</dd> 
<dt><b></b>--experimental<b></b></dt> 
<dd>New features that are not well tested or are subject to change in the future must be explicitly enabled using this option.</dd> 
<dt><b></b>-ly[&lt;facility&gt;]<b></b></dt> 
<dd>Writes messages to syslog instead of stderr; severity as defined with -d option. With optional &lt;facility&gt;, the syslog type can be selected, default is &quot;daemon&quot;. Third party libraries might not obey this option.</dd> 
<dt><b></b>-lf&lt;logfile&gt;<b></b></dt> 
<dd>Writes messages to &lt;logfile&gt; [filename] instead of stderr. Some third party libraries, in particular libwrap, might not obey this option.</dd> 
<dt><b></b>-ls<b></b></dt> 
<dd>Writes messages to stderr (this is the default). Some third party libraries might not obey this option, in particular libwrap appears to only log to syslog.</dd> 
<dt><b></b>-lp<b></b>&lt;progname&gt;</dt> 
<dd>Overrides the program name printed in error messages and used for constructing environment variable names.</dd> 
<dt><b></b>-lu<b></b></dt> 
<dd>Extends the timestamp of error messages to microsecond resolution. Does not work when logging to syslog.</dd> 
<dt><b></b>-lm[&lt;facility&gt;]<b></b></dt> 
<dd>Mixed log mode. During startup messages are printed to stderr; when <b>socat</b> starts the transfer phase loop or daemon mode (i.e. after opening all streams and before starting data transfer, or, with listening sockets with fork option, before the first accept call), it switches logging to syslog. With optional &lt;facility&gt;, the syslog type can be selected, default is &quot;daemon&quot;.</dd> 
<dt><b></b>-lh<b></b></dt> 
<dd>Adds hostname to log messages. Uses the value from environment variable HOSTNAME or the value retrieved with uname() if HOSTNAME is not set.</dd> 
<dt><b></b>-v<b></b></dt> 
<dd>Writes the transferred data not only to their target streams, but also to stderr. The output format is text with some conversions for readability, and prefixed with &quot;&gt; &quot; or &quot;&lt; &quot; indicating flow directions.</dd> 
<dt><b></b>-x<b></b></dt> 
<dd>Writes the transferred data not only to their target streams, but also to stderr. The output format is hexadecimal, prefixed with &quot;&gt; &quot; or &quot;&lt; &quot; indicating flow directions. Can be combined with -v .</dd> 
<dt><b></b>-r &lt;file&gt;<b></b></dt> 
<dd>Dumps the raw (binary) data flowing from left to right address to the given file. The file name may contain references to environment variables and $$ (pid), $PROGNAME (see option option -lp), $TIMESTAMP (uses format %Y%m%dT%H%M%S), and MICROS (microseconds of daytime). These references have to be protected from shell expansion of course.</dd> 
<dt><b></b>-R &lt;file&gt;<b></b></dt> 
<dd>Dumps the raw (binary) data flowing from right to left address to the given file. See option -r for customization of file name.</dd> 
<dt><b></b>-b<b></b>&lt;size&gt;</dt> 
<dd>Sets the data transfer block &lt;size&gt; [size_t]. At most &lt;size&gt; bytes are transferred per step. Default is 8192 bytes.</dd> 
<dt><b></b>-s<b></b></dt> 
<dd>By default, <b>socat</b> terminates when an error occurred to prevent the process from running when some option could not be applied. With this option, <b>socat</b> is sloppy with errors and tries to continue. Even with this option, socat will exit on fatals, and will abort connection attempts when security checks failed.</dd> 
<dt><b></b>-S<b></b>&lt;signals-bitmap&gt;</dt> 
<dd>Changes the set of signals that are caught by <b>socat</b> just for printing an log message. This catching is useful to get the information about the signal into <b>socat</b>s log, but prevents core dump or other standard actions. The default set of these signals is SIGHUP, SIGINT, SIGQUIT, SIGILL, SIGABRT, SIGBUS, SIGFPE, SIGSEGV, and SIGTERM; replace this set (0x89de on Linux) with a bitmap (e.g., SIGFPE has value 8 and its bit is 0x0080). <br/> Note: Signals SIGHUP, SIGINT, SIGQUIT, SIGUSR1, SIGPIPE, SIGALRM, SIGTERM, and SIGCHLD may be handled specially anyway.</dd> 
<dt><b></b>-t<b></b>&lt;timeout&gt;</dt> 
<dd>When one channel has reached EOF (that is not ignored through option (ignoreoef, the write part of the other channel is shut down. Then, <b>socat</b> waits &lt;timeout&gt; [timeval] seconds before terminating. When during the timeout interval the read part of that other channel gives EOF, socat terminates without awaiting the timeout. Default is 0.5 seconds, 0 is valid. This timeout is only useful with addresses where write and read part can be closed or shut down independently.</dd> 
<dt><b></b>-T<b></b>&lt;timeout&gt;</dt> 
<dd>Total inactivity timeout: when <b>socat</b> is already in the transfer loop and nothing has happened for &lt;timeout&gt; [timeval] seconds (no data arrived, no interrupt occurred...) then it terminates. Up to version 1.8.0.0 &quot;0&quot; meant &quot;infinite&quot;; since version 1.8.0.1 &quot;0&quot; means 0 and values &lt;0 mean infinite, default is -1. <br/> Useful with protocols like UDP that cannot transfer EOF.</dd> 
<dt><b></b>-u<b></b></dt> 
<dd>Uses unidirectional mode. The first address is only used for reading, and the second address is only used for writing (example).</dd> 
<dt><b></b>-U<b></b></dt> 
<dd>Uses unidirectional mode in reverse direction. The first address is only used for writing, and the second address is only used for reading.</dd> 
<dt><b></b>-g<b></b></dt> 
<dd>During address option parsing, don’t check if the option is considered useful in the given address environment. Use it if you want to force, e.g., appliance of a socket option to a serial device.</dd> 
<dt><b></b>-L<b></b>&lt;lockfile&gt;</dt> 
<dd>If lockfile exists, exits with error. If lockfile does not exist, creates it and continues, unlinks lockfile on exit.</dd> 
<dt><b></b>-W<b></b>&lt;lockfile&gt;</dt> 
<dd>If lockfile exists, waits until it disappears. When lockfile does not exist, creates it and continues, unlinks lockfile on exit.</dd> 
<dt><b></b>-4<b></b></dt> 
<dd>Use IP version 4 in case the addresses do not implicitly or explicitly specify a version. Since version 1.8.0.1 this is the default.</dd> 
<dt><b></b>-6<b></b></dt> 
<dd>Use IP version 6 in case the addresses do not implicitly or explicitly specify a version.</dd> 
<dt><b></b>-0<b></b></dt> 
<dd>Do not prefer a particular IP version; this lets passive addresses (LISTEN, RECV, ...) serve both versions on some platforms (not BSD).</dd> 
<dt><b></b>--statistics<b></b></dt> 
 
<dt><b></b>-S<b></b></dt> 
<dd>Logs transfer statistics (bytes and blocks counters for both directions) before terminating <b>socat</b>. <br/> See also signal USR1.  </dd>
</dl> <h2>ADDRESS SPECIFICATIONS</h2>
<p>With the address command line arguments, the user gives <b>socat</b> instructions and the necessary information for establishing the byte streams.</p>
<p>An address specification usually consists of an address type keyword, zero or more required address parameters separated by ’:’ from the keyword and from each other, and zero or more address options separated by ’,’.</p>
<p>The keyword specifies the address type (e.g., TCP4, OPEN, EXEC). For some keywords there exist synonyms (’-’ for STDIO, TCP for TCP4). Keywords are case insensitive. For a few special address types, the keyword may be omitted: Address specifications starting with a number are assumed to be FD (raw file descriptor) addresses; if a ’/’ is found before the first ’:’ or ’,’, GOPEN (generic file open) is assumed.</p>
<p>The required number and type of address parameters depend on the address type. E.g., TCP4 requires a server specification (name or address), and a port specification (number or service name).</p>
<p>Zero or more address options may be given with each address. They influence the address in some ways. Options consist of an option keyword or an option keyword and a value, separated by ’=’. Option keywords are case insensitive. For filtering the options that are useful with an address type, each option is member of one option group. For each address type there is a set of option groups allowed. Only options belonging to one of these address groups may be used (except with option -g).</p>
<p>Address specifications following the above schema are also called <i>single</i> address specifications. Two single addresses can be combined with &quot;!!&quot; to form a <i>dual</i> type address for one channel. Here, the first address is used by <b>socat</b> for reading data, and the second address for writing data. There is no way to specify an option only once for being applied to both single addresses.</p>
<p>Usually, addresses are opened in read/write mode. When an address is part of a dual address specification, or when option -u or -U is used, an address might be used only for reading or for writing. Considering this is important with some address types.</p>
<p>With socat version 1.5.0 and higher, the lexical analysis tries to handle quotes and parenthesis meaningfully and allows escaping of special characters. If one of the characters ( { [ ’ is found, the corresponding closing character - ) } ] ’ - is looked for; they may also be nested. Within these constructs, socats special characters and strings : , !! are not handled specially. All those characters and strings can be escaped with \ or within &quot;&quot;</p> <h2>ADDRESS TYPES</h2>
<p>This section describes the available address types with their keywords, parameters, and semantics.</p>
<dl> 
<dt><b></b>CREATE:&lt;filename&gt;<b></b></dt> 
<dd>Opens &lt;filename&gt; with creat() and uses the file descriptor for writing. This is a write-only address because a file opened with creat cannot be read from. See options -u and -U, and dual addresses. <br/> Flags like O_LARGEFILE cannot be applied. If you need them use OPEN with options create,create. <br/> &lt;filename&gt; must be a valid existing or not existing path. If &lt;filename&gt; is a named pipe, creat() might block; if &lt;filename&gt; refers to a socket, this is an error. <br/> Option groups: FD,REG,NAMED <br/> Useful options: mode, mode, user, group, unlink-early, unlink-late, append <br/> See also: OPEN, GOPEN</dd> 
<dt><b></b>DCCP-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b> (<b></b>DCCP:&lt;host&gt;:&lt;port&gt;<b></b>)</dt> 
<dd>Establishes a DCCP connect to the specified &lt;host&gt; [IP address] and &lt;port&gt; [DCCP service] using IP version 4 or 6 depending on address specification, name resolution, or option pf. <br/> Option groups: FD,SOCKET,IP4,IP6,SCTP,CHILD,RETRY <br/> Useful options: bind, connect-timeout, tos, dccp-set-ccid, nonblock, sourceport, retry, readbytes <br/> See also: DCCP4-CONNECT, DCCP6-CONNECT, DCCP-LISTEN, TCP-CONNECT SCTP-CONNECT</dd> 
<dt><b></b>DCCP4-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b> (<b></b>DCCP4:&lt;host&gt;:&lt;port&gt;<b></b>)</dt> 
<dd>Like DCCP-CONNECT, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,IP4,DCCP,CHILD,RETRY</dd> 
<dt><b></b>DCCP6-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b> (<b></b>DCCP6:&lt;host&gt;:&lt;port&gt;<b></b>)</dt> 
<dd>Like DCCP-CONNECT, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6,DCCP,CHILD,RETRY  </dd> 
<dt><b></b>DCCP-LISTEN:&lt;port&gt;<b></b> (<b></b>DCCP-L:&lt;port&gt;<b></b>)</dt> 
<dd>Listens on &lt;port&gt; [DCCP service] and accepts an DCCP connection. The IP version is 4 or the one specified with address option pf, socat option (-4, -6), or environment variable SOCAT_DEFAULT_LISTEN_IP. Note that opening this address usually blocks until a client connects. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,IP6,DCCP,RETRY <br/> Useful options: fork, bind, range, max-children, backlog, accept-timeout, dccp-set-sid, su, reuseaddr, retry <br/> See also: DCCP4-LISTEN, DCCP6-LISTEN, TCP-LISTEN, SCTP-LISTEN, DCCP-CONNECT</dd> 
<dt><b></b>DCCP4-LISTEN:&lt;port&gt;<b></b> (<b></b>DCCP4-L:&lt;port&gt;<b></b>)</dt> 
<dd>Like DCCP-LISTEN, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,DCCP,RETRY</dd> 
<dt><b></b>DCCP6-LISTEN:&lt;port&gt;<b></b> (<b></b>DCCP6-L:&lt;port&gt;<b></b>)</dt> 
<dd>Like DCCP-LISTEN, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP6,DCCP,RETRY  </dd> 
<dt><b></b>EXEC:&lt;command-line&gt;<b></b></dt> 
<dd>Forks a sub process that establishes communication with its parent process and invokes the specified program with execvp() . &lt;command-line&gt; is a simple command with arguments separated by single spaces. If the program name contains a ’/’, the part after the last ’/’ is taken as ARGV[0]. If the program name is a relative path, the execvp() semantics for finding the program via $PATH apply. After successful program start, <b>socat</b> writes data to stdin of the process and reads from its stdout using a UNIX domain socket generated by socketpair() per default. (example) <br/> Option groups: FD,SOCKET,EXEC,FORK,TERMIOS <br/> Useful options: path, fdin, fdout, chroot, su, su-d, nofork, socktype, pty, stderr, ctty, setsid, pipes, umask, login, sigint, sigquit, netns <br/> See also: SYSTEM,SHELL</dd> 
<dt><b></b>FD:&lt;fdnum&gt;<b></b></dt> 
<dd>Uses the file descriptor &lt;fdnum&gt;. It must already exist as valid UN*X file descriptor. <br/> Option groups: FD (TERMIOS,REG,SOCKET) <br/> See also: STDIO, STDIN, STDOUT, STDERR</dd> 
<dt><b></b>GOPEN:&lt;filename&gt;<b></b></dt> 
<dd>(Generic open) This address type tries to handle any file system entry except directories usefully. &lt;filename&gt; may be a relative or absolute path. If it already exists, its type is checked. In case of a UNIX domain socket, <b>socat</b> connects; if connecting fails, <b>socat</b> assumes a datagram socket and uses sendto() calls. If the entry is not a socket, <b>socat</b> opens it applying the O_APPEND flag. If it does not exist, it is opened with flag O_CREAT as a regular file (example). <br/> Option groups: FD,REG,SOCKET,NAMED,OPEN <br/> See also: OPEN, CREATE, UNIX-CONNECT</dd> 
<dt><b></b>IP-SENDTO:&lt;host&gt;:&lt;protocol&gt;<b></b></dt> 
<dd>Opens a raw IP socket. Depending on host specification or option pf, IP protocol version 4 or 6 is used. It uses &lt;protocol&gt; to send packets to &lt;host&gt; [IP address] and receives packets from host, ignores packets from other hosts. Protocol 255 uses the raw socket with the IP header being part of the data. <br/> Option groups: FD,SOCKET,IP4,IP6 <br/> Useful options: pf, ttl <br/> See also: IP4-SENDTO, IP6-SENDTO, IP-RECVFROM, IP-RECV, UDP-SENDTO, UNIX-SENDTO</dd> 
<dt><b></b>INTERFACE:&lt;interface&gt;<b></b></dt> 
<dd>Communicates with a network connected on an interface using raw packets including link level data. &lt;interface&gt; is the name of the network interface. Currently only available on Linux. <br/> Option groups: FD,SOCKET <br/> Useful options: pf, type <br/> See also: ip-recv</dd> 
<dt><b></b>IP4-SENDTO:&lt;host&gt;:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-SENDTO, but always uses IPv4. <br/> Option groups: FD,SOCKET,IP4</dd> 
<dt><b></b>IP6-SENDTO:&lt;host&gt;:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-SENDTO, but always uses IPv6. <br/> Option groups: FD,SOCKET,IP6  </dd> 
<dt><b></b>IP-DATAGRAM:&lt;address&gt;:&lt;protocol&gt;<b></b></dt> 
<dd>Sends outgoing data to the specified address which may in particular be a broadcast or multicast address. Packets arriving on the local socket are checked if their source addresses match RANGE or TCPWRAP options. This address type can for example be used for implementing symmetric or asymmetric broadcast or multicast communications. <br/> Option groups: FD, SOCKET, IP4, IP6, RANGE <br/> Useful options: bind, range, tcpwrap, broadcast, ip-multicast-loop, ip-multicast-ttl, ip-multicast-if, ip-add-membership, ip-add-source-membership, ipv6-join-group, ipv6-join-source-group, ttl, tos, pf <br/> See also: IP4-DATAGRAM, IP6-DATAGRAM, IP-SENDTO, IP-RECVFROM, IP-RECV, UDP-DATAGRAM</dd> 
<dt><b></b>IP4-DATAGRAM:&lt;host&gt;:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-DATAGRAM, but always uses IPv4. (example) <br/> Option groups: FD,SOCKET,IP4,RANGE</dd> 
<dt><b></b>IP6-DATAGRAM:&lt;host&gt;:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-DATAGRAM, but always uses IPv6. Please note that IPv6 does not know broadcasts. <br/> Option groups: FD,SOCKET,IP6,RANGE  </dd> 
<dt><b></b>IP-RECVFROM:&lt;protocol&gt;<b></b></dt> 
<dd>Opens a raw IP socket of &lt;protocol&gt;. Depending on option pf, IP protocol version 4 or 6 is used. It receives one packet from an unspecified peer and may send one or more answer packets to that peer. This mode is particularly useful with fork option where each arriving packet - from arbitrary peers - is handled by its own sub process. This allows a behaviour similar to typical UDP based servers like ntpd or named. <br/> Please note that the reply packets might be fetched as incoming traffic when sender and receiver IP address are identical because there is no port number to distinguish the sockets. <br/> This address works well with IP-SENDTO address peers (see above). Protocol 255 uses the raw socket with the IP header being part of the data. <br/> See the note about RECVFROM addresses. <br/> Option groups: FD,SOCKET,IP4,IP6,CHILD,RANGE <br/> Useful options: pf, fork, range, ttl, broadcast <br/> See also: IP4-RECVFROM, IP6-RECVFROM, IP-SENDTO, IP-RECV, UDP-RECVFROM, UNIX-RECVFROM</dd> 
<dt><b></b>IP4-RECVFROM:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-RECVFROM, but always uses IPv4. <br/> Option groups: FD,SOCKET,IP4,CHILD,RANGE</dd> 
<dt><b></b>IP6-RECVFROM:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-RECVFROM, but always uses IPv6. <br/> Option groups: FD,SOCKET,IP6,CHILD,RANGE  </dd> 
<dt><b></b>IP-RECV:&lt;protocol&gt;<b></b></dt> 
<dd>Opens a raw IP socket of &lt;protocol&gt;. Depending on option pf, IP protocol version 4 or 6 is used. It receives packets from multiple unspecified peers and merges the data. No replies are possible, this is a read-only address, see options -u and -U, and dual addresses. It can be, e.g., addressed by socat IP-SENDTO address peers. Protocol 255 uses the raw socket with the IP header being part of the data. <br/> Option groups: FD,SOCKET,IP4,IP6,RANGE <br/> Useful options: pf, range <br/> See also: IP4-RECV, IP6-RECV, IP-SENDTO, IP-RECVFROM, UDP-RECV, UNIX-RECV</dd> 
<dt><b></b>IP4-RECV:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-RECV, but always uses IPv4. <br/> Option groups: FD,SOCKET,IP4,RANGE</dd> 
<dt><b></b>IP6-RECV:&lt;protocol&gt;<b></b></dt> 
<dd>Like IP-RECV, but always uses IPv6. <br/> Option groups: FD,SOCKET,IP6,RANGE  </dd> 
<dt><b></b>OPEN:&lt;filename&gt;<b></b></dt> 
<dd>Opens &lt;filename&gt; using the open() system call (example). This operation fails on UNIX domain sockets. <br/> Note: This address type is rarely useful in bidirectional mode. <br/> Option groups: FD,REG,NAMED,OPEN <br/> Useful options: creat, excl, noatime, nofollow, append, rdonly, wronly, lock, readbytes, ignoreeof <br/> See also: CREATE, GOPEN, UNIX-CONNECT</dd> 
<dt><b></b>OPENSSL:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Tries to establish a SSL connection to &lt;port&gt; [TCP service] on &lt;host&gt; [IP address] using TCP/IP version 4 or 6 depending on address specification, name resolution, or option pf. <br/> NOTE: Up to version 1.7.2.4 the server certificate was only checked for validity against the system certificate store or cafile or capath, but not for match with the server’s name or its IP address. Since version 1.7.3.0 socat checks the peer certificate for match with the &lt;host&gt; parameter or the value of the openssl-commonname option. Socat tries to match it against the certificates subject commonName, and the certificates extension subjectAltName DNS names. Wildcards in the certificate are supported. <br/> Option groups: FD,SOCKET,IP4,IP6,TCP,OPENSSL,RETRY <br/> Useful options: min-proto-version, cipher, verify, commonname, cafile, capath, certificate, key, compress, bind, pf, connect-timeout, sourceport, retry <br/> See also: OPENSSL-LISTEN, TCP</dd> 
<dt><b></b>OPENSSL-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Listens on tcp &lt;port&gt; [TCP service]. The IP version is 4 or the one specified with pf. When a connection is accepted, this address behaves as SSL server. <br/> Note: You probably want to use the certificate option with this address. <br/> NOTE: The client certificate is only checked for validity against cafile or capath, but not for match with the client’s name or its IP address! <br/> Option groups: FD,SOCKET,IP4,IP6,TCP,LISTEN,OPENSSL,CHILD,RANGE,RETRY <br/> Useful options: pf, min-proto-version, cipher, verify, commonname, cafile, capath, certificate, key, compress, fork, bind, range, tcpwrap, su, reuseaddr, retry <br/> See also: OPENSSL, TCP-LISTEN</dd> 
<dt><b></b>OPENSSL-DTLS-CLIENT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Tries to establish a DTLS connection to &lt;port&gt; [UDP service] on &lt;host&gt; [IP address] using UDP/IP version 4 or 6 depending on address specification, name resolution, or option pf. <br/> <b>Socat</b> checks the peer certificates subjectAltName or commonName against the addresses option openssl-commonname or the host name. Wildcards in the certificate are supported. <br/> Use <b>socat</b> option -b to make datagrams small enough to fit with overhead on the network. Use option -T to prevent indefinite hanging when peer went down quietly. <br/> Option groups: FD,SOCKET,IP4,IP6,OPENSSL,RETRY <br/> Useful options: min-proto-version, cipher, verify, commonname, cafile, capath, certificate, key, compress, bind, pf, sourceport, retry, rcvtimeo <br/> See also: OPENSSL-DTLS-SERVER, OPENSSL-CONNECT, UDP-CONNECT</dd> 
<dt><b></b>OPENSSL-DTLS-SERVER:&lt;port&gt;<b></b></dt> 
<dd>Listens on UDP &lt;port&gt; [UDP service]. The IP version is 4 or the one specified with pf. When a connection is accepted, this address behaves as DTLS server. <br/> Note: You probably want to use the certificate option with this address. <br/> NOTE: The client certificate is only checked for validity against cafile or capath, but not for match with the client’s name or its IP address! Use <b>socat</b> option -b to make datagrams small enough to fit with overhead on the network. Use option -T to prevent indefinite hanging when peer went down quietly. <br/> Option groups: FD,SOCKET,IP4,IP6,LISTEN,OPENSSL,CHILD,RANGE,RETRY <br/> Useful options: pf, min-proto-version, cipher, verify, commonname, cafile, capath, certificate, key, compress, fork, bind, range, tcpwrap, su, reuseaddr, retry <br/> rcvtimeo <br/> See also: OPENSSL-DTLS-CLIENT, OPENSSL-LISTEN, UDP-LISTEN</dd> 
<dt><b></b>PIPE:&lt;filename&gt;<b></b></dt> 
<dd>If &lt;filename&gt; already exists, it is opened. If it does not exist, a named pipe is created and opened. Beginning with socat version 1.4.3, the named pipe is removed when the address is closed (but see option unlink-close <br/> Note: When a pipe is used for both reading and writing, it works as echo service. <br/> Note: When a pipe is used for both reading and writing, and socat tries to write more bytes than the pipe can buffer (Linux 2.4: 2048 bytes), socat might block. Consider using socat option, e.g., -b 2048 <br/> Option groups: FD,NAMED,OPEN <br/> Useful options: rdonly, nonblock, group, user, mode, unlink-early <br/> See also: unnamed pipe</dd> 
<dt><b></b>PIPE<b></b></dt> 
<dd>Creates an unnamed pipe and uses it for reading and writing. It works as an echo, because everything written to it appears immediately as read data. <br/> Note: When socat tries to write more bytes than the pipe can queue (Linux 2.4: 2048 bytes), socat might block. Consider, e.g., using option -b 2048 <br/> Option groups: FD <br/> See also: named pipe, SOCKETPAIR</dd> 
<dt><b></b>SOCKETPAIR<b></b></dt> 
<dd>Creates a socketpair and uses it for reading and writing. It works as an echo, because everything written to it appears immediately as read data. The default socket type is datagram, so it keeps packet boundaries. <br/> Option groups: FD <br/> Useful options: socktype <br/> See also: unnamed pipe</dd> 
<dt><b></b>STALL<b></b></dt> 
<dd>The read part of this address never provides any data nor EOF; the write part never gets ready for writing data. This might be useful for testing and for some special scenarios.</dd> 
<dt><b></b>TEXT:&lt;string&gt;<b></b></dt> 
<dd>The text provided as parameter is taken as input data: it is buffered in an internal pipe and then processed as usual. The standard conversions are performed on the string, so you may check how parameters are parsed and prepared which is critical for addresses like EXEC. <br/> Output on this address is sent to stdout. Thus this address can replace constructs like: <br/> <b></b>echo &quot;&lt;string&gt;&quot; | socat STDIO TCP:&lt;server&gt;:&lt;port&gt;<b></b> <br/> with: <br/> <b></b>socat TEXT:&quot;&lt;string&gt;\n&quot; TCP:&lt;server&gt;:&lt;port&gt;<b></b> <br/> Have a look at the example with sudo below.</dd> 
<dt><b></b>POSIXMQ-READ:/&lt;mqueue&gt;<b></b></dt> 
<dd>Opens or creates the specified POSIX message queue and reads messages (packets). It keeps the packet boundaries. <br/> This is a read-only address, see options -u and -U and dual addresses. <br/> <b>Socat</b> provides this address type only on Linux because POSIX MQ is based on UNIX filedescriptors there. <br/> Useful options: posixmq-priority, unlink-early, unlink-close, o-nonblock, o-creat, o-excl, umask</dd> 
<dt><b></b>POSIXMQ-RECEIVE:/&lt;mqueue&gt;<b></b></dt> 
 
<dt><b></b>POSIXMQ-RECV:/&lt;mqueue&gt;<b></b></dt> 
<dd>Opens or creates the specified POSIX message queue and reads one message (packet). <br/> This is a read-only address. See POSIXMQ-READ for more info. <br/> Example: POSIX MQ recv with fork <br/> Useful options: posixmq-priority, fork, max-children, unlink-early, unlink-close, o-creat, o-excl, umask</dd> 
<dt><b></b>POSIXMQ-SEND:/&lt;mqueue&gt;<b></b></dt> 
<dd>Opens or creates the specified POSIX message queue and writes messages (packets). <br/> This is a write-only address. See POSIXMQ-READ for more info. <br/> (Example) <br/> Useful options: posixmq-priority, posixmq-flush, fork, max-children, unlink-early, unlink-close, o-creat, o-excl, umask</dd> 
<dt><b></b>POSIXMQ-WRITE:/&lt;mqueue&gt;<b></b></dt> 
<dd>Does the same as POSIXMQ-SEND.</dd> 
<dt><b></b>POSIXMQ-BIDIRECTIONAL:/mqueue<b></b></dt> 
 
<dt><b></b>POSIXMQ:/mqueue<b></b></dt> 
<dd>Opens or creates the specified POSIX message queue in read and/or write mode depending on context, then reads and/or writes messages (packets). In bidirectional mode this is just another echo service. POSIXMQ refuses bidirectional mode to prevent unwanted flushing of queue; use POSIXMQ-BIDIRECTIONAL when needed. <br/> See POSIXMQ-READ and POSIXMQ-SEND for more info.</dd> 
<dt><b></b>PROXY:&lt;proxy&gt;:&lt;hostname&gt;:&lt;port&gt;<b></b></dt> 
<dd>Connects to an HTTP proxy server on port 8080 using TCP/IP version 4 or 6 depending on address specification, name resolution, or option pf, and sends a CONNECT request for hostname:port. If the proxy grants access and succeeds to connect to the target, data transfer between socat and the target can start (example). Note that the traffic need not be HTTP but can be an arbitrary protocol. <br/> Option groups: FD,SOCKET,IP4,IP6,TCP,HTTP,RETRY <br/> Useful options: proxyport, ignorecr, proxyauth, resolve, crnl, bind, connect-timeout, mss, sourceport, retry <br/> See also: SOCKS, TCP</dd> 
<dt><b></b>PTY<b></b></dt> 
<dd>Generates a pseudo terminal (pty) and uses its master side. Another process may open the pty’s slave side using it like a serial line or terminal. (example). If both the ptmx and the openpty mechanisms are available, ptmx is used (POSIX). <br/> Option groups: FD,NAMED,PTY,TERMIOS <br/> Useful options: link, openpty, wait-slave, mode, user, group <br/> See also: UNIX-LISTEN, PIPE, EXEC, SYSTEM, SHELL</dd> 
<dt><b></b>READLINE<b></b></dt> 
<dd>lines (example). <br/> You can use STDIO instead.</dd> 
<dt><b></b>SCTP-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Establishes an SCTP stream connection to the specified &lt;host&gt; [IP address] and &lt;port&gt; [TCP service] using IP version 4 or 6 depending on address specification, name resolution, or option pf. <br/> Option groups: FD,SOCKET,IP4,IP6,SCTP,CHILD,RETRY <br/> Useful options: bind, pf, connect-timeout, tos, mtudiscover, mtudiscover6, sctp-maxseg, sctp-nodelay, nonblock, sourceport, retry, readbytes <br/> See also: SCTP4-CONNECT, SCTP6-CONNECT, SCTP-LISTEN, TCP-CONNECT</dd> 
<dt><b></b>SCTP4-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like SCTP-CONNECT, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,IP4,SCTP,CHILD,RETRY</dd> 
<dt><b></b>SCTP6-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like SCTP-CONNECT, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6,SCTP,CHILD,RETRY</dd> 
<dt><b></b>SCTP-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Listens on &lt;port&gt; [TCP service] and accepts an SCTP connection. The IP version is 4 or the one specified with address option pf, socat option (-4, -6), or environment variable SOCAT_DEFAULT_LISTEN_IP. Note that opening this address usually blocks until a client connects. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,IP6,SCTP,RETRY <br/> Useful options: crnl, fork, bind, range, tcpwrap, pf, max-children, backlog, accept-timeout, sctp-maxseg, sctp-nodelay, su, reuseaddr, retry <br/> See also: SCTP4-LISTEN, SCTP6-LISTEN, TCP-LISTEN, SCTP-CONNECT</dd> 
<dt><b></b>SCTP4-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Like SCTP-LISTEN, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,SCTP,RETRY</dd> 
<dt><b></b>SCTP6-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Like SCTP-LISTEN, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP6,SCTP,RETRY  </dd> 
<dt><b></b>SOCKET-CONNECT:&lt;domain&gt;:&lt;protocol&gt;:&lt;remote-address&gt;<b></b></dt> 
<dd>Creates a stream socket using the first and second given socket parameters and SOCK_STREAM (see man <a href="/docs/linux/man/2-socket/">socket</a>(2)) and connects to the remote-address. The two socket parameters have to be specified by int numbers. Consult your OS documentation and include files to find the appropriate values. The remote-address must be the data representation of a sockaddr structure without sa_family and (BSD) sa_len components. <br/> Please note that you can - beyond the options of the specified groups - also use options of higher level protocols when you apply socat option -g. <br/> Option groups: FD,SOCKET,CHILD,RETRY <br/> Useful options: bind, setsockopt, <br/> See also: TCP, UDP-CONNECT, UNIX-CONNECT, SOCKET-LISTEN, SOCKET-SENDTO</dd> 
<dt><b></b>SOCKET-DATAGRAM:&lt;domain&gt;:&lt;type&gt;:&lt;protocol&gt;:&lt;remote-address&gt;<b></b></dt> 
<dd>Creates a datagram socket using the first three given socket parameters (see man <a href="/docs/linux/man/2-socket/">socket</a>(2)) and sends outgoing data to the remote-address. The three socket parameters have to be specified by int numbers. Consult your OS documentation and include files to find the appropriate values. The remote-address must be the data representation of a sockaddr structure without sa_family and (BSD) sa_len components. <br/> Please note that you can - beyond the options of the specified groups - also use options of higher level protocols when you apply socat option -g. <br/> Option groups: FD,SOCKET,RANGE <br/> Useful options: bind, range, setsockopt, <br/> See also: UDP-DATAGRAM, IP-DATAGRAM, SOCKET-SENDTO, SOCKET-RECV, SOCKET-RECVFROM</dd> 
<dt><b></b>SOCKET-LISTEN:&lt;domain&gt;:&lt;protocol&gt;:&lt;local-address&gt;<b></b></dt> 
<dd>Creates a stream socket using the first and second given socket parameters and SOCK_STREAM (see man <a href="/docs/linux/man/2-socket/">socket</a>(2)) and waits for incoming connections on local-address. The two socket parameters have to be specified by int numbers. Consult your OS documentation and include files to find the appropriate values. The local-address must be the data representation of a sockaddr structure without sa_family and (BSD) sa_len components. <br/> Please note that you can - beyond the options of the specified groups - also use options of higher level protocols when you apply socat option -g. <br/> Option groups: FD,SOCKET,LISTEN,RANGE,CHILD,RETRY <br/> Useful options: setsockopt, setsockopt-listen, <br/> See also: TCP, UDP-CONNECT, UNIX-CONNECT, SOCKET-LISTEN, SOCKET-SENDTO, SOCKET-SENDTO</dd> 
<dt><b></b>SOCKET-RECV:&lt;domain&gt;:&lt;type&gt;:&lt;protocol&gt;:&lt;local-address&gt;<b></b></dt> 
<dd>Creates a socket using the three given socket parameters (see man <a href="/docs/linux/man/2-socket/">socket</a>(2)) and binds it to &lt;local-address&gt;. Receives arriving data. The three parameters have to be specified by int numbers. Consult your OS documentation and include files to find the appropriate values. The local-address must be the data representation of a sockaddr structure without sa_family and (BSD) sa_len components. <br/> Option groups: FD,SOCKET,RANGE <br/> Useful options: range, setsockopt, setsockopt-listen <br/> See also: UDP-RECV, IP-RECV, UNIX-RECV, SOCKET-DATAGRAM, SOCKET-SENDTO, SOCKET-RECVFROM</dd> 
<dt><b></b>SOCKET-RECVFROM:&lt;domain&gt;:&lt;type&gt;:&lt;protocol&gt;:&lt;local-address&gt;<b></b></dt> 
<dd>Creates a socket using the three given socket parameters (see man <a href="/docs/linux/man/2-socket/">socket</a>(2)) and binds it to &lt;local-address&gt;. Receives arriving data and sends replies back to the sender. The first three parameters have to be specified as int numbers. Consult your OS documentation and include files to find the appropriate values. The local-address must be the data representation of a sockaddr structure without sa_family and (BSD) sa_len components. <br/> See the note about RECVFROM addresses. <br/> Option groups: FD,SOCKET,CHILD,RANGE <br/> Useful options: fork, range, setsockopt, setsockopt-listen <br/> See also: UDP-RECVFROM, IP-RECVFROM, UNIX-RECVFROM, SOCKET-DATAGRAM, SOCKET-SENDTO, SOCKET-RECV</dd> 
<dt><b></b>SOCKET-SENDTO:&lt;domain&gt;:&lt;type&gt;:&lt;protocol&gt;:&lt;remote-address&gt;<b></b></dt> 
<dd>Creates a socket using the three given socket parameters (see man <a href="/docs/linux/man/2-socket/">socket</a>(2)). Sends outgoing data to the given address and receives replies. The three parameters have to be specified as int numbers. Consult your OS documentation and include files to find the appropriate values. The remote-address must be the data representation of a sockaddr structure without sa_family and (BSD) sa_len components. <br/> Option groups: FD,SOCKET <br/> Useful options: bind, setsockopt, setsockopt-listen <br/> See also: UDP-SENDTO, IP-SENDTO, UNIX-SENDTO, SOCKET-DATAGRAM, SOCKET-RECV SOCKET-RECVFROM</dd> 
<dt><b></b>ACCEPT-FD:&lt;fdnum&gt;<b></b></dt> 
<dd>Expects a listening socket in &lt;fdnum&gt; and accepts one or (with option fork) more connections. This address type is useful under systemd control with &quot;inetd mode&quot;. <br/> Example: (example) <br/> Option groups: FD, SOCKET, TCP, CHILD, RETRY <br/> Useful options: fork, range, sourceport, lowport, tcpwrap</dd> 
<dt><b></b>SOCKS4:&lt;socks-server&gt;:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Connects via &lt;socks-server&gt; [IP address] to &lt;host&gt; [IPv4 address] on &lt;port&gt; [TCP service], using socks version 4 protocol over IP version 4 or 6 depending on address specification, name resolution, or option pf (example). <br/> Option groups: FD,SOCKET,IP4,IP6,TCP,SOCKS4,RETRY <br/> Useful options: socksuser, socksport, sourceport, pf, retry <br/> See also: SOCKS5, SOCKS4A, PROXY, TCP</dd> 
<dt><b></b>SOCKS4A:&lt;socks-server&gt;:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>like SOCKS4, but uses socks protocol version 4a, thus leaving host name resolution to the socks server. <br/> Option groups: FD,SOCKET,IP4,IP6,TCP,SOCKS4,RETRY  </dd> 
<dt><b></b>SOCKS5-CONNECT:&lt;socks-server&gt;:&lt;socks-port&gt;:&lt;target-host&gt;:&lt;target-port&gt;<b></b></dt> 
 
<dt><b></b>SOCKS5-CONNECT:&lt;socks-server&gt;:&lt;target-host&gt;:&lt;target-port&gt;<b></b></dt> 
<dd>Connects via &lt;socks-server&gt; [IP address] to &lt;target-host&gt; [IPv4 address] on &lt;target-port&gt; [TCP service], using socks version 5 protocol over TCP. Currently no authentication mechanism is provided. <br/> Option groups: FD, SOCKET, IP4, IP6, TCP, CHILD, RETRY <br/> Useful options: socksport, socksuser, sockspass, sourceport, pf, retry <br/> See also: SOCKS5-LISTEN, SOCKS4, SOCKS4A, PROXY, TCP</dd> 
<dt><b></b>SOCKS5-LISTEN:&lt;socks-server&gt;:&lt;socks-port&gt;:&lt;listen-host&gt;:&lt;listen-port&gt;<b></b></dt> 
 
<dt><b></b>SOCKS5-LISTEN:&lt;socks-server&gt;:&lt;listen-host&gt;:&lt;listen-port&gt;<b></b></dt> 
<dd>Connects to &lt;socks-server&gt; [IP address] using socks version 5 protocol over TCP and makes it listen for incoming connections on &lt;listen-port&gt; [TCP service], binding to &lt;-listen-host&gt; [IPv4 address] Currently not authentication mechanism is provided. <br/> Option groups: FD, SOCKET, IP4, IP6, TCP, CHILD, RETRY <br/> Useful options: sourceport, pf, retry <br/> See also: SOCKS5-CONNECT,</dd> 
<dt><b></b>STDERR<b></b></dt> 
<dd>Uses file descriptor 2. <br/> This is a write-only address, see options -u and -U, and dual addresses. <br/> Option groups: FD (TERMIOS,REG,SOCKET) <br/> See also: FD</dd> 
<dt><b></b>STDIN<b></b></dt> 
<dd>Uses file descriptor 0. <br/> This is a read-only address, see options -u and -U, and dual addresses. <br/> Option groups: FD (TERMIOS,REG,SOCKET) <br/> Useful options: readbytes <br/> See also: FD</dd> 
<dt><b></b>STDIO<b></b></dt> 
<dd>Uses file descriptor 0 for reading, and 1 for writing. <br/> Option groups: FD (TERMIOS,REG,SOCKET) <br/> Useful options: readbytes <br/> See also: FD</dd> 
<dt><b></b>STDOUT<b></b></dt> 
<dd>Uses file descriptor 1. <br/> This is a write-only address, see options -u and -U, and dual addresses. <br/> Option groups: FD (TERMIOS,REG,SOCKET) <br/> See also: FD</dd> 
<dt><b></b>SHELL:&lt;shell-command&gt;<b></b></dt> 
 
<dt><b></b>SHELL<b></b></dt> 
<dd>Forks a sub process that establishes communication with its parent process and invokes the specified program with the configured shell ($SHELL). Note that &lt;shell-command&gt; [string] must not contain ’,’ or &quot;!!&quot;, and that ’:’ and shell meta characters may have to be protected. After successful program start, <b>socat</b> writes data to stdin of the process and reads from its stdout. <br/> When invoked without parameter, this opens an interactive shell. Option groups: FD,SOCKET,EXEC,FORK,TERMIOS <br/> Useful options: path, fdin, fdout, chroot, su, su-d, nofork, socktype, pty, stderr, ctty, setsid, pipes, umask, sigint, sigquit <br/> See also: EXEC, SYSTEM</dd> 
<dt><b></b>SYSTEM:&lt;shell-command&gt;<b></b></dt> 
<dd>Forks a sub process that establishes communication with its parent process and invokes the specified program with system() . Please note that &lt;shell-command&gt; [string] must not contain ’,’ or &quot;!!&quot;, and that shell meta characters may have to be protected. After successful program start, <b>socat</b> writes data to stdin of the process and reads from its stdout. <br/> Option groups: FD,SOCKET,EXEC,FORK,TERMIOS <br/> Useful options: path, fdin, fdout, chroot, su, su-d, nofork, socktype, pty, stderr, ctty, setsid, pipes, umask, sigint, sigquit, netns <br/> See also: EXEC, SHELL</dd> 
<dt><b></b>TCP:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Connects to &lt;port&gt; [TCP service] on &lt;host&gt; [IP address] using TCP/IP version 4 or 6 depending on address specification, name resolution, or option pf. <br/> Option groups: FD,SOCKET,IP4,IP6,TCP,RETRY <br/> Useful options: connect-timeout, retry, sourceport, netns, crnl, bind, pf, tos, mtudiscover, mtudiscover6, mss, nodelay, nonblock, readbytes <br/> See also: TCP4, TCP6, TCP-LISTEN, UDP, SCTP-CONNECT, UNIX-CONNECT</dd> 
<dt><b></b>TCP4:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like TCP, but only supports IPv4 protocol (example). <br/> Option groups: FD,SOCKET,IP4,TCP,RETRY</dd> 
<dt><b></b>TCP6:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like TCP, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6,TCP,RETRY</dd> 
<dt><b></b>TCP-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Listens on &lt;port&gt; [TCP service] and accepts a TCP/IP connection. The IP version is 4 or the one specified with address option pf, socat option (-4, -6), or environment variable SOCAT_DEFAULT_LISTEN_IP. Note that opening this address usually blocks until a client connects. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,IP6,TCP,RETRY <br/> Useful options: crnl, fork, bind, range, tcpwrap, pf, max-children, backlog, accept-timeout, mss, su, reuseaddr, retry, cool-write <br/> See also: TCP4-LISTEN, TCP6-LISTEN, UDP-LISTEN, SCTP-LISTEN, UNIX-LISTEN, OPENSSL-LISTEN, TCP-CONNECT</dd> 
<dt><b></b>TCP4-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Like TCP-LISTEN, but only supports IPv4 protocol (example). <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,TCP,RETRY</dd> 
<dt><b></b>TCP6-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Like TCP-LISTEN, but only supports IPv6 protocol. <br/> Additional useful option: ipv6only <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP6,TCP,RETRY</dd> 
<dt><b></b>TUN[:&lt;if-addr&gt;/&lt;bits&gt;]<b></b></dt> 
<dd>Creates a Linux TUN/TAP device and optionally assigns it the address and netmask given by the parameters. The resulting network interface is almost ready for use by other processes; socat serves its &quot;wire side&quot;. This address requires read and write access to the tunnel cloning device, usually /dev/net/tun , as well as permission to set some ioctl()s. <b>Option iff-up is required to immediately activate the interface!</b> <br/> Note: If you intend to transfer packets between two Socat &quot;wire sides&quot; you need a protocol that keeps packet boundaries, e.g.UDP; TCP might work with option nodelay. <br/> Option groups: FD,NAMED,OPEN,TUN <br/> Useful options: iff-up, tun-device, tun-name, tun-type, interface-mtu, iff-no-pi, netns <br/> See also: ip-recv</dd> 
<dt><b></b>UDP:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Connects to &lt;port&gt; [UDP service] on &lt;host&gt; [IP address] using UDP/IP version 4 or 6 depending on address specification, name resolution, or option pf. <br/> Please note that, due to UDP protocol properties, no real connection is established; data has to be sent for `connecting’ to the server, and no end-of-file condition can be transported. <br/> Since version 1.8.1.0, the socket sends, when shutting down, a zero length UDP packet that might trigger EOF on the peer (implicit option shut-null). Restore old behaviour with option shut-none. <br/> Option groups: FD,SOCKET,IP4,IP6 <br/> Useful options: ttl, tos, bind, sourceport, pf <br/> See also: UDP4, UDP6, UDP-LISTEN, TCP, IP</dd> 
<dt><b></b>UDP4:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like UDP, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,IP4</dd> 
<dt><b></b>UDP6:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like UDP, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6</dd> 
<dt><b></b>UDP-DATAGRAM:&lt;address&gt;:&lt;port&gt;<b></b></dt> 
<dd>Sends outgoing data to the specified address which may in particular be a broadcast or multicast address. Packets arriving on the local socket are checked for the correct remote port only when option sourceport is used (this is a change with <b>Socat</b> version 1.7.4.0) and if their source addresses match RANGE or TCPWRAP options. This address type can for example be used for implementing symmetric or asymmetric broadcast or multicast communications. <br/> Option groups: FD,SOCKET,IP4,IP6,RANGE <br/> Useful options: bind, range, tcpwrap, broadcast, ip-multicast-loop, ip-multicast-ttl, ip-multicast-if, ip-add-membership, ip-add-source-membership, ipv6-join-group, ipv6-join-source-group, ttl, tos, sourceport, pf <br/> See also: UDP4-DATAGRAM, UDP6-DATAGRAM, UDP-SENDTO, UDP-RECVFROM, UDP-RECV, UDP-CONNECT, UDP-LISTEN, IP-DATAGRAM</dd> 
<dt><b></b>UDP4-DATAGRAM:&lt;address&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-DATAGRAM, but only supports IPv4 protocol (example1, example2). <br/> Option groups: FD,SOCKET,IP4, RANGE</dd> 
<dt><b></b>UDP6-DATAGRAM:&lt;address&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-DATAGRAM, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6,RANGE</dd> 
<dt><b></b>UDP-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Waits for a UDP/IP packet arriving on &lt;port&gt; [UDP service] and `connects’ back to sender. The accepted IP version is 4 or the one specified with option pf. Please note that, due to UDP protocol properties, no real connection is established; data has to arrive from the peer first, thus, opening this address usually blocks until a client connects. Furthermore, no end-of-file condition is specified in UDP. <br/> Since version 1.8.1.0, the socket sends, when shutting down, a zero length UDP packet that might trigger EOF on the peer (implicit option shut-null). Restore old behaviour with option shut-none. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4,IP6 <br/> Useful options: fork, bind, range, pf <br/> See also: UDP, UDP4-LISTEN, UDP6-LISTEN, TCP-LISTEN</dd> 
<dt><b></b>UDP4-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-LISTEN, but only support IPv4 protocol. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP4</dd> 
<dt><b></b>UDP6-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-LISTEN, but only support IPv6 protocol. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RANGE,IP6</dd> 
<dt><b></b>UDP-SENDTO:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Communicates with the specified peer socket, defined by &lt;port&gt; [UDP service] on &lt;host&gt; [IP address], using UDP/IP version 4 or 6 depending on address specification, name resolution, or option pf. It sends packets to and receives packets from that peer socket only. This address effectively implements a datagram client. It works well with socat UDP-RECVFROM and UDP-RECV address peers. When the peer might send data first, UDP-DATAGRAM is preferable. <br/> Option groups: FD,SOCKET,IP4,IP6 <br/> Useful options: ttl, tos, bind, sourceport, pf <br/> See also: UDP4-SENDTO, UDP6-SENDTO, UDP-RECVFROM, UDP-RECV, UDP-CONNECT, UDP-LISTEN, IP-SENDTO</dd> 
<dt><b></b>UDP4-SENDTO:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-SENDTO, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,IP4</dd> 
<dt><b></b>UDP6-SENDTO:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-SENDTO, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6</dd> 
<dt><b></b>UDP-RECVFROM:&lt;port&gt;<b></b></dt> 
<dd>Creates a UDP socket on &lt;port&gt; [UDP service] using UDP/IP version 4 or 6 depending on option pf. It receives one packet from an unspecified peer and may send one or more answer packets to that peer. This mode is particularly useful with fork option where each arriving packet - from arbitrary peers - is handled by its own sub process. This allows a behaviour similar to typical UDP based servers like ntpd or named. This address works well with socat UDP-SENDTO address peers. <br/> Note: When the second address fails before entering the transfer loop the packet is dropped. Use option retry or forever on the second address to avoid data loss. When you know the peer address, UDP-DATAGRAM is preferable. <br/> Option groups: FD,SOCKET,IP4,IP6,CHILD,RANGE <br/> Useful options: fork, ttl, tos, bind, sourceport, pf <br/> See also: UDP4-RECVFROM, UDP6-RECVFROM, UDP-SENDTO, UDP-RECV, UDP-CONNECT, UDP-LISTEN, IP-RECVFROM, UNIX-RECVFROM</dd> 
<dt><b></b>UDP4-RECVFROM:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-RECVFROM, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,IP4,CHILD,RANGE</dd> 
<dt><b></b>UDP6-RECVFROM:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-RECVFROM, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6,CHILD,RANGE</dd> 
<dt><b></b>UDP-RECV:&lt;port&gt;<b></b></dt> 
<dd>Creates a UDP socket on &lt;port&gt; [UDP service] using UDP/IP version 4 or 6 depending on option pf. It receives packets from multiple unspecified peers and merges the data. No replies are possible. It works well with, e.g., socat UDP-SENDTO address peers; it behaves similar to a syslog server. <br/> This is a read-only address, see options -u and -U, and dual addresses. <br/> Note: if you need the fork option, use UDP-RECVFROM in unidirectional mode (with option -u) instead. <br/> Option groups: FD,SOCKET,IP4,IP6,RANGE <br/> Useful options: pf, bind, sourceport, ttl, tos <br/> See also: UDP4-RECV, UDP6-RECV, UDP-SENDTO, UDP-RECVFROM, UDP-CONNECT, UDP-LISTEN, IP-RECV, UNIX-RECV</dd> 
<dt><b></b>UDP4-RECV:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-RECV, but only supports IPv4 protocol. <br/> Option groups: FD,SOCKET,IP4,RANGE</dd> 
<dt><b></b>UDP6-RECV:&lt;port&gt;<b></b></dt> 
<dd>Like UDP-RECV, but only supports IPv6 protocol. <br/> Option groups: FD,SOCKET,IP6,RANGE</dd> 
<dt><b></b>UDPLITE-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE4-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE6-CONNECT:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE-DATAGRAM:&lt;address&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE4-DATAGRAM:&lt;address&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE6-DATAGRAM:&lt;address&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE-LISTEN:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE4-LISTEN:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE6-LISTEN:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE-SENDTO:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE4-SENDTO:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE6-SENDTO:&lt;host&gt;:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE-RECVFROM:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE4-RECVFROM:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE6-RECVFROM:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE-RECV:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE4-RECV:&lt;port&gt;<b></b></dt> 
 
<dt><b></b>UDPLITE6-RECV:&lt;port&gt;<b></b></dt> 
<dd>The UDPLITE addresses are almost identical to the related UDP addresses but they use UDP-Lite protocol and have the additional UDPLITE option group.  </dd> 
<dt><b></b>UNIX-CONNECT:&lt;filename&gt;<b></b></dt> 
<dd>Connects to &lt;filename&gt; assuming it is a UNIX domain socket. If &lt;filename&gt; does not exist, this is an error; if &lt;filename&gt; is not a UNIX domain socket, this is an error; if &lt;filename&gt; is a UNIX domain socket, but no process is listening, this is an error. <br/> Option groups: FD,SOCKET,NAMED,RETRY,UNIX <br/> ) Useful options: bind <br/> See also: UNIX-LISTEN, UNIX-SENDTO, TCP</dd> 
<dt><b></b>UNIX-LISTEN:&lt;filename&gt;<b></b></dt> 
<dd>Listens on &lt;filename&gt; using a UNIX domain stream socket and accepts a connection. If &lt;filename&gt; exists and is not a socket, this is an error. If &lt;filename&gt; exists and is a UNIX domain socket, binding to the address fails (use option unlink-early!). Note that opening this address usually blocks until a client connects. Beginning with socat version 1.4.3, the file system entry is removed when this address is closed (but see option unlink-close) (example). <br/> Option groups: FD,SOCKET,NAMED,LISTEN,CHILD,RETRY,UNIX <br/> Useful options: fork, umask, mode, user, group, unlink-early <br/> See also: UNIX-CONNECT, UNIX-RECVFROM, UNIX-RECV, TCP-LISTEN</dd> 
<dt><b></b>UNIX-SENDTO:&lt;filename&gt;<b></b></dt> 
<dd>Communicates with the specified peer socket, defined by [&lt;filename&gt;] assuming it is a UNIX domain datagram socket. It sends packets to and receives packets from that peer socket only. Please note that it might be necessary to bind the local socket to an address (e.g. /tmp/sock1, which must not exist before). This address type works well with socat UNIX-RECVFROM and UNIX-RECV address peers. <br/> Option groups: FD,SOCKET,NAMED,UNIX <br/> Useful options: bind <br/> See also: UNIX-RECVFROM, UNIX-RECV, UNIX-CONNECT, UDP-SENDTO, IP-SENDTO</dd> 
<dt><b></b>UNIX-RECVFROM:&lt;filename&gt;<b></b></dt> 
<dd>Creates a UNIX domain datagram socket [&lt;filename&gt;]. Receives one packet and may send one or more answer packets to that peer. This mode is particularly useful with fork option where each arriving packet - from arbitrary peers - is handled by its own sub process. This address works well with socat UNIX-SENDTO address peers. <br/> Option groups: FD,SOCKET,NAMED,CHILD,UNIX <br/> See the note about RECVFROM addresses. <br/> Useful options: fork <br/> umask <br/> See also: UNIX-SENDTO, UNIX-RECV, UNIX-LISTEN, UDP-RECVFROM, IP-RECVFROM</dd> 
<dt><b></b>UNIX-RECV:&lt;filename&gt;<b></b></dt> 
<dd>Creates a UNIX domain datagram socket [&lt;filename&gt;]. Receives packets from multiple unspecified peers and merges the data. No replies are possible, this is a read-only address, see options -u and -U, and dual addresses. It can be, e.g., addressed by socat UNIX-SENDTO address peers. It behaves similar to a syslog server. <br/> Option groups: FD,SOCKET,NAMED,UNIX <br/> Useful options: umask <br/> See also: UNIX-SENDTO, UNIX-RECVFROM, UNIX-LISTEN, UDP-RECV, IP-RECV</dd> 
<dt><b></b>UNIX-CLIENT:&lt;filename&gt;<b></b></dt> 
<dd>Communicates with the specified peer socket, defined by [&lt;filename&gt;] assuming it is a UNIX domain socket. It first tries to connect and, if that fails, assumes it is a datagram socket, thus supporting both types. <br/> Option groups: FD,SOCKET,NAMED,UNIX <br/> Useful options: bind <br/> See also: UNIX-CONNECT, UNIX-SENDTO, GOPEN</dd> 
<dt><b></b>VSOCK-CONNECT:&lt;cid&gt;:&lt;port&gt;<b></b></dt> 
<dd>Establishes a VSOCK stream connection to the specified &lt;cid&gt; [VSOCK cid] and &lt;port&gt; [VSOCK port]. <br/> Option groups: FD,SOCKET,CHILD,RETRY <br/> Useful options: bind, connect-timeout, retry, readbytes <br/> See also: VSOCK-LISTEN,</dd> 
<dt><b></b>VSOCK-LISTEN:&lt;port&gt;<b></b></dt> 
<dd>Listens on &lt;port&gt; [VSOCK port] and accepts a VSOCK connection. Note that opening this address usually blocks until a client connects. <br/> Option groups: FD,SOCKET,LISTEN,CHILD,RETRY <br/> Useful options: fork, bind, max-children, backlog, su, reuseaddr, retry <br/> See also: VSOCK-CONNECT</dd> 
<dt><b></b>ABSTRACT-CONNECT:&lt;string&gt;<b></b></dt> 
 
<dt><b></b>ABSTRACT-LISTEN:&lt;string&gt;<b></b></dt> 
 
<dt><b></b>ABSTRACT-SENDTO:&lt;string&gt;<b></b></dt> 
 
<dt><b></b>ABSTRACT-RECVFROM:&lt;string&gt;<b></b></dt> 
 
<dt><b></b>ABSTRACT-RECV:&lt;string&gt;<b></b></dt> 
 
<dt><b></b>ABSTRACT-CLIENT:&lt;string&gt;<b></b></dt> 
<dd>The ABSTRACT addresses are almost identical to the related UNIX addresses except that they do not address file system based sockets but an alternate UNIX domain address space. To achieve this the socket address strings are prefixed with &quot;\0&quot; internally. This feature is available (only?) on Linux. Option groups are the same as with the related UNIX addresses, except that the ABSTRACT addresses are not member of the NAMED group. <br/> Useful options: netns  </dd>
</dl> <h2>ADDRESS OPTIONS</h2>
<p>Address options can be applied to address specifications to influence the process of opening the addresses and the properties of the resulting data channels.</p>
<p>For technical reasons not every option can be applied to every address type; e.g., applying a socket option to a regular file will fail. To catch most useless combinations as early as in the open phase, the concept of <i>option groups</i> was introduced. Each option belongs to one or more option groups. Options can be used only with address types that support at least one of their option groups (but see option -g).</p>
<p>Address options have data types that their values must conform to. Every address option consists of just a keyword or a keyword followed by &quot;=value&quot;, where value must conform to the options type. Some address options manipulate parameters of system calls; e.g., option sync sets the O_SYNC flag with the open() call. Other options cause a system or library call; e.g., with option `ttl=value’ the setsockopt(fd, SOL_IP, IP_TTL, value, sizeof(int)) call is applied. Other options set internal <b>socat</b> variables that are used during data transfer; e.g., `crnl’ causes explicit character conversions. A few options have more complex implementations; e.g., su-d (substuser-delayed) inquires some user and group infos, stores them, and applies them later after a possible chroot() call.</p>
<p>If multiple options are given to an address, their sequence in the address specification has (almost) no effect on the sequence of their execution/application. Instead, <b>socat</b> has built in an <i>option phase</i> model that tries to bring the options in a useful order. Some options exist in different forms (e.g., unlink, unlink-early, unlink-late) to control the time of their execution.</p>
<p>If the same option is specified more than once within one address specification, with equal or different values, the effect depends on the kind of option. Options resulting in function calls like setsockopt() cause multiple invocations. With options that set parameters for a required call like open() or set internal flags, the value of the last option occurrence is effective.</p>
<p>The existence or semantics of many options are system dependent. <b>Socat</b> usually does NOT try to emulate missing libc or kernel features, it just provides an interface to the underlying system. So, if an operating system lacks a feature, the related option is simply not available on this platform.</p>
<p>The following paragraphs introduce just the more common address options. For a more comprehensive reference and to find information about canonical option names, alias names, option phases, and platforms see file <b>xio.help</b>.</p>

<p><i></i><b>FD option group</b><i></i><b></b></p>
<p>This option group contains options that are applied to a UN*X style file descriptor, no matter how it was generated. Because all current <b>socat</b> address types are file descriptor based, these options may be applied to any address. <br/> Note: Some of these options are also member of another option group, that provides another, non-fd based mechanism. For these options, it depends on the actual address type and its option groups which mechanism is used. The second, non-fd based mechanism is prioritized.</p>
<dl> 
<dt><b></b>cloexec[=&lt;bool&gt;]<b></b></dt> 
<dd>Sets the FD_CLOEXEC flag with the fcntl() system call to value &lt;bool&gt;. If set, the file descriptor is closed on exec() family function calls. <b>Socat</b> internally handles this flag for the fds it controls, so in most cases there will be no need to apply this option.</dd> 
<dt><b></b>setlk[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a discretionary write lock to the whole file using the fcntl(fd, F_SETLK, ...) system call. If the file is already locked, this call results in an error. On Linux, when the file permissions for group are &quot;S&quot; (g-x,g+s), and the file system is locally mounted with the &quot;mand&quot; option, the lock is mandatory, i.e. prevents other processes from opening the file.</dd> 
<dt><b></b>setlkw[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a discretionary waiting write lock to the whole file using the fcntl(fd, F_SETLKW, ...) system call. If the file is already locked, this call blocks. See option setlk for information about making this lock mandatory.</dd> 
<dt><b></b>setlk-rd[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a discretionary read lock to the whole file using the fcntl(fd, F_SETLK, ...) system call. If the file is already write locked, this call results in an error. See option setlk for information about making this lock mandatory.</dd> 
<dt><b></b>setlkw-rd[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a discretionary waiting read lock to the whole file using the fcntl(fd, F_SETLKW, ...) system call. If the file is already write locked, this call blocks. See option setlk for information about making this lock mandatory.</dd> 
<dt><b></b>flock-ex[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a blocking exclusive advisory lock to the file using the flock(fd, LOCK_EX) system call. <b>Socat</b> hangs in this call if the file is locked by another process.</dd> 
<dt><b></b>flock-ex-nb[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a nonblocking exclusive advisory lock to the file using the flock(fd, LOCK_EX|LOCK_NB) system call. If the file is already locked, this option results in an error.</dd> 
<dt><b></b>flock-sh[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a blocking shared advisory lock to the file using the flock(fd, LOCK_SH) system call. <b>Socat</b> hangs in this call if the file is locked by another process.</dd> 
<dt><b></b>flock-sh-nb[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to set a nonblocking shared advisory lock to the file using the flock(fd, LOCK_SH|LOCK_NB) system call. If the file is already locked, this option results in an error.</dd> 
<dt><b></b>lock[=&lt;bool&gt;]<b></b></dt> 
<dd>Sets a blocking lock on the file. Uses the setlk or flock mechanism depending on availability on the particular platform. If both are available, the POSIX variant (setlkw) is used.</dd> 
<dt><b></b>user=&lt;user&gt;<b></b></dt> 
<dd>Sets the &lt;user&gt; (owner) of the stream. If the address is member of the NAMED option group, <b>socat</b> uses the chown() system call after opening the file or binding to the UNIX domain socket (race condition!). Without filesystem entry, <b>socat</b> sets the user of the stream using the fchown() system call. These calls might require root privilege.</dd> 
<dt><b></b>user-late=&lt;user&gt;<b></b></dt> 
<dd>Sets the owner of the fd to &lt;user&gt; with the fchown() system call after opening or connecting the channel. This is useful only on file system entries.</dd> 
<dt><b></b>group=&lt;group&gt;<b></b></dt> 
<dd>Sets the &lt;group&gt; of the stream. If the address is member of the NAMED option group, <b>socat</b> uses the chown() system call after opening the file or binding to the UNIX domain socket (race condition!). Without filesystem entry, <b>socat</b> sets the group of the stream with the fchown() system call. These calls might require group membership or root privilege.</dd> 
<dt><b></b>group-late=&lt;group&gt;<b></b></dt> 
<dd>Sets the group of the fd to &lt;group&gt; with the fchown() system call after opening or connecting the channel. This is useful only on file system entries.</dd> 
<dt><b></b>mode=&lt;mode&gt;<b></b></dt> 
<dd>Sets the &lt;mode&gt; [mode_t] (permissions) of the stream. If the address is member of the NAMED option group and uses the open() or creat() call, the mode is applied with these. If the address is member of the NAMED option group without using these system calls, <b>socat</b> uses the chmod() system call after opening the filesystem entry or binding to the UNIX domain socket (race condition!). Otherwise, <b>socat</b> sets the mode of the stream using fchmod() which, btw, might not have any effect. <br/> These calls might require ownership or root privilege. <br/> Note: this option can only tighten the permissions implied by processes umask. See option umask to loosen permissions.</dd> 
<dt><b></b>perm-late=&lt;mode&gt;<b></b></dt> 
<dd>Sets the permissions of the fd to value &lt;mode&gt; [mode_t] using the fchmod() system call after opening or connecting the channel. This is useful only on file system entries.</dd> 
<dt><b></b>append[=&lt;bool&gt;]<b></b></dt> 
<dd>Always writes data to the actual end of file. If the address is member of the OPEN option group, <b>socat</b> uses the O_APPEND flag with the open() system call (example). Otherwise, <b>socat</b> applies the fcntl(fd, F_SETFL, O_APPEND) call.</dd> 
<dt><b></b>nonblock[=&lt;bool&gt;]<b></b></dt> 
<dd>Tries to open or use file in nonblocking mode. Its only effects are that the connect() call of TCP addresses does not block, and that opening a named pipe for reading does not block. If the address is member of the OPEN option group, <b>socat</b> uses the O_NONBLOCK flag with the open() system call. Otherwise, <b>socat</b> applies the fcntl(fd, F_SETFL, O_NONBLOCK) call.</dd> 
<dt><b></b>binary[=&lt;bool&gt;]<b></b></dt> 
<dd>Opens the file in binary mode to avoid implicit line terminator conversions (Cygwin).</dd> 
<dt><b></b>text[=&lt;bool&gt;]<b></b></dt> 
<dd>Opens the file in text mode to force implicit line terminator conversions (Cygwin).</dd> 
<dt><b></b>noinherit[=&lt;bool&gt;]<b></b></dt> 
<dd>Does not keep this file open in a spawned process (Cygwin).</dd> 
<dt><b></b>cool-write[=&lt;bool&gt;]<b></b></dt> 
<dd>Takes it easy when write fails with EPIPE or ECONNRESET and logs the message with <i>notice</i> level instead of <i>error</i>. This prevents the log file from being filled with useless error messages when <b>socat</b> is used as a high volume server or proxy where clients often abort the connection. Use this option only with option fork because otherwise it might cause <b>socat</b> to exit with code 0 even on failure. <br/> This option is deprecated, consider using option children-shutup instead.</dd> 
<dt><b></b>end-close[=&lt;bool&gt;]<b></b></dt> 
<dd>Changes the (address dependent) method of ending a connection to just close the file descriptors. This is useful when the connection is to be reused by or shared with other processes (example). <br/> Normally, socket connections will be ended with <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) which terminates the socket even if it is shared by multiple processes. <a href="/docs/linux/man/2-close/">close</a>(2) &quot;unlinks&quot; the socket from the process but keeps it active as long as there are still links from other processes. <br/> Similarly, when an address of type EXEC or SYSTEM is ended, socat usually will explicitly kill the sub process. With this option, it will just close the file descriptors.</dd> 
<dt><b></b>shut-none[=&lt;bool&gt;]<b></b></dt> 
<dd>Changes the (address dependent) method of shutting down the write part of a connection to not do anything.</dd> 
<dt><b></b>shut-down[=&lt;bool&gt;]<b></b></dt> 
<dd>Changes the (address dependent) method of shutting down the write part of a connection to shutdown(fd, SHUT_WR). Is only useful with sockets.</dd> 
<dt><b></b>shut-close[=&lt;bool&gt;]<b></b></dt> 
<dd>Changes the (address dependent) method of shutting down the write part of a connection to close(fd).</dd> 
<dt><b></b>shut-null[=&lt;bool&gt;]<b></b></dt> 
<dd>When one address indicates EOF, <b>socat</b> will send a zero sized packet to the write channel of the other address to transfer the EOF condition. This is useful with UDP and other datagram protocols. Has been tested against netcat and socat with option null-eof.</dd> 
<dt><b></b>null-eof[=&lt;bool&gt;]<b></b></dt> 
<dd>Normally <b>socat</b> will ignore empty (zero size payload) packets arriving on datagram sockets, so it survives port scans. With this option <b>socat</b> interprets empty datagram packets as EOF indicator (see shut-null).</dd> 
<dt><b></b>ioctl-void=&lt;request&gt;<b></b></dt> 
<dd>Calls ioctl() with the request value as second argument and NULL as third argument. This option allows utilizing ioctls that are not explicitly implemented in socat.</dd> 
<dt><b></b>ioctl-int=&lt;request&gt;:&lt;value&gt;<b></b></dt> 
<dd>Calls ioctl() with the request value as second argument and the integer value as third argument.</dd> 
<dt><b></b>ioctl-intp=&lt;request&gt;:&lt;value&gt;<b></b></dt> 
<dd>Calls ioctl() with the request value as second argument and a pointer to the integer value as third argument.</dd> 
<dt><b></b>ioctl-bin=&lt;request&gt;:&lt;value&gt;<b></b></dt> 
<dd>Calls ioctl() with the request value as second argument and a pointer to the given data value as third argument. This data must be specified in &lt;dalan&gt; form.</dd> 
<dt><b></b>ioctl-string=&lt;request&gt;:&lt;value&gt;<b></b></dt> 
<dd>Calls ioctl() with the request value as second argument and a pointer to the given string as third argument. &lt;dalan&gt; form.  </dd>
</dl>
<p><i></i><b>NAMED option group</b><i></i><b></b></p>
<p>These options work on file system entries. <br/> Please note that, with UNIX domain client addresses, this means the bind entry, not the target/peer entry. <br/> See also options user, group, and mode.</p>
<dl> 
<dt><b></b>user-early=&lt;user&gt;<b></b></dt> 
<dd>Changes the &lt;user&gt; (owner) of the file system entry before accessing it, using the chown() system call. This call might require root privilege.</dd> 
<dt><b></b>group-early=&lt;group&gt;<b></b></dt> 
<dd>Changes the &lt;group&gt; of the file system entry before accessing it, using the chown() system call. This call might require group membership or root privilege.</dd> 
<dt><b></b>perm-early=&lt;mode&gt;<b></b></dt> 
<dd>Changes the &lt;mode&gt; [mode_t] of the file system entry before accessing it, using the chmod() system call. This call might require ownership or root privilege.</dd> 
<dt><b></b>unlink-early[=&lt;bool&gt;]<b></b></dt> 
<dd>Unlinks (removes) the file before opening it and even before applying user-early etc.</dd> 
<dt><b></b>unlink[=&lt;bool&gt;]<b></b></dt> 
<dd>Unlinks (removes) the file before accessing it, but after user-early etc.</dd> 
<dt><b></b>unlink-late[=&lt;bool&gt;]<b></b></dt> 
<dd>Unlinks (removes) the file after opening it to make it inaccessible for other processes after a short race condition.</dd> 
<dt><b></b>unlink-close[=&lt;bool&gt;]<b></b></dt> 
<dd>Controls removal of the addresses file system entry when closing the address. For named pipes, UNIX domain sockets, and the symbolic links of pty addresses, the default is remove (1); for created files, opened files, and generic opened files the default is keep (0). Setting this option to 1 removes the entry, 0 keeps it. No value means 1.  </dd>
</dl>
<p><i></i><b>OPEN option group</b><i></i><b></b></p>
<p>The OPEN group options allow setting flags with the open() system call. E.g., option `creat’ sets the O_CREAT flag. When the used address does not use open() (e.g.STDIO), the fcntl(..., F_SETFL, ...) call is used instead. <br/> See also options append and nonblock.</p>
<dl> 
<dt><b></b>creat[=&lt;bool&gt;]<b></b></dt> 
<dd>Creates the file if it does not exist (example).</dd> 
<dt><b></b>dsync[=&lt;bool&gt;]<b></b></dt> 
<dd>Blocks write() calls until metainfo is physically written to media.</dd> 
<dt><b></b>excl[=&lt;bool&gt;]<b></b></dt> 
<dd>With option creat, if file exists this is an error.</dd> 
<dt><b></b>largefile[=&lt;bool&gt;]<b></b></dt> 
<dd>On 32 bit systems, allows a file larger than 2^31 bytes.</dd> 
<dt><b></b>noatime[=&lt;bool&gt;]<b></b></dt> 
<dd>Sets the O_NOATIME options, so reads do not change the access timestamp.</dd> 
<dt><b></b>noctty[=&lt;bool&gt;]<b></b></dt> 
<dd>Does not make this file the controlling terminal.</dd> 
<dt><b></b>nofollow[=&lt;bool&gt;]<b></b></dt> 
<dd>Does not follow symbolic links.</dd> 
<dt><b></b>nshare[=&lt;bool&gt;]<b></b></dt> 
<dd>Does not allow sharing this file with other processes.</dd> 
<dt><b></b>rshare[=&lt;bool&gt;]<b></b></dt> 
<dd>Does not allow other processes to open this file for writing.</dd> 
<dt><b></b>rsync[=&lt;bool&gt;]<b></b></dt> 
<dd>Blocks write() until metainfo is physically written to media.</dd> 
<dt><b></b>sync[=&lt;bool&gt;]<b></b></dt> 
<dd>Blocks write() until data is physically written to media.</dd> 
<dt><b></b>rdonly[=&lt;bool&gt;]<b></b></dt> 
<dd>Opens the file for reading only.</dd> 
<dt><b></b>wronly[=&lt;bool&gt;]<b></b></dt> 
<dd>Opens the file for writing only.</dd> 
<dt><b></b>trunc[=&lt;bool&gt;]<b></b></dt> 
<dd>Truncates the file to size 0 during opening it.  </dd>
</dl>
<p><i></i><b>REG and BLK option group</b><i></i><b></b></p>
<p>These options are usually applied to a UN*X file descriptor, but their semantics make sense only on a file supporting random access.</p>
<dl> 
<dt><b></b>seek=&lt;offset&gt;<b></b></dt> 
<dd>Applies the lseek(fd, &lt;offset&gt;, SEEK_SET) (or lseek64 ) system call, thus positioning the file pointer absolutely to &lt;offset&gt; [off_t or off64_t]. Please note that a missing value defaults to 1, not 0.</dd> 
<dt><b></b>seek-cur=&lt;offset&gt;<b></b></dt> 
<dd>Applies the lseek(fd, &lt;offset&gt;, SEEK_CUR) (or lseek64 ) system call, thus positioning the file pointer &lt;offset&gt; [off_t or off64_t] bytes relatively to its current position (which is usually 0). Please note that a missing value defaults to 1, not 0.</dd> 
<dt><b></b>seek-end=&lt;offset&gt;<b></b></dt> 
<dd>Applies the lseek(fd, &lt;offset&gt;, SEEK_END) (or lseek64 ) system call, thus positioning the file pointer &lt;offset&gt; [off_t or off64_t] bytes relatively to the files current end. Please note that a missing value defaults to 1, not 0.</dd> 
<dt><b></b>ftruncate=&lt;offset&gt;<b></b></dt> 
<dd>Applies the ftruncate(fd, &lt;offset&gt;) (or ftruncate64 if available) system call, thus truncating the file at the position &lt;offset&gt; [off_t or off64_t]. Please note that a missing value defaults to 1, not 0.</dd> 
<dt><b></b>secrm[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>unrm[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>compr[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>fs-sync[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>immutable[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>fs-append[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>nodump[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>fs-noatime[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>journal-data[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>notail[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>dirsync[=&lt;bool&gt;]<b></b></dt> 
<dd>These options change non standard file attributes on operating systems and file systems that support these features, like Linux with ext2fs and successors, xfs, or reiserfs. See man 1 chattr for information on these options. Please note that there might be a race condition between creating the file and applying these options.  </dd>
</dl>
<p><i></i><b>PIPE options</b><i></i><b></b></p>
<p>These options may be applied to pipes (fifos).</p>
<dl> 
<dt><b></b>f-setpipe-sz=&lt;int&gt;<b></b></dt> 
 
<dt><b></b>setpipe=&lt;int&gt;<b></b></dt> 
<dd>Set the number of bytes a pipe can buffer. Where more bytes are written the writing process might block. When more bytes are written in a single write() the writing process blocks and might never recover.  </dd>
</dl>
<p><i></i><b>General address options</b><i></i><b></b></p>
<p>These options may be applied to all address types. They change some process properties that are restored after opening the address.</p>
<dl> 
<dt><b></b>chdir=&lt;filename&gt;<b></b></dt> 
 
<dt><b></b>cd=&lt;filename&gt;<b></b></dt> 
<dd>Changes the working directory. After opening the address the master process changes back to the original working directory. Sub processes inherit the temporary setting.</dd> 
<dt><b></b>umask=&lt;mode&gt;<b></b></dt> 
<dd>Sets the umask of the process to &lt;mode&gt; [mode_t] before opening the address. Useful when file system entries are created or a shell or program is invoked. Usually the value is specified as octal number with leading ’0’. <br/> The processes umask value is inherited by child processes. <br/> Note: umask is an inverted value: creating a file with umask=0026 results in permissions 0640.  </dd>
</dl>
<p><i></i><b>PROCESS option group</b><i></i><b></b></p>
<p>Options of this group change the process properties instead of just affecting one data channel. For EXEC and SYSTEM addresses and for LISTEN and CONNECT type addresses with option fork, these options apply to the child processes instead of the main <b>socat</b> process.</p>
<dl> 
<dt><b></b>chroot=&lt;directory&gt;<b></b></dt> 
<dd>Performs a chroot() operation to &lt;directory&gt; after processing the address (example). This call might require root privilege.</dd> 
<dt><b></b>chroot-early=&lt;directory&gt;<b></b></dt> 
<dd>Performs a chroot() operation to &lt;directory&gt; before opening the address. This call might require root privilege.</dd> 
<dt><b></b>setgid=&lt;group&gt;<b></b></dt> 
<dd>Changes the primary &lt;group&gt; of the process after processing the address. This call might require root privilege. Please note that this option does not drop other group related privileges.</dd> 
<dt><b></b>setgid-early=&lt;group&gt;<b></b></dt> 
<dd>Like setgid but is performed before opening the address.</dd> 
<dt><b></b>setuid=&lt;user&gt;<b></b></dt> 
<dd>Changes the &lt;user&gt; (owner) of the process after processing the address. This call might require root privilege. Please note that this option does not drop group related privileges. Check if option su better fits your needs.</dd> 
<dt><b></b>setuid-early=&lt;user&gt;<b></b></dt> 
<dd>Like setuid but is performed before opening the address.</dd> 
<dt><b></b>su=&lt;user&gt;<b></b></dt> 
<dd>Changes the &lt;user&gt; (owner) and groups of the process after processing the address (example). This call might require root privilege.</dd> 
<dt><b></b>su-d=&lt;user&gt;<b></b></dt> 
<dd>Short name for substuser-delayed. Changes the &lt;user&gt; (owner) and groups of the process after processing the address (example). The user and his groups are retrieved <i>before</i> a possible chroot() . This call might require root privilege.</dd> 
<dt><b></b>setpgid=&lt;pid_t&gt;<b></b></dt> 
<dd>Makes the process a member of the specified process group &lt;pid_t&gt;. If no value is given, or if the value is 0 or 1, the process becomes leader of a new process group.</dd> 
<dt><b></b>setsid<b></b></dt> 
<dd>Makes the process the leader of a new session (example).</dd> 
<dt><b></b>netns=&lt;net-namespace-name&gt;<b></b></dt> 
<dd>Before opening the address it tries to switch to the named network namespace. After opening the address it switches back to the previous namespace (example with TCP forwarder, example with virtual network connection). <br/> Only on Linux; this option requires root and is experimental.  </dd>
</dl>
<p><i></i><b>READLINE option group</b><i></i><b></b></p>
<p>Due to licensing restrictions the readline feature is disabled in Debian (see BUGS). <br/> These options apply to the readline address type.</p>
<dl> 
<dt><b></b>history=&lt;filename&gt;<b></b></dt> 
<dd>Reads and writes history from/to &lt;filename&gt; (example).</dd> 
<dt><b></b>noprompt<b></b></dt> 
<dd>Since version 1.4.0, socat per default tries to determine a prompt - that is then passed to the readline call - by remembering the last incomplete line of the output. With this option, socat does not pass a prompt to readline, so it begins line editing in the first column of the terminal.</dd> 
<dt><b></b>noecho=&lt;pattern&gt;<b></b></dt> 
<dd>Specifies a regular pattern for a prompt that prevents the following input line from being displayed on the screen and from being added to the history. The prompt is defined as the text that was output to the readline address after the last newline character and before an input character was typed. The pattern is a regular expression, e.g. &quot;^[Pp]assword:.*$&quot; or &quot;([Uu]ser:|[Pp]assword:)&quot;. See <a href="/docs/linux/man/7-regex/">regex</a>(7) for details. (example)</dd> 
<dt><b></b>prompt=&lt;string&gt;<b></b></dt> 
<dd>Passes the string as prompt to the readline function. readline prints this prompt when stepping through the history. If this string matches a constant prompt issued by an interactive program on the other socat address, consistent look and feel can be achieved.  </dd>
</dl>
<p><i></i><b>APPLICATION option group</b><i></i><b></b></p>
<p>This group contains options that work at data level. Note that these options only apply to the &quot;raw&quot; data transferred by socat, but not to protocol data used by addresses like PROXY.</p>
<dl> 
<dt><b></b>cr<b></b></dt> 
<dd>Converts the default line termination character NL (’\n’, 0x0a) to/from CR (’\r’, 0x0d) when writing/reading on this channel.</dd> 
<dt><b></b>crnl<b></b></dt> 
<dd>Converts the default line termination character NL (’\n’, 0x0a) to/from CRNL (&quot;\r\n&quot;, 0x0d0a) when writing/reading on this channel (example). Note: socat simply strips all CR characters.</dd> 
<dt><b></b>ignoreeof<b></b></dt> 
<dd>When EOF occurs on this channel, <b>socat</b> ignores it and tries to read more data (like &quot;tail -f&quot;) (example).</dd> 
<dt><b></b>readbytes=&lt;bytes&gt;<b></b></dt> 
<dd><b>socat</b> reads only so many bytes from this address (the address provides only so many bytes for transfer and pretends to be at EOF afterwards). Must be greater than 0.</dd> 
<dt><b></b>lockfile=&lt;filename&gt;<b></b></dt> 
<dd>If lockfile exists, exits with error. If lockfile does not exist, creates it and continues, unlinks lockfile on exit.</dd> 
<dt><b></b>waitlock=&lt;filename&gt;<b></b></dt> 
<dd>If lockfile exists, waits until it disappears. When lockfile does not exist, creates it and continues, unlinks lockfile on exit.</dd> 
<dt><b></b>escape=&lt;int&gt;<b></b></dt> 
<dd>Specifies the numeric code of a character that triggers EOF on the input stream. It is useful with a terminal in raw mode (example).  </dd>
</dl>
<p><i></i><b>SOCKET option group</b><i></i><b></b></p>
<p>These options are intended for all kinds of sockets, e.g. IP or UNIX domain. Most are applied with a setsockopt() call.</p>
<dl> 
<dt><b></b>bind=&lt;sockname&gt;<b></b></dt> 
<dd>Binds the socket to the given socket address using the bind() system call. The form of &lt;sockname&gt; is socket domain dependent: IP4 and IP6 allow the form [hostname|hostaddress][:(service|port)] (example), VSOCK allows the form [cid][:(port)]. <br/> See also: unix-bind-tempname</dd> 
<dt><b></b>connect-timeout=&lt;seconds&gt;<b></b></dt> 
<dd>Abort the connection attempt after &lt;seconds&gt; [timeval] with error status.</dd> 
<dt><b></b>so-bindtodevice=&lt;interface&gt;<b></b></dt> 
<dd>Binds the socket to the given &lt;interface&gt;. This option might require root privilege.</dd> 
<dt><b></b>broadcast<b></b></dt> 
<dd>For datagram sockets, allows sending to broadcast addresses and receiving packets addressed to broadcast addresses.</dd> 
<dt><b></b>debug<b></b></dt> 
<dd>Enables socket debugging.</dd> 
<dt><b></b>dontroute<b></b></dt> 
<dd>Only communicates with directly connected peers, does not use routers.</dd> 
<dt><b></b>keepalive<b></b></dt> 
<dd>Enables sending keepalives on the socket.</dd> 
<dt><b></b>linger=&lt;seconds&gt;<b></b></dt> 
<dd>Blocks shutdown() or close() until data transfers have finished or the given timeout [int] expired.</dd> 
<dt><b></b>oobinline<b></b></dt> 
<dd>Places out-of-band data in the input data stream.</dd> 
<dt><b></b>priority=&lt;priority&gt;<b></b></dt> 
<dd>Sets the protocol defined &lt;priority&gt; [&lt;int&gt;] for outgoing packets.</dd> 
<dt><b></b>rcvbuf=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the size of the receive buffer after the socket() call to &lt;bytes&gt; [int]. With TCP sockets, this value corresponds to the socket’s maximal window size.</dd> 
<dt><b></b>rcvbuf-late=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the size of the receive buffer when the socket is already connected to &lt;bytes&gt; [int]. With TCP sockets, this value corresponds to the socket’s maximal window size.</dd> 
<dt><b></b>so-rcvtimeo=&lt;time&gt;, rcvtimeo=&lt;time&gt;<b></b></dt> 
<dd>Specifies the time [int] until recv() , read() etc. functions timeout when no data is received. Note that in the transfer phase <b>socat</b> only calls these functions when select() has reported that data is available. However this option is useful with DTLS addresses to timeout during connection negotiation.</dd> 
<dt><b></b>so-sndtimeo=&lt;time&gt;, sndtimeo=&lt;time&gt;<b></b></dt> 
<dd>Like so-rcvtimeo, but for send . Not usecase known.</dd> 
<dt><b></b>rcvlowat=&lt;bytes&gt;<b></b></dt> 
<dd>Specifies the minimum number of received bytes [int] until the socket layer will pass the buffered data to <b>socat</b>.</dd> 
<dt><b></b>reuseaddr[=[0|1]]<b></b></dt> 
<dd>Allows other sockets to bind to an address even if parts of it (e.g. the local port) are already in use by <b>socat</b>. <br/> With version 1.8.0, this socket option is set automatically for TCP LISTEN addresses. If you prefer the system default (no related setsockopt(...SO_REUSEADDR...) call at all), use form reuseaddr=. <br/> (example).</dd> 
<dt><b></b>sndbuf=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the size of the send buffer after the socket() call to &lt;bytes&gt; [int].</dd> 
<dt><b></b>sndbuf-late=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the size of the send buffer when the socket is connected to &lt;bytes&gt; [int].</dd> 
<dt><b></b>sndlowat=&lt;bytes&gt;<b></b></dt> 
<dd>Specifies the minimum number of bytes in the send buffer until the socket layer will send the data to &lt;bytes&gt; [int].</dd> 
<dt><b></b>protocol-family=&lt;string&gt;<b></b>, <b></b>pf=&lt;string&gt;<b></b></dt> 
<dd>pf means protocol family, sometimes called communication domain or address family. It forces the use of the specified IP version or protocol. &lt;string&gt; can be a number or something like &quot;ip4&quot; (meaning 2) or &quot;ip6&quot; (meaning 10). The resulting value is used as first argument to the socket() or socketpair() calls, and in the field ai_family in the getaddrinfo() hints. This option affects address resolution and the required syntax of bind and range options.</dd> 
<dt><b></b>socktype=&lt;type&gt;<b></b></dt> 
<dd>Sets the type of the socket, specified as second argument to the socket() or socketpair() calls, to &lt;type&gt; [int]. Address resolution is not affected by this option. Under Linux, 1 means stream oriented socket, 2 means datagram socket, 3 means raw socket, and 5 seqpacket (stream keeping packet boundaries). Datagrams are useful when you want to keep packet boundaries.</dd> 
<dt><b></b>protocol<b></b></dt> 
<dd>Sets the protocol of the socket, specified as third argument to the socket() or socketpair() calls, to &lt;protocol&gt; [int]. Address resolution is not affected by this option. 6 means TCP, 17 means UDP.</dd> 
<dt><b></b>reuseport<b></b></dt> 
<dd>Set the SO_REUSEPORT socket option.</dd> 
<dt><b></b>so-timestamp<b></b></dt> 
<dd>Sets the SO_TIMESTAMP socket option. This enables receiving and logging of timestamp ancillary messages.</dd> 
<dt><b></b>setsockopt=&lt;level&gt;:&lt;optname&gt;:&lt;optval&gt;<b></b></dt> 
<dd>Invokes setsockopt() for the socket with the given parameters. level [int] is used as second argument to setsockopt() and specifies the layer, e.g. SOL_TCP for TCP (6 on Linux), or SOL_SOCKET for the socket layer (1 on Linux). optname [int] is the third argument to setsockopt() and tells which socket option is to be set. For the actual numbers you might have to look up the appropriate include files of your system. For the 4th and 5th setsockopt() parameters, value [dalan] specifies an arbitrary sequence of bytes that are passed to the function per pointer, with the automatically derived length parameter.</dd> 
<dt><b></b>setsockopt-int=&lt;level&gt;:&lt;optname&gt;:&lt;optval&gt;<b></b></dt> 
<dd>Like setsockopt, but &lt;optval&gt; is a pointer to int [int]</dd> 
<dt><b></b>setsockopt-listen=&lt;level&gt;:&lt;optname&gt;:&lt;optval&gt;<b></b></dt> 
<dd>Like setsockopt, but for listen type addresses it is applied to the listening socket instead of the connected socket.</dd> 
<dt><b></b>setsockopt-string=&lt;level&gt;:&lt;optname&gt;:&lt;optval&gt;<b></b></dt> 
<dd>Like setsockopt, but &lt;optval&gt; is a string. This string is passed to the function with trailing null character, and the length parameter is automatically derived from the data.</dd> 
<dt><b></b>setsockopt-socket=&lt;level&gt;:&lt;optname&gt;:&lt;optval&gt;<b></b></dt> 
<dd>Like setsockopt, but is applied to the socket before other operations ( bind() , connect() , accept() , ...)</dd> 
<dt><b></b>setsockopt-connected=&lt;level&gt;:&lt;optname&gt;:&lt;optval&gt;<b></b></dt> 
<dd>Like setsockopt, but is applied only when the socket has been connected by a connect() or listen() call.  </dd>
</dl>
<p><i></i><b>UNIX option group</b><i></i><b></b></p>
<p>These options apply to UNIX domain based addresses.</p>
<dl> 
<dt><b></b>bind-tempname[=/tmp/pre-XXXXXX],</dt> 
<dd>unix-bind-tempname[=/tmp/pre-XXXXXX]&quot; Binds to a random path or random address (on abstract namespace sockets). This is useful with datagram client addresses (SENDTO, or CLIENT) that are opened in child processes forked off from a common parent process where the child processes cannot have different bind options. In the path X ’s get replaced with a random character sequence similar to <a href="/docs/linux/man/3-tempnam/">tempnam</a>(3). When no argument is given <b>socat</b> takes a default like /tmp/fileXXXXXX .</dd> 
<dt><b></b>unix-tightsocklen[=(0|1)]<b></b></dt> 
<dd>On socket operations, pass a socket address length that does not include the whole struct sockaddr_un record but (besides other components) only the relevant part of the filename or abstract string. Default is 1.  </dd>
</dl>
<p><i></i><b>IP4 and IP6 option groups</b><i></i><b></b></p>
<p>These options can be used with IPv4 and IPv6 based sockets.</p>
<dl> 
<dt><b></b>tos=&lt;tos&gt;<b></b></dt> 
<dd>Sets the TOS (type of service) field of outgoing packets to &lt;tos&gt; [byte] (see RFC 791).</dd> 
<dt><b></b>ttl=&lt;ttl&gt;<b></b></dt> 
<dd>Sets the TTL (time to live) field of outgoing packets to &lt;ttl&gt; [byte].</dd> 
<dt><b></b>ip-options=&lt;data&gt;<b></b></dt> 
<dd>Sets IP options like source routing. Must be given in binary form, recommended format is a leading &quot;x&quot; followed by an even number of hex digits. This option may be used multiple times, data are appended. E.g., to connect to host 10.0.0.1 via some gateway using a loose source route, use the gateway as address parameter and set a loose source route using the option ip-options=x8307040a000001 . <br/> IP options are defined in RFC 791.</dd> 
<dt><b></b>ip-mtu-discover=&lt;0|1|2&gt;, mtudiscover=&lt;0|1|2&gt;<b></b></dt> 
<dd>Takes 0, 1, 2 to never, want, or always use path MTU discover on the IPv4 socket.</dd> 
<dt><b></b>ip-pktinfo<b></b></dt> 
<dd>Sets the IP_PKTINFO socket option. This enables receiving and logging of ancillary messages containing destination address and interface (Linux) (example).</dd> 
<dt><b></b>ip-recverr<b></b></dt> 
<dd>Sets the IP_RECVERR socket option. This enables receiving and logging of ancillary messages containing detailed error information.</dd> 
<dt><b></b>ip-recvopts<b></b></dt> 
<dd>Sets the IP_RECVOPTS socket option. This enables receiving and logging of IP options ancillary messages (Linux, *BSD).</dd> 
<dt><b></b>ip-recvtos<b></b></dt> 
<dd>Sets the IP_RECVTOS socket option. This enables receiving and logging of TOS (type of service) ancillary messages (Linux).</dd> 
<dt><b></b>ip-recvttl<b></b></dt> 
<dd>Sets the IP_RECVTTL socket option. This enables receiving and logging of TTL (time to live) ancillary messages (Linux, *BSD).</dd> 
<dt><b></b>ip-recvdstaddr<b></b></dt> 
<dd>Sets the IP_RECVDSTADDR socket option. This enables receiving and logging of ancillary messages containing destination address (*BSD) (example).</dd> 
<dt><b></b>ip-recvif<b></b></dt> 
<dd>Sets the IP_RECVIF socket option. This enables receiving and logging of interface ancillary messages (*BSD) (example).</dd> 
<dt><b></b>ip-add-membership=&lt;multicast-address:interface-address&gt;<b></b></dt> 
 
<dt><b></b>ip-add-membership=&lt;multicast-address:interface-name&gt;<b></b></dt> 
 
<dt><b></b>ip-add-membership=&lt;multicast-address:interface-index&gt;<b></b></dt> 
 
<dt><b></b>ip-add-membership=&lt;multicast-address:interface-address:interface-name&gt;<b></b></dt> 
 
<dt><b></b>ip-add-membership=&lt;multicast-address:interface-address:interface-index&gt;<b></b></dt> 
<dd>Makes the socket member of the specified multicast group. This only works for IPv4, see ipv6-join-group for the IPv6 variant. The option takes the IP address of the multicast group and info about the desired network interface. The most common syntax is the first one, while the others are only available on systems that provide struct mreqn (Linux). <br/> The indices of active network interfaces can be shown using the utility <b>procan</b>.</dd> 
<dt><b></b>ip-add-source-membership=&lt;multicast-address:interface-address:source-address&gt;<b></b></dt> 
<dd>Makes the socket member of the specified multicast group for the specified source, i.e. only multicast traffic from this address is to be delivered. This only works for IPv4, see ipv6-join-source-group for the IPv6 variant. The option takes the IP address of the multicast group, the IP address of the desired network interface and the source IP address of the multicast traffic.</dd> 
<dt><b></b>ipv6-join-group=&lt;multicast-address:interface-name&gt;<b></b></dt> 
 
<dt><b></b>ipv6-join-group=&lt;multicast-address:interface-index&gt;<b></b></dt> 
<dd>Makes the socket member of the specified multicast group. This only works for IPv6, see ip-add-membership for the IPv4 variant. The option takes the IP address of the multicast group and info about the desired network interface. The indices of active network interfaces can be shown using the utility <b>procan</b>.</dd> 
<dt><b></b>ipv6-join-source-group=&lt;multicast-address:interface-name:source-address&gt;<b></b></dt> 
 
<dt><b></b>ipv6-join-source-group=&lt;multicast-address:interface-index:source-address&gt;<b></b></dt> 
<dd>Makes the socket member of the specified multicast group for the specified source, i.e. only multicast traffic from this address is to be delivered. This only works for IPv6, see ip-add-source-membership for the IPv4 variant. The option takes the IP address of the multicast group, info about the desired network interface and the source IP address of the multicast traffic. The indices of active network interfaces can be shown using the utility <b>procan</b>.</dd> 
<dt><b></b>ip-multicast-if=&lt;hostname&gt;<b></b></dt> 
<dd>Specifies hostname or address of the network interface to be used for multicast traffic.</dd> 
<dt><b></b>ip-multicast-loop[=&lt;bool&gt;], mcloop[=&lt;bool&gt;]<b></b></dt> 
<dd>Specifies if outgoing multicast traffic should also loop back to the interface.</dd> 
<dt><b></b>ip-multicast-ttl=&lt;byte&gt;<b></b></dt> 
<dd>Sets the TTL used for outgoing multicast traffic. Default is 1.</dd> 
<dt><b></b>ip-transparent<b></b></dt> 
<dd>Sets the IP_TRANSPARENT socket option. This option might require root privilege.  </dd>
</dl>
<p><i></i><b>Resolver options</b><i></i><b></b></p>
<p>These options temporarily change the behaviour of hostname resolution. The options of form ai-* affect behaviour of the getaddrinfo() function that includes /etc/hosts and NIS based lookups.</p>
<p>The addresses of form res-* only affect DNS lookups, and only when the result is not cached in nscd . These options might not work on all operating systems or libc implementations.</p>
<dl> 
<dt><b></b>ai-addrconfig[=0|1]<b></b></dt> 
 
<dt><b></b>addrconfig[=0|1]<b></b></dt> 
<dd>Sets or unsets the AI_ADDRCONFIG flag to prevent name resolution to address families that are not available on the computer (e.g. IPv6). Default value is 1 in case the resolver does not get an address family hint from Socat address or defaults.</dd> 
<dt><b></b>ai-passive[=0|1]<b></b></dt> 
 
<dt><b></b>passive[=0|1]<b></b></dt> 
<dd>Sets of unsets the AI_PASSIVE flag for getaddrinfo() calls. Default is 1 for LISTEN, RECV, and RECVFROM type addresses, and with bind option.</dd> 
<dt><b></b>ai-v4mapped[=0|1]<b></b></dt> 
 
<dt><b></b>v4mapped[=0|1]<b></b></dt> 
<dd>Sets or unsets the AI_V4MAPPED flag for getaddrinfo() . With <b>socat</b> addresses requiring IPv6 addresses, this resolves IPv4 addresses to the appropriate IPv6 address [::ffff:*:*]. For IPv6 <b>socat</b> addresses, the default is 1.</dd> 
<dt><b></b>ai-all[=0|1]<b></b></dt> 
<dd>Sets or unsets the AI_ALL flag for getaddrinfo() .</dd> 
<dt><b></b>res-debug<b></b></dt> 
 
<dt><b></b>res-aaonly<b></b></dt> 
 
<dt><b></b>res-usevc<b></b></dt> 
 
<dt><b></b>res-primary<b></b></dt> 
 
<dt><b></b>res-igntc<b></b></dt> 
 
<dt><b></b>res-recurse<b></b></dt> 
 
<dt><b></b>res-defnames<b></b></dt> 
 
<dt><b></b>res-stayopen<b></b></dt> 
 
<dt><b></b>res-dnsrch<b></b></dt> 
<dd>These options set the corresponding resolver (name resolution) option flags. Append &quot;=0&quot; to clear a default option. See man <a href="/docs/linux/man/5-resolver/">resolver</a>(5) for more information on these options. <b>Socat</b> restores the old values after finishing the open phase of the address, so these options are valid just for the address they are applied to. <br/> Please note that these flags only affect DNS resolution, but not hosts or NIS based name resolution, and they have no effect when (g)libc retrieves the results from nscd .</dd> 
<dt><b></b>res-retrans=&lt;int&gt;<b></b></dt> 
<dd>Sets the retransmission time interval of the DNS resolver (based on an undocumented feature).</dd> 
<dt><b></b>res-retry=&lt;int&gt;<b></b></dt> 
<dd>Sets the number of retransmits of the DNS resolver (based on an undocumented feature).</dd> 
<dt><b></b>res-nsaddr=&lt;ipaddr&gt;[:&lt;port&gt;]<b></b></dt> 
<dd>Tries to overwrite nameserver settings loaded from /etc/resolv.conf by writing the given IPv4 address into the undocumented _res:nsaddr_list[0] field. /etc/hosts is still checked by resolver. Please note that glibc’s nscd is always queried first when it is running!  </dd>
</dl>
<p><i></i><b>IP6 option group</b><i></i><b></b></p>
<p>These options can only be used on IPv6 based sockets. See IP options for options that can be applied to both IPv4 and IPv6 sockets.</p>
<dl> 
<dt><b></b>ipv6only[=&lt;bool&gt;]<b></b></dt> 
<dd>Sets the IPV6_V6ONLY socket option. If 0, the TCP stack will also accept connections using IPv4 protocol on the same port. The default is system dependent.</dd> 
<dt><b></b>ipv6-recvdstopts<b></b></dt> 
<dd>Sets the IPV6_RECVDSTOPTS socket option. This enables receiving and logging of ancillary messages containing the destination options.</dd> 
<dt><b></b>ipv6-recvhoplimit<b></b></dt> 
<dd>Sets the IPV6_RECVHOPLIMIT socket option. This enables receiving and logging of ancillary messages containing the hoplimit.</dd> 
<dt><b></b>ipv6-recvhopopts<b></b></dt> 
<dd>Sets the IPV6_RECVHOPOPTS socket option. This enables receiving and logging of ancillary messages containing the hop options.</dd> 
<dt><b></b>ipv6-recvpktinfo<b></b></dt> 
<dd>Sets the IPV6_RECVPKTINFO socket option. This enables receiving and logging of ancillary messages containing destination address and interface.</dd> 
<dt><b></b>ipv6-unicast-hops=link(TYPE_INT)(&lt;int&gt;)<b></b></dt> 
<dd>Sets the IPV6_UNICAST_HOPS socket option. This sets the hop count limit (TTL) for outgoing unicast packets.</dd> 
<dt><b></b>ipv6-recvrthdr<b></b></dt> 
<dd>Sets the IPV6_RECVRTHDR socket option. This enables receiving and logging of ancillary messages containing routing information.</dd> 
<dt><b></b>ipv6-tclass<b></b></dt> 
<dd>Sets the IPV6_TCLASS socket option. This sets the transfer class of outgoing packets.</dd> 
<dt><b></b>ipv6-recvtclass<b></b></dt> 
<dd>Sets the IPV6_RECVTCLASS socket option. This enables receiving and logging of ancillary messages containing the transfer class.</dd> 
<dt><b></b>ipv6-multicast-loop[=&lt;bool&gt;], mcloop6[=&lt;bool&gt;]<b></b></dt> 
<dd>Specifies if outgoing multicast traffic should also loop back to the interface.</dd> 
<dt><b></b>ipv6-mtu-discover=&lt;0|1|2&gt;, mtudiscover6=&lt;0|1|2&gt;<b></b></dt> 
<dd>Takes 0, 1, 2 to never, want, or always use path MTU discover on the IPv6 socket.  </dd>
</dl>
<p><i></i><b>TCP option group</b><i></i><b></b></p>
<p>These options may be applied to TCP sockets. They work by invoking setsockopt() with the appropriate parameters.</p>
<dl> 
<dt><b></b>cork<b></b></dt> 
<dd>Doesn’t send packets smaller than MSS (maximal segment size).</dd> 
<dt><b></b>defer-accept<b></b></dt> 
<dd>While listening, accepts connections only when data from the peer arrived.</dd> 
<dt><b></b>keepcnt=&lt;count&gt;<b></b></dt> 
<dd>Sets the number of keepalives before shutting down the socket to &lt;count&gt; [int].</dd> 
<dt><b></b>keepidle=&lt;seconds&gt;<b></b></dt> 
<dd>Sets the idle time before sending the first keepalive to &lt;seconds&gt; [int].</dd> 
<dt><b></b>keepintvl=&lt;seconds&gt;<b></b></dt> 
<dd>Sets the interval between two keepalives to &lt;seconds&gt; [int].</dd> 
<dt><b></b>linger2=&lt;seconds&gt;<b></b></dt> 
<dd>Sets the time to keep the socket in FIN-WAIT-2 state to &lt;seconds&gt; [int].</dd> 
<dt><b></b>mss=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the MSS (maximum segment size) after the socket() call to &lt;bytes&gt; [int]. This value is then proposed to the peer with the SYN or SYN/ACK packet (example).</dd> 
<dt><b></b>mss-late=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the MSS of the socket after connection has been established to &lt;bytes&gt; [int].</dd> 
<dt><b></b>nodelay<b></b></dt> 
<dd>Turns off the Nagle algorithm for measuring the RTT (round trip time).</dd> 
<dt><b></b>rfc1323<b></b></dt> 
<dd>Enables RFC1323 TCP options: TCP window scale, round-trip time measurement (RTTM), and protect against wrapped sequence numbers (PAWS) (AIX).</dd> 
<dt><b></b>stdurg<b></b></dt> 
<dd>Enables RFC1122 compliant urgent pointer handling (AIX).</dd> 
<dt><b></b>syncnt=&lt;count&gt;<b></b></dt> 
<dd>Sets the maximal number of SYN retransmits during connect to &lt;count&gt; [int].</dd> 
<dt><b></b>md5sig<b></b></dt> 
<dd>Enables generation of MD5 digests on the packets (FreeBSD).</dd> 
<dt><b></b>noopt<b></b></dt> 
<dd>Disables use of TCP options (FreeBSD, MacOSX).</dd> 
<dt><b></b>nopush<b></b></dt> 
<dd>sets the TCP_NOPUSH socket option (FreeBSD, MacOSX).</dd> 
<dt><b></b>sack-disable<b></b></dt> 
<dd>Disables use the selective acknowledge feature (OpenBSD).</dd> 
<dt><b></b>signature-enable<b></b></dt> 
<dd>Enables generation of MD5 digests on the packets (OpenBSD).</dd> 
<dt><b></b>abort-threshold=&lt;milliseconds&gt;<b></b></dt> 
<dd>Sets the time to wait for an answer of the peer on an established connection (HP-UX).</dd> 
<dt><b></b>conn-abort-threshold=&lt;milliseconds&gt;<b></b></dt> 
<dd>Sets the time to wait for an answer of the server during the initial connect (HP-UX).</dd> 
<dt><b></b>keepinit<b></b></dt> 
<dd>Sets the time to wait for an answer of the server during connect() before giving up. Value in half seconds, default is 150 (75s) (Tru64).</dd> 
<dt><b></b>paws<b></b></dt> 
<dd>Enables the &quot;protect against wrapped sequence numbers&quot; feature (Tru64).</dd> 
<dt><b></b>sackena<b></b></dt> 
<dd>Enables selective acknowledge (Tru64).</dd> 
<dt><b></b>tsoptena<b></b></dt> 
<dd>Enables the time stamp option that allows RTT recalculation on existing connections (Tru64).  </dd>
</dl>
<p><i></i><b>UDP option group</b><i></i><b></b></p>
<p>This option may be applied to UDP datagram sockets.</p>
<dl> 
<dt><b></b>udp-ignore-peerport&gt;<b></b></dt> 
<dd>Address UDP-DATAGRAM expects incoming responses to come from the port specified in its second parameter. With this option, it accepts packets coming from any port.  </dd>
</dl>
<p><i></i><b>UDPLITE option group</b><i></i><b></b></p>
<p>These options may be applied to UDPLITE addresses:</p>
<dl> 
<dt><b></b>udplite-send-cscov<b></b></dt> 
<dd>Sets the number of bytes for which the checksum is calculated and sent (&quot;checksum coverage&quot;).</dd> 
<dt><b></b>udplite-recv-cscov<b></b></dt> 
<dd>Sets the number of bytes for which the checksum is checked (&quot;checksum coverage&quot;).  </dd>
</dl>
<p><i></i><b>SCTP option group</b><i></i><b></b></p>
<p>These options may be applied to SCTP stream sockets.</p>
<dl> 
<dt><b></b>sctp-nodelay<b></b></dt> 
<dd>Sets the SCTP_NODELAY socket option that disables the Nagle algorithm.</dd> 
<dt><b></b>sctp-maxseg=&lt;bytes&gt;<b></b></dt> 
<dd>Sets the SCTP_MAXSEG socket option to &lt;bytes&gt; [int]. This value is then proposed to the peer with the SYN or SYN/ACK packet.  </dd>
</dl>
<p><i></i><b>DCCP option group</b><i></i><b></b></p>
<p>These options may be applied to DCCP sockets.</p>
<dl> 
<dt><b></b>dccp-set-ccid=&lt;int&gt;<b></b></dt> 
 
<dt><b></b>ccid=&lt;int&gt;<b></b></dt> 
<dd>Selects the desired congestion control mechanism (CCID).  </dd>
</dl>
<p><i></i><b>UDP, TCP, SCTP, DCCP, and UDPLITE option group</b><i></i><b></b></p>
<p>Here we find options that are related to the network port mechanism and thus can be used with UDP, TCP, SCTP, DCCP, and UDP-Lite client and server addresses.</p>
<dl> 
<dt><b></b>sourceport=&lt;port&gt;<b></b></dt> 
<dd>For outgoing (client) connections, it sets the source &lt;port&gt; using an extra bind() call. With TCP or UDP listen addresses, socat immediately shuts down the connection if the client does not use this sourceport. UDP-RECV, UDP-RECVFROM, UDP-SENDTO, and UDP-DATAGRAM addresses ignore the packet when it does not match. (example).</dd> 
<dt><b></b>lowport<b></b></dt> 
<dd>Outgoing (client) connections with this option use an unused random source port between 640 and 1023 incl. On UNIX class operating systems, this requires root privilege, and thus indicates that the client process is authorized by local root. TCP and UDP listen addresses with this option immediately shut down the connection if the client does not use a sourceport &lt;= 1023. This mechanism can provide limited authorization under some circumstances.  </dd>
</dl>
<p><i></i><b>SOCKS option group</b><i></i><b></b></p>
<p>When using SOCKS type addresses, some socks specific options can be set.</p>
<dl> 
<dt><b></b>socksport=&lt;tcp service&gt;<b></b></dt> 
<dd>Overrides the default &quot;socks&quot; service or port 1080 for the socks server port with &lt;TCP service&gt;.</dd> 
<dt><b></b>socksuser=&lt;user&gt;<b></b></dt> 
<dd>Sends the &lt;user&gt; [string] in the username field to the socks server. Default is the actual user name ($LOGNAME or $USER) (example).</dd> 
<dt><b></b>sockspass=&lt;string&gt;<b></b></dt> 
<dd>Sends the given password [string] on username,password authentication to the socks5 server.  </dd>
</dl>
<p><i></i><b>HTTP option group</b><i></i><b></b></p>
<p>Options that can be provided with HTTP type addresses. The only HTTP address currently implemented is proxy-connect.</p>
<dl> 
<dt><b></b>http-version=&lt;string&gt;<b></b></dt> 
<dd>Changes the default &quot;1.0&quot; that is sent to the server in the initial HTTP request. Currently it has not other effect, in particular it does not provide any means to send a Host header.</dd> 
<dt><b></b>proxyport=&lt;TCP service&gt;<b></b></dt> 
<dd>Overrides the default HTTP proxy port 8080 with &lt;TCP service&gt;.</dd> 
<dt><b></b>ignorecr<b></b></dt> 
<dd>The HTTP protocol requires the use of CR+NL as line terminator. When a proxy server violates this standard, socat might not understand its answer. This option directs socat to interpret NL as line terminator and to ignore CR in the answer. Nevertheless, socat sends CR+NL to the proxy.</dd> 
<dt><b></b>proxy-authorization=&lt;username&gt;:&lt;password&gt;<b></b></dt> 
<dd>Provide &quot;basic&quot; authentication to the proxy server. The argument to the option is used with a &quot;Proxy-Authorization: Basic&quot; header in base64 encoded form. <br/> Note: username and password are visible for every user on the local machine in the process list; username and password are transferred to the proxy server unencrypted (base64 encoded) and might be sniffed.</dd> 
<dt><b></b>proxy-authorization-file=&lt;filename&gt;<b></b></dt> 
<dd>Like option proxy-authorization, but the credentials are read from the file and therefore not visible in the process list.</dd> 
<dt><b></b>resolve<b></b></dt> 
<dd>Per default, socat sends to the proxy a CONNECT request containing the target hostname. With this option, socat resolves the hostname locally and sends the IP address. Please note that, according to RFC 2396, only name resolution to IPv4 addresses is implemented.  </dd>
</dl>
<p><i></i><b>RANGE option group</b><i></i><b></b></p>
<p>These options check if a connecting client should be granted access. They can be applied to listening and receiving network sockets. tcp-wrappers options fall into this group.</p>
<dl> 
<dt><b></b>range=&lt;address-range&gt;<b></b></dt> 
<dd>After accepting a connection, tests if the peer is within <i>range</i>. For IPv4 addresses, address-range takes the form address/bits, e.g. 10.0.0.0/8, or address:mask, e.g. 10.0.0.0:255.0.0.0 (example); for IPv6, it is [ip6-address]/bits, e.g. [::1]/128. If the client address does not match, <b>socat</b> refuses the connection attempt, issues a warning, and keeps listening/receiving.</dd> 
<dt><b></b>tcpwrap[=&lt;name&gt;]<b></b></dt> 
<dd>Uses Wietse Venema’s libwrap (tcpd) library to determine if the client is allowed to connect. The configuration files are /etc/hosts.allow and /etc/hosts.deny per default, see &quot;man 5 hosts_access&quot; for more information. The optional &lt;name&gt; (type string) is passed to the wrapper functions as daemon process name (example). If omitted, the basename of socats invocation (argv[0]) is passed. If both tcpwrap and range options are applied to an address, both conditions must be fulfilled to allow the connection.</dd> 
<dt><b></b>allow-table=&lt;filename&gt;<b></b></dt> 
<dd>Takes the specified file instead of /etc/hosts.allow.</dd> 
<dt><b></b>deny-table=&lt;filename&gt;<b></b></dt> 
<dd>Takes the specified file instead of /etc/hosts.deny.</dd> 
<dt><b></b>tcpwrap-etc=&lt;directoryname&gt;<b></b></dt> 
<dd>Looks for hosts.allow and hosts.deny in the specified directory. Is overridden by options hosts-allow and hosts-deny.  </dd>
</dl>
<p><i></i><b>LISTEN option group</b><i></i><b></b></p>
<p>Options specific to listening sockets.</p>
<dl> 
<dt><b></b>backlog=&lt;count&gt;<b></b></dt> 
<dd>Sets the backlog value passed with the listen() system call to &lt;count&gt; [int]. Default is 5.</dd> 
<dt><b></b>accept-timeout=&lt;seconds&gt;<b></b></dt> 
<dd>End waiting for a connection after &lt;seconds&gt; [timeval] with error status.  </dd>
</dl>
<p><i></i><b>CHILD option group</b><i></i><b></b></p>
<p>Addresses of LISTEN and CONNECT type take the fork option to handle multiple connections via child processes.</p>
<dl> 
<dt><b></b>fork<b></b></dt> 
<dd>After establishing a connection, handles its channel in a child process and keeps the parent process attempting to produce more connections, either by listening or by connecting in a loop (example). <br/> OPENSSL-CONNECT and OPENSSL-LISTEN differ in when they actually fork off the child: OPENSSL-LISTEN forks <i>before</i> the SSL handshake, while OPENSSL-CONNECT forks <i>afterwards</i>. retry and forever options are not inherited by the child process. <br/> On some operating systems (e.g. FreeBSD) this option does not work for UDP-LISTEN addresses.</dd> 
<dt><b></b>max-children=&lt;count&gt;<b></b></dt> 
<dd>Limits the number of concurrent child processes [int]. Default is no limit.</dd> 
<dt><b></b>children-shutup[=1|2|..]<b></b></dt> 
<dd>Decreases the severity of log messages produced by child processes. For example, with value 1 notices are logged as info (or dropped depending on option -dX), and errors are logged as warnings but still cause termination of the child process. <br/> This option is intended to reduce logging of high volume servers or proxies. <br/> This option succeeds option cool-write.  </dd>
</dl>
<p><i></i><b>EXEC option group</b><i></i><b></b></p>
<p>Options for addresses that invoke a program.</p>
<dl> 
<dt><b></b>path=&lt;string&gt;<b></b></dt> 
<dd>Overrides the PATH environment variable for searching the program with &lt;string&gt;. This $PATH value is effective in the child process too.</dd> 
<dt><b></b>login<b></b></dt> 
<dd>Prefixes argv[0] for the execvp() call with ’-’, thus making a shell behave as login shell.  </dd>
</dl>
<p><i></i><b>FORK option group</b><i></i><b></b></p>
<p>EXEC or SYSTEM addresses invoke a program using a child process and transfer data between <b>socat</b> and the program. The interprocess communication mechanism can be influenced with the following options. Per default, a socketpair() is created and assigned to stdin and stdout of the child process, while stderr is inherited from the <b>socat</b> process, and the child process uses file descriptors 0 and 1 for communicating with the main socat process.</p>
<dl> 
<dt><b></b>nofork<b></b></dt> 
<dd>Does not fork a subprocess for executing the program, instead calls execvp() or system() directly from the actual socat instance. This avoids the overhead of another process between the program and its peer, but introduces a lot of restrictions:</dd> 
<dt>o</dt> 
<dd>this option can only be applied to the second <b>socat</b> address.</dd> 
<dt>o</dt> 
<dd>it cannot be applied to a part of a dual address.</dd> 
<dt>o</dt> 
<dd>the first socat address cannot be OPENSSL or READLINE</dd> 
<dt>o</dt> 
<dd>socat options -b, -t, -D, -l, -v, -x become useless</dd> 
<dt>o</dt> 
<dd>for both addresses, options ignoreeof, cr, and crnl become useless</dd> 
<dt>o</dt> 
<dd>for both addresses, address specific end/shutdown handling (e.g., graceful socket shutdown) and related options become useless</dd> 
<dt>o</dt> 
<dd>for the second address (the one with option nofork), options append, cloexec, flock, user, group, mode, nonblock, perm-late, setlk, and setpgid cannot be applied. Some of these could be used on the first address though.</dd> 
<dt><b></b>pipes<b></b></dt> 
<dd>Creates a pair of unnamed pipes for interprocess communication instead of a socket pair.</dd> 
<dt><b></b>openpty<b></b></dt> 
<dd>Establishes communication with the sub process using a pseudo terminal created with openpty() instead of the default (socketpair or ptmx).</dd> 
<dt><b></b>ptmx<b></b></dt> 
<dd>Establishes communication with the sub process using a pseudo terminal created by opening <b>/dev/ptmx</b> or <b>/dev/ptc</b> instead of the default (socketpair).</dd> 
<dt><b></b>pty<b></b></dt> 
<dd>Establishes communication with the sub process using a pseudo terminal instead of a socket pair. Creates the pty with an available mechanism. If openpty and ptmx are both available, it uses ptmx because this is POSIX compliant (example).</dd> 
<dt><b></b>ctty<b></b></dt> 
<dd>Makes the pty the controlling tty of the sub process (example).</dd> 
<dt><b></b>stderr<b></b></dt> 
<dd>Directs stderr of the sub process to its output channel by making stderr a dup() of stdout (example).</dd> 
<dt><b></b>fdin=&lt;fdnum&gt;<b></b></dt> 
<dd>Assigns the sub processes input channel to its file descriptor &lt;fdnum&gt; instead of stdin (0). The program started from the subprocess has to use this fd for reading data from <b>socat</b> (example).</dd> 
<dt><b></b>fdout=&lt;fdnum&gt;<b></b></dt> 
<dd>Assigns the sub processes output channel to its file descriptor &lt;fdnum&gt; instead of stdout (1). The program started from the subprocess has to use this fd for writing data to <b>socat</b> (example).</dd> 
<dt><b></b>sighup<b></b>, <b></b>sigint<b></b>, <b></b>sigquit<b></b></dt> 
<dd>Has <b>socat</b> pass signals of this type to the sub process. If no address has this option, socat terminates on these signals.  </dd>
</dl>
<p>Options for address SHELL</p>
<dl> 
<dt><b></b>shell=&lt;filename&gt;<b></b></dt> 
<dd>Overwrites use the default shell with the named executable, e.g. /bin/dash. Also sets the SHELL environment variable.</dd> 
 

</dl>
<p><i></i><b>TERMIOS option group</b><i></i><b></b></p>
<p>For addresses that work on a tty (e.g., stdio, file:/dev/tty, exec:...,pty), the terminal parameters defined in the UN*X termios mechanism are made available as address option parameters. Please note that changes of the parameters of your interactive terminal remain effective after <b>socat</b>’s termination, so you might have to enter &quot;reset&quot; or &quot;stty sane&quot; in your shell afterwards. For EXEC and SYSTEM addresses with option PTY, these options apply to the pty by the child processes.</p>
<dl> 
<dt><b></b>b0<b></b></dt> 
<dd>Disconnects the terminal.</dd> 
<dt><b></b>b19200<b></b></dt> 
<dd>Sets the serial line speed to 19200 baud. Some other rates are possible; use something like socat -hh |grep ’ b[1-9]’ to find all speeds supported by your implementation. <br/> Note: On some operating systems, these options may not be available. Use ispeed or ospeed instead.</dd> 
<dt><b></b>echo[=&lt;bool&gt;]<b></b></dt> 
<dd>Enables or disables local echo.</dd> 
<dt><b></b>icanon[=&lt;bool&gt;]<b></b></dt> 
<dd>Sets or clears canonical mode, enabling line buffering and some special characters.</dd> 
<dt><b></b>raw<b></b></dt> 
<dd>Sets raw mode, thus passing input and output almost unprocessed. This option is obsolete, use option rawer or cfmakeraw instead.</dd> 
<dt><b></b>rawer<b></b></dt> 
<dd>Makes terminal rawer than raw option. This option implicitly turns off echo. (example).</dd> 
<dt><b></b>cfmakeraw<b></b></dt> 
<dd>Sets raw mode by invoking cfmakeraw() or by simulating this call. This option implicitly turns off echo.</dd> 
<dt><b></b>ignbrk[=&lt;bool&gt;]<b></b></dt> 
<dd>Ignores or interprets the BREAK character (e.g., ^C)</dd> 
<dt><b></b>brkint[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>bs0<b></b></dt> 
 
<dt><b></b>bs1<b></b></dt> 
 
<dt><b></b>bsdly=&lt;0|1&gt;<b></b></dt> 
 
<dt><b></b>clocal[=&lt;bool&gt;]<b></b></dt> 

</dl>

<pre><b>cr0</b>
<b>cr1</b>
<b>cr2</b>
<b>cr3</b></pre>
<dl> 
 
<dd>Sets the carriage return delay to 0, 1, 2, or 3, respectively. 0 means no delay, the other values are terminal dependent.</dd> 
<dt><b></b>crdly=&lt;0|1|2|3&gt;<b></b></dt> 
 
<dt><b></b>cread[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>crtscts[=&lt;bool&gt;]<b></b></dt> 

</dl>

<pre><b>cs5 </b>
<b>cs6 </b>
<b>cs7 </b>
<b>cs8</b></pre>
<dl> 
 
<dd>Sets the character size to 5, 6, 7, or 8 bits, respectively.</dd> 
<dt><b></b>csize=&lt;0|1|2|3&gt;<b></b></dt> 
 
<dt><b></b>cstopb[=&lt;bool&gt;]<b></b></dt> 
<dd>Sets two stop bits, rather than one.</dd> 
<dt><b></b>dsusp=&lt;byte&gt;<b></b></dt> 
<dd>Sets the value for the VDSUSP character that suspends the current foreground process and reactivates the shell (all except Linux).</dd> 
<dt><b></b>echoctl[=&lt;bool&gt;]<b></b></dt> 
<dd>Echos control characters in hat notation (e.g. ^A)</dd> 
<dt><b></b>echoe[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>echok[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>echoke[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>echonl[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>echoprt[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>eof=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>eol=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>eol2=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>erase=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>discard=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>ff0<b></b></dt> 
 
<dt><b></b>ff1<b></b></dt> 
 
<dt><b></b>ffdly[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>flusho[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>hupcl[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>icrnl[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>iexten[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>igncr[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ignpar[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>imaxbel[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>inlcr[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>inpck[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>intr=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>isig[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ispeed=&lt;unsigned-int&gt;<b></b></dt> 
<dd>Set the baud rate for incoming data on this line. <br/> See also: ospeed, b19200</dd> 
<dt><b></b>istrip[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>iuclc[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ixany[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ixoff[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ixon[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>kill=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>lnext=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>min=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>nl0<b></b></dt> 
<dd>Sets the newline delay to 0.</dd> 
<dt><b></b>nl1<b></b></dt> 
 
<dt><b></b>nldly[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>noflsh[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ocrnl[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ofdel[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>ofill[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>olcuc[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>onlcr[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>onlret[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>onocr[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>opost[=&lt;bool&gt;]<b></b></dt> 
<dd>Enables or disables output processing; e.g., converts NL to CR-NL.</dd> 
<dt><b></b>ospeed=&lt;unsigned-int&gt;<b></b></dt> 
<dd>Set the baud rate for outgoing data on this line. <br/> See also: ispeed, b19200</dd> 
<dt><b></b>parenb[=&lt;bool&gt;]<b></b></dt> 
<dd>Enable parity generation on output and parity checking for input.</dd> 
<dt><b></b>parmrk[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>parodd[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>pendin[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>quit=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>reprint=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>sane<b></b></dt> 
<dd>Brings the terminal to something like a useful default state.</dd> 
<dt><b></b>start=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>stop=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>susp=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>swtc=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>tab0<b></b></dt> 
 
<dt><b></b>tab1<b></b></dt> 
 
<dt><b></b>tab2<b></b></dt> 
 
<dt><b></b>tab3<b></b></dt> 
 
<dt><b></b>tabdly=&lt;unsigned-int&gt;<b></b></dt> 
 
<dt><b></b>time=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>tostop[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>vt0<b></b></dt> 
 
<dt><b></b>vt1<b></b></dt> 
 
<dt><b></b>vtdly[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>werase=&lt;byte&gt;<b></b></dt> 
 
<dt><b></b>xcase[=&lt;bool&gt;]<b></b></dt> 
 
<dt><b></b>xtabs<b></b></dt> 
 
<dt><b></b>i-pop-all<b></b></dt> 
<dd>With UNIX System V STREAMS, removes all drivers from the stack.</dd> 
<dt><b></b>i-push=&lt;string&gt;<b></b></dt> 
<dd>With UNIX System V STREAMS, pushes the driver (module) with the given name (string) onto the stack. For example, to make sure that a character device on Solaris supports termios etc, use the following options: i-pop-all,i-push=ptem,i-push=ldterm,i-push=ttcompat</dd> 
<dt><b></b>termios-setflags=&lt;word&gt;:&lt;flags&gt;, setflags=&lt;word&gt;:&lt;flags&gt;<b></b></dt> 
<dd>Sets one c_*flag word of struct termios to the given value. Word 0 is c_iflag, word 3 is c_lflag.  </dd>
</dl>
<p><i></i><b>PTY option group</b><i></i><b></b></p>
<p>These options are intended for use with the pty address type.</p>
<dl> 
<dt><b></b>link=&lt;filename&gt;<b></b></dt> 
<dd>Generates a symbolic link that points to the actual pseudo terminal (pty). This might help to solve the problem that ptys are generated with more or less unpredictable names, making it difficult to directly access the socat generated pty automatically. With this option, the user can specify a &quot;fix&quot; point in the file hierarchy that helps him to access the actual pty (example). Beginning with <b>socat</b> version 1.4.3, the symbolic link is removed when the address is closed (but see option unlink-close).</dd> 
<dt><b></b>wait-slave<b></b></dt> 
<dd>Blocks the open phase until a process opens the slave side of the pty. Usually, socat continues after generating the pty with opening the next address or with entering the transfer loop. With the wait-slave option, socat waits until some process opens the slave side of the pty before continuing. This option only works if the operating system provides the poll() system call. And it depends on an undocumented behaviour of pty’s, so it does not work on all operating systems. It has successfully been tested on Linux, FreeBSD, NetBSD, and on Tru64 with openpty.</dd> 
<dt><b></b>pty-interval=&lt;seconds&gt;<b></b></dt> 
<dd>When the wait-slave option is set, socat periodically checks the HUP condition using poll() to find if the pty’s slave side has been opened. The default polling interval is 1s. Use the pty-interval option [timeval] to change this value.</dd> 
<dt><b></b>sitout-eio=&lt;timeval&gt;<b></b></dt> 
<dd>The login program in Linux closes its tty/pty and reopens it for security reasons. During this time the pty master would get EIO on I/O operations and might terminate. With this option <b>socat</b> tolerates EIO for the specified time. Please note that in this state <b>socat</b> blocks traffic in both directions, even when it is not related to this channel.</dd> 
<dt><b></b>tiocswinsz=&lt;col&gt;:&lt;row&gt;, tiocswinsz=&lt;col&gt;:&lt;row&gt;<b></b></dt> 
<dd>Sets the size of a pseudo terminal.  </dd>
</dl>
<p><i></i><b>OPENSSL option group</b><i></i><b></b></p>
<p>These options apply to the openssl and openssl-listen address types.</p>
<dl> 
<dt><b></b>cipher=&lt;cipherlist&gt;<b></b></dt> 
<dd>Specifies the list of ciphers that may be used for the connection. See the man page of ciphers , section <b>CIPHER LIST FORMAT</b>, for detailed information about syntax, values, and default of &lt;cipherlist&gt;. <br/> Several cipher strings may be given, separated by ’:’. Some simple cipher strings:</dd> 
<dt>3DES</dt> 
<dd>Uses a cipher suite with triple DES.</dd> 
<dt>MD5</dt> 
<dd>Uses a cipher suite with MD5.</dd> 
<dt>aNULL</dt> 
<dd>Uses a cipher suite without authentication.</dd> 
<dt>NULL</dt> 
<dd>Does not use encryption.</dd> 
<dt>HIGH</dt> 
<dd>Uses a cipher suite with &quot;high&quot; encryption. Note that the peer must support the selected property, or the negotiation will fail.</dd> 
<dt><b></b>method=&lt;ssl-method&gt;<b></b></dt> 
<dd>This option is based on deprecated functions and is only available when <b>socat</b> was build with option --with-openssl-method. Use option min-proto-version and maybe max-proto-version instead. Sets the protocol version to be used. Valid strings (not case sensitive) are:</dd> 
<dt>SSL2</dt> 
<dd>Select SSL protocol version 2.</dd> 
<dt>SSL3</dt> 
<dd>Select SSL protocol version 3.</dd> 
<dt>SSL23</dt> 
<dd>Select the best available SSL or TLS protocol.</dd> 
<dt>TLS1</dt> 
<dd>Select TLS protocol version 1.</dd> 
<dt>TLS1.1</dt> 
<dd>Select TLS protocol version 1.1.</dd> 
<dt>TLS1.2</dt> 
<dd>Select TLS protocol version 1.2. When this option is not provided OpenSSL negotiates the method with its peer.</dd> 
<dt><b></b>openssl-min-proto-version=&lt;string&gt;<b></b>, <b></b>min-proto-version=&lt;string&gt;<b></b></dt> 
<dd>This option tells OpenSSL to use this or a later SSL/TLS protocol version and refuses to accept a lower/older protocol. Valid syntax is:</dd> 
<dt>SSL2</dt> 
<dd>Select SSL protocol version 2.</dd> 
<dt>SSL3</dt> 
<dd>Select SSL protocol version 3.</dd> 
<dt>TLS1</dt> 
 
<dt>TLS1.0</dt> 
<dd>Select TLS protocol version 1.</dd> 
<dt>TLS1.1</dt> 
<dd>Select TLS protocol version 1.1.</dd> 
<dt>TLS1.2</dt> 
<dd>Select TLS protocol version 1.2.</dd> 
<dt>TLS1.3</dt> 
<dd>Select TLS protocol version 1.3.</dd> 
<dt><b></b>openssl-max-proto-version=&lt;string&gt;<b></b>, <b></b>max-proto-version=&lt;string&gt;<b></b></dt> 
<dd>This option is similar to min-proto-version, however, it disallows use of a higher protocol version. Useful for testing the peer.</dd> 
<dt><b></b>verify[=&lt;bool&gt;]<b></b></dt> 
<dd>Controls check of the peer’s certificate. Default is 1 (true). Disabling verify might open your socket for everyone, making the encryption useless!</dd> 
<dt><b></b>cert=&lt;filename&gt;<b></b></dt> 
<dd>Specifies the file with the certificate and private key for authentication. The certificate must be in OpenSSL format (*.pem). With openssl-listen, use of this option is strongly recommended. Except with cipher aNULL, &quot;no shared ciphers&quot; error will occur when no certificate is given.</dd> 
<dt><b></b>key=&lt;filename&gt;<b></b></dt> 
<dd>Specifies the file with the private key. The private key may be in this file or in the file given with the cert option. The party that has to proof that it is the owner of a certificate needs the private key.</dd> 
<dt><b></b>dhparams=&lt;filename&gt;<b></b></dt> 
<dd>Specifies the file with the Diffie Hellman parameters. These parameters may also be in the file given with the cert option in which case the dhparams option is not needed.</dd> 
<dt><b></b>cafile=&lt;filename&gt;<b></b></dt> 
<dd>Specifies the file with the trusted (root) authority certificates. The file must be in PEM format and should contain one or more certificates. The party that checks the authentication of its peer trusts only certificates that are in this file.</dd> 
<dt><b></b>capath=&lt;dirname&gt;<b></b></dt> 
<dd>Specifies the directory with the trusted (root) certificates. The directory must contain certificates in PEM format and their hashes (see OpenSSL documentation)</dd> 
<dt><b></b>egd=&lt;filename&gt;<b></b></dt> 
<dd>On some systems, openssl requires an explicit source of random data. Specify the socket name where an entropy gathering daemon like egd provides random data, e.g. /dev/egd-pool.</dd> 
<dt><b></b>openssl-maxfraglen=&lt;int&gt;, maxfraglen=&lt;int&gt;<b></b></dt> 
<dd>For client connections, make a Max Fragment Length Negotiation Request to the server to limit the maximum size fragment the server will send to us. Supported lengths are: 512, 1024, 2048, or 4096. Note that this option is not applicable for OPENSSL-LISTEN.</dd> 
<dt><b></b>openssl-maxsendfrag=&lt;int&gt;, maxsendfrag=&lt;int&gt;<b></b></dt> 
<dd>Limit the maximum size of the fragment we will send to the other side. Supported length range: 512 - 16384. Note that under OPENSSL-LISTEN, the maximum fragment size may be further limited by the client’s Maximum Fragment Length Negotiation Request, if it makes one.</dd> 
<dt><b></b>pseudo<b></b></dt> 
<dd>On systems where openssl cannot find an entropy source and where no entropy gathering daemon can be utilized, this option activates a mechanism for providing pseudo entropy. This is achieved by taking the current time in microseconds for feeding the libc pseudo random number generator with an initial value. openssl is then fed with output from random() calls. <br/> NOTE:This mechanism is not sufficient for generation of secure keys!</dd> 
<dt><b></b>compress<b></b></dt> 
<dd>Enable or disable the use of compression for a connection. Setting this to &quot;none&quot; disables compression, setting it to &quot;auto&quot; lets OpenSSL choose the best available algorithm supported by both parties. The default is to not touch any compression-related settings. NOTE: Requires OpenSSL 0.9.8 or higher and disabling compression with OpenSSL 0.9.8 affects all new connections in the process.</dd> 
<dt><b></b>commonname=&lt;string&gt;<b></b></dt> 
<dd>Specify the commonname that the peer certificate must match. With OPENSSL-CONNECT address this overrides the given hostname or IP target address; with OPENSSL-LISTEN this turns on check of peer certificates commonname. This option has only meaning when option verify is not disabled and the chosen cipher provides a peer certificate.</dd> 
<dt><b></b>no-sni[=&lt;bool&gt;]<b></b></dt> 
<dd>Do not use the client side Server Name Indication (SNI) feature that selects the desired server certificate. <br/> Note: SNI is automatically used since <b>socat</b> version 1.7.4.0 and uses commonname or the given host name.</dd> 
<dt><b></b>snihost=&lt;string&gt;<b></b></dt> 
<dd>Set the client side Server Name Indication (SNI) host name different from the addressed server name or common name. This might be useful when the server certificate has multiple host names or wildcard names because the SNI host name is passed in cleartext to the server and might be eavesdropped; with this option a mock name of the desired certificate may be transferred.</dd> 
<dt><b></b>fips<b></b></dt> 
<dd>Enables FIPS mode if compiled in. For info about the FIPS encryption implementation standard see http://oss-institute.org/fips-faq.html. This mode might require that the involved certificates are generated with a FIPS enabled version of openssl. Setting or clearing this option on one socat address affects all OpenSSL addresses of this process.  </dd>
</dl>
<p><i></i><b>RETRY option group</b><i></i><b></b></p>
<p>Options that control retry of some system calls, especially connection attempts.</p>
<dl> 
<dt><b></b>retry=&lt;num&gt;<b></b></dt> 
<dd>Number of retries before the connection or listen attempt is aborted. Default is 0, which means just one attempt.</dd> 
<dt><b></b>interval=&lt;timespec&gt;<b></b></dt> 
<dd>Time between consecutive attempts (seconds, [timespec]). Default is 1 second.</dd> 
<dt><b></b>forever<b></b></dt> 
<dd>Performs an unlimited number of retry attempts.  </dd>
</dl>
<p><i></i><b>INTERFACE option group</b><i></i><b></b></p>
<p>These options may be applied to addresses INTERFACE and TUN. These address types and options are currently only implemented on Linux operating system.</p>
<p>Note regarding VLANs: On incoming packets the Linux kernel strips off the VLAN tag before passing the data to the user space program on raw sockets. Special measures are required to get the VLAN information, see <a href="/docs/linux/man/7-packet/">packet</a>(7) PACKET_AUXDATA, and to optionally insert the tag into the packet again, use option retrieve-vlan when you need this.</p>
<dl> 
<dt><b></b>retrieve-vlan<b></b></dt> 
<dd>On packets incoming on raw sockets, retrieve the VLAN information and insert it into the packets for further processing (Linux)</dd> 
<dt><b></b>iff-up<b></b></dt> 
<dd>Sets the TUN network interface status UP. Strongly recommended.</dd> 
<dt><b></b>iff-broadcast<b></b></dt> 
<dd>Sets the BROADCAST flag of the TUN network interface.</dd> 
<dt><b></b>iff-debug<b></b></dt> 
<dd>Sets the DEBUG flag of the TUN network interface.</dd> 
<dt><b></b>iff-loopback<b></b></dt> 
<dd>Sets the LOOPBACK flag of the TUN network interface.</dd> 
<dt><b></b>iff-pointopoint<b></b></dt> 
<dd>Sets the POINTOPOINT flag of the TUN device.</dd> 
<dt><b></b>iff-notrailers<b></b></dt> 
<dd>Sets the NOTRAILERS flag of the TUN device.</dd> 
<dt><b></b>iff-running<b></b></dt> 
<dd>Sets the RUNNING flag of the TUN device.</dd> 
<dt><b></b>iff-noarp<b></b></dt> 
<dd>Sets the NOARP flag of the TUN device.</dd> 
<dt><b></b>iff-promisc<b></b></dt> 
<dd>Sets the PROMISC flag of the TUN device.</dd> 
<dt><b></b>iff-allmulti<b></b></dt> 
<dd>Sets the ALLMULTI flag of the TUN device.</dd> 
<dt><b></b>iff-master<b></b></dt> 
<dd>Sets the MASTER flag of the TUN device.</dd> 
<dt><b></b>iff-slave<b></b></dt> 
<dd>Sets the SLAVE flag of the TUN device.</dd> 
<dt><b></b>iff-multicast<b></b></dt> 
<dd>Sets the MULTICAST flag of the TUN device.</dd> 
<dt><b></b>iff-portsel<b></b></dt> 
<dd>Sets the PORTSEL flag of the TUN device.</dd> 
<dt><b></b>iff-automedia<b></b></dt> 
<dd>Sets the AUTOMEDIA flag of the TUN device.</dd> 
<dt><b></b>iff-dynamic<b></b></dt> 
<dd>Sets the DYNAMIC flag of the TUN device.</dd> 
<dt><b></b>interface-mtu=&lt;num&gt; (if-mtu=&lt;num&gt;)<b></b></dt> 
<dd>Sets the interfaces MTU using the netlink interface.  </dd>
</dl>
<p><i></i><b>TUN option group</b><i></i><b></b></p>
<p>Options that control Linux TUN/TAP interface device addresses.</p>
<dl> 
<dt><b></b>tun-device=&lt;device-file&gt;<b></b></dt> 
<dd>Instructs socat to take another path for the TUN clone device. Default is /dev/net/tun.</dd> 
<dt><b></b>tun-name=&lt;if-name&gt;<b></b></dt> 
<dd>Gives the resulting network interface a specific name instead of the system generated (tun0, tun1, etc.)</dd> 
<dt><b></b>tun-type=[tun|tap]<b></b></dt> 
<dd>Sets the type of the TUN device; use this option to generate a TAP device. See the Linux docu for the difference between these types. When you try to establish a tunnel between two TUN devices, their types should be the same.</dd> 
<dt><b></b>iff-no-pi<b></b></dt> 
<dd>Sets the IFF_NO_PI flag which controls if the device includes additional packet information in the tunnel. When you try to establish a tunnel between two TUN devices, these flags should have the same values.  </dd>
</dl>
<p><i></i><b>POSIX-MQ option group</b><i></i><b></b></p>
<p>Options that may be applied to POSIX-MQ addresses.</p>
<dl> 
<dt><b></b>posixmq-priority=&lt;link(TYPE_UNSIGNED_INT)(unsigned int)&gt;<b> (mq-prio)</b></dt> 
<dd>) Sets the priority of messages (packets) written to the queue, or the minimal priority of packet to be read from the queue.</dd> 
<dt><b></b>posixmq-flush (mq-flush)<b></b></dt> 
<dd>&quot;Consumes&quot; (drops) all messages currently in the queue before starting transfers.</dd> 
<dt><b></b>posixmq-maxmsg=&lt;long&gt; (mq-maxmsg)<b></b></dt> 
<dd>Sets the maxmsg parameter of the POSIX message queue when creating it. <br/> Note: This option applies only when the queue does not already exist. <br/> Note: The value is restricted by kernel setting /proc/sys/fs/mqueue/msg_max with system default as low as 10.</dd> 
<dt><b></b>posixmq-msgsize=&lt;long&gt; (mq-msgsize)<b></b></dt> 
<dd>Sets the msgsize parameter of the POSIX message queue when creating it. <br/> Note: This option applies only when the queue does not already exist. <br/> Note: The value is restricted by kernel setting /proc/sys/fs/mqueue/msgsize_max .  </dd>
</dl> <h2>DATA VALUES</h2>
<p>This section explains the different data types that address parameters and address options can take.</p>
<dl> 
<dt>address-range</dt> 
<dd>Is currently only implemented for IPv4 and IPv6. See address-option `range’</dd> 
<dt>bool</dt> 
<dd>&quot;0&quot; or &quot;1&quot;; if value is omitted, &quot;1&quot; is taken.</dd> 
<dt>byte</dt> 
<dd>An unsigned int number, read with strtoul() , lower or equal to UCHAR_MAX .</dd> 
<dt>command-line</dt> 
<dd>A string specifying a program name and its arguments, separated by single spaces.</dd> 
<dt>data</dt> 
<dd>This is a more general data specification, &quot;dalan&quot; (low level data description language). The given text string contains information about the target data type and value. Generally a leading character specifies the type of the following data item. In its specific context a default data type may exist. <br/> Currently only the following specifications are implemented:</dd> 
<dt>i</dt> 
<dd>A signed integer number, stored in host byte order. <br/> Example: <b>i-1000</b> (Integer number -1000)</dd> 
<dt>I</dt> 
<dd>An unsigned integer number, stored in host byte order.</dd> 
<dt>l</dt> 
<dd>A signed long integer number, stored in host byte order.</dd> 
<dt>L</dt> 
<dd>An unsigned long integer number, stored in host byte order.</dd> 
<dt>s</dt> 
<dd>A signed short integer number, stored in host byte order.</dd> 
<dt>S</dt> 
<dd>An unsigned short integer number, stored in host byte order.</dd> 
<dt>b</dt> 
<dd>A signed byte (signed char).</dd> 
<dt>B</dt> 
<dd>An unsigned byte (unsigned char).</dd> 
<dt>x</dt> 
<dd>Following is an even number of hex digits, stored as sequence of bytes, the data length is the resulting number of bytes. <br/> Example: <b>x7f000001</b> (IP address 127.0.0.1)</dd> 
<dt>&quot;</dt> 
<dd>Following is a string that is used with the common conversions \n \r \t \f \b \a \e \0; the string must be closed with ’&quot;’. Please note that the quotes and backslashes need to be escaped from shell and <b>socat</b> conversion. No implicit \0 is appended. <br/> Example: <b>&quot;Hello world!\n&quot;</b></dd> 
<dt>’</dt> 
<dd>A single char, with the usual conversions. Please note that the quotes and backslashes need to be escaped from shell and <b>socat</b> conversion. <br/> Example: <b>’a’</b> Data items may be separated with white space without need to repeat the type specifier again.</dd> 
<dt>directory</dt> 
<dd>A string with usual UN*X directory name semantics.</dd> 
<dt>facility</dt> 
<dd>The name of a syslog facility in lower case characters.</dd> 
<dt>fdnum</dt> 
<dd>An unsigned int type, read with strtoul() , specifying a UN*X file descriptor.</dd> 
<dt>filename</dt> 
<dd>A string with usual UN*X filename semantics.</dd> 
<dt>group</dt> 
<dd>If the first character is a decimal digit, the value is read with strtoul() as unsigned integer specifying a group id. Otherwise, it must be an existing group name.</dd> 
<dt>int</dt> 
<dd>A number following the rules of the strtol() function with base &quot;0&quot;, i.e. decimal number, octal number with leading &quot;0&quot;, or hexadecimal number with leading &quot;0x&quot;. The value must fit into a C int.</dd> 
<dt>interface</dt> 
<dd>A string specifying the device name of a network interface as shown by ifconfig or procan, e.g. &quot;eth0&quot;.</dd> 
<dt>IP address</dt> 
<dd>An IPv4 address in numbers-and-dots notation, an IPv6 address in hex notation enclosed in brackets, or a hostname that resolves to an IPv4 or an IPv6 address. <br/> Examples: 127.0.0.1, [::1], www.dest-unreach.org, dns1</dd> 
<dt>IPv4 address</dt> 
<dd>An IPv4 address in numbers-and-dots notation or a hostname that resolves to an IPv4 address. <br/> Examples: 127.0.0.1, www.dest-unreach.org, dns2</dd> 
<dt>IPv6 address</dt> 
<dd>An IPv6 address in hexnumbers-and-colons notation enclosed in brackets, or a hostname that resolves to an IPv6 address. <br/> Examples: [::1], [1234:5678:9abc:def0:1234:5678:9abc:def0], ip6name.domain.org</dd> 
<dt>long</dt> 
<dd>A number read with strtol() . The value must fit into a C long.</dd> 
<dt>long long</dt> 
<dd>A number read with strtoll() . The value must fit into a C long long.</dd> 
<dt>off_t</dt> 
<dd>An implementation dependent signed number, usually 32 bits, read with strtol or strtoll.</dd> 
<dt>off64_t</dt> 
<dd>An implementation dependent signed number, usually 64 bits, read with strtol or strtoll.</dd> 
<dt>mode_t</dt> 
<dd>An unsigned integer, read with strtoul() , specifying mode (permission) bits.</dd> 
<dt>pid_t</dt> 
<dd>A number, read with strtol() , specifying a process id.</dd> 
<dt>port</dt> 
<dd>A uint16_t (16 bit unsigned number) specifying a TCP or UDP port, read with strtoul() .</dd> 
<dt>protocol</dt> 
<dd>An unsigned 8 bit number, read with strtoul() .</dd> 
<dt>size_t</dt> 
<dd>An unsigned number with size_t limitations, read with strtoul .</dd> 
<dt>sockname</dt> 
<dd>A socket address. See address-option `bind’</dd> 
<dt>string</dt> 
<dd>A sequence of characters, not containing ’\0’ and, depending on the position within the command line, ’:’, ’,’, or &quot;!!&quot;. Note that you might have to escape shell meta characters in the command line.</dd> 
<dt>TCP service</dt> 
<dd>A service name, not starting with a digit, that is resolved by getservbyname() , or an unsigned int 16 bit number read with strtoul() .</dd> 
<dt>timeval</dt> 
<dd>A double float specifying seconds; the number is mapped into a struct timeval, consisting of seconds and microseconds.</dd> 
<dt>timespec</dt> 
<dd>A double float specifying seconds; the number is mapped into a struct timespec, consisting of seconds and nanoseconds.</dd> 
<dt>UDP service</dt> 
<dd>A service name, not starting with a digit, that is resolved by getservbyname() , or an unsigned int 16 bit number read with strtoul() .</dd> 
<dt>unsigned int</dt> 
<dd>A number read with strtoul() . The value must fit into a C unsigned int.</dd> 
<dt>user</dt> 
<dd>If the first character is a decimal digit, the value is read with strtoul() as unsigned integer specifying a user id. Otherwise, it must be an existing user name.</dd> 
<dt>VSOCK cid</dt> 
<dd>A uint32_t (32 bit unsigned number) specifying a VSOCK Context Identifier (CID), read with strtoul() . There are several special addresses: VMADDR_CID_ANY (-1U) means any address for binding; VMADDR_CID_HOST (2) is the well-known address of the host.</dd> 
<dt>VSOCK port</dt> 
<dd>A uint32_t (32 bit unsigned number) specifying a VSOCK port, read with strtoul() .  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>socat - TCP4:www.domain.org:80</b>
</pre>
<dl> 
 
<dd>transfers data between STDIO (-) and a TCP4 connection to port 80 of host www.domain.org. This example results in an interactive connection similar to telnet or netcat. The stdin terminal parameters are not changed, so you may close the relay with ^D or abort it with ^C.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>TCP4-LISTEN:www \ </b>
<b>TCP4:www.domain.org:www</b></pre> <pre></pre>
<dl> 
 
<dd>installs a simple TCP port forwarder. With TCP4-LISTEN it listens on local port &quot;www&quot; until a connection comes in, accepts it, then connects to the remote host (TCP4) and starts data transfer. It will not accept a second connection.</dd>
</dl>

<pre><b>socat -d -d -lmlocal2 \</b></pre> <pre><b>TCP4-LISTEN:80,bind=myaddr1,reuseaddr,fork,su=nobody,range=10.0.0.0/8 \ </b>
<b>TCP4:www.domain.org:80,bind=myaddr2</b></pre> <pre></pre>
<dl> 
 
<dd>TCP port forwarder, each side bound to another local IP address (bind). This example handles an almost arbitrary number of parallel or consecutive connections by fork’ing a new process after each accept() . It provides a little security by su’ing to user nobody after forking; it only permits connections from the private 10 network (range); due to reuseaddr, it allows immediate restart after master process’s termination, even if some child sockets are not completely shut down. With -lmlocal2, socat logs to stderr until successfully reaching the accept loop. Further logging is directed to syslog with facility local2.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>TCP4-LISTEN:5555,fork,tcpwrap=script \ </b>
<b>EXEC:/bin/myscript,chroot=/home/sandbox,su-d=sandbox,pty,stderr</b></pre> <pre></pre>
<dl> 
 
<dd>a simple server that accepts connections (TCP4-LISTEN) and fork’s a new child process for each connection; every child acts as single relay. The client must match the rules for daemon process name &quot;script&quot; in /etc/hosts.allow and /etc/hosts.deny, otherwise it is refused access (see &quot;man 5 hosts_access&quot;). For EXEC’uting the program, the child process chroot’s to <b>/home/sandbox</b>, su’s to user sandbox, and then starts the program <b>/home/sandbox/bin/myscript</b>. <b>Socat</b> and myscript communicate via a pseudo tty (pty); myscript’s stderr is redirected to stdout, so its error messages are transferred via <b>socat</b> to the connected client.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>EXEC:&quot;mail.sh target@domain.com&quot;,fdin=3,fdout=4 \ </b>
<b>TCP4:mail.relay.org:25,crnl,bind=alias1.server.org,mss=512</b></pre> <pre></pre>
<dl> 
 
<dd><b>mail.sh</b> is a shell script, distributed with <b>socat</b>, that implements a simple SMTP client. It is programmed to &quot;speak&quot; SMTP on its FDs 3 (in) and 4 (out). The fdin and fdout options tell <b>socat</b> to use these FDs for communication with the program. Because mail.sh inherits stdin and stdout while <b>socat</b> does not use them, the script can read a mail body from stdin. <b>Socat</b> makes alias1 your local source address (bind), cares for correct network line termination (crnl) and sends at most 512 data bytes per packet (mss).</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>-,escape=0x0f \ </b>
<b>/dev/ttyS0,rawer,crnl</b></pre> <pre></pre>
<dl> 
 
<dd>opens an interactive connection via the serial line, e.g. for talking with a modem. rawer sets the console’s and ttyS0’s terminal parameters to practicable values, crnl converts to correct newline characters. escape allows terminating the socat process with character control-O.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>UNIX-LISTEN:/tmp/.X11-unix/X1,fork \ </b>
<b>SOCKS4:host.victim.org:127.0.0.1:6000,socksuser=nobody,sourceport=20</b></pre> <pre></pre>
<dl> 
 
<dd>with UNIX-LISTEN, <b>socat</b> opens a listening UNIX domain socket <b>/tmp/.X11-unix/X1</b>. This path corresponds to local XWindow display :1 on your machine, so XWindow client connections to DISPLAY=:1 are accepted. <b>Socat</b> then speaks with the SOCKS4 server host.victim.org that might permit sourceport 20 based connections due to an FTP related weakness in its static IP filters. <b>Socat</b> pretends to be invoked by socksuser nobody, and requests to be connected to loopback port 6000 (only weak sockd configurations will allow this). So we get a connection to the victims XWindow server and, if it does not require MIT cookies or Kerberos authentication, we can start work. Please note that there can only be one connection at a time, because TCP can establish only one session with a given set of addresses and ports.</dd>
</dl>

<pre><b>socat -u \</b></pre> <pre><b>/tmp/readdata,seek-end=0,ignoreeof \</b>
<b></b><b>STDIO</b><b></b></pre> <pre></pre>
<dl> 
 
<dd>this is an example for unidirectional data transfer (-u). <b>Socat</b> transfers data from file /tmp/readdata (implicit address GOPEN), starting at its current end (seek-end=0 lets <b>socat</b> start reading at current end of file; use seek=0 or no seek option to first read the existing data) in a &quot;tail -f&quot; like mode (ignoreeof). The &quot;file&quot; might also be a listening UNIX domain socket (do not use a seek option then).</dd>
</dl>

<pre><b>(sleep 5; echo PASSWORD; sleep 5; echo ls; sleep 1) | \</b>
<b></b><b>socat - \</b></pre> <pre><b>EXEC:'ssh -l user server',pty,setsid,ctty</b></pre> <pre></pre>
<dl> 
 
<dd>EXEC’utes an ssh session to server. Uses a pty for communication between <b>socat</b> and ssh, makes it ssh’s controlling tty (ctty), and makes this pty the owner of a new process group (setsid), so ssh accepts the password from <b>socat</b>.</dd>
</dl>

<pre><b>socat -u \</b></pre> <pre><b>TCP4-LISTEN:3334,reuseaddr,fork \ </b>
<b>OPEN:/tmp/in.log,creat,append</b></pre> <pre></pre>
<dl> 
 
<dd>implements a simple network based message collector. For each client connecting to port 3334, a new child process is generated (option fork). All data sent by the clients are append’ed to the file /tmp/in.log. If the file does not exist, socat creat’s it. Option reuseaddr allows immediate restart of the server process.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>PTY,link=$HOME/dev/vmodem0,rawer,wait-slave \ </b>
<b>EXEC:'&quot;ssh modemserver.us.org socat - /dev/ttyS0,nonblock,rawer&quot;'</b></pre> <pre></pre>
<dl> 
 
<dd>generates a pseudo terminal device (PTY) on the client that can be reached under the symbolic link <b>$HOME/dev/vmodem0</b>. An application that expects a serial line or modem can be configured to use <b>$HOME/dev/vmodem0</b>; its traffic will be directed to a modemserver via ssh where another socat instance links it to <b>/dev/ttyS0</b>.</dd>
</dl>

<pre><b>sudo socat --experimental \</b></pre> <pre><b>TCP4-LISTEN:8000,reuseaddr,fork,netns=namespace1 \ </b>
<b>TCP4-CONNECT:server2:8000</b></pre> <pre></pre>
<dl> 
 
<dd>creates a listener in the given network namespace that accepts TCP connections on port 8000 and forwards them to server2.</dd>
</dl>

<pre><b>sudo socat --experimental \</b></pre> <pre><b>TUN:192.168.2.1/24,up \ </b>
<b>TUN:192.168.2.2/24,up,netns=namespace2</b></pre> <pre></pre>
<dl> 
 
<dd>creates two virtual network interfaces, one in default namespace, the other one in namespace2, and forwards packets between them, acting as a virtual network connection.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>TCP4-LISTEN:2022,reuseaddr,fork \ </b>
<b>PROXY:proxy.local:www.domain.org:22,proxyport=3128,proxyauth=username:s3cr3t</b></pre> <pre></pre>
<dl> 
 
<dd>starts a forwarder that accepts connections on port 2022, and directs them through the proxy daemon listening on port 3128 (proxyport) on host proxy.local, using the CONNECT method, where they are authenticated as &quot;username&quot; with &quot;s3cr3t&quot; (proxyauth). proxy.local should establish connections to host www.domain.org on port 22 then.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>SSL:server:4443,cafile=./server.crt,cert=./client.pem</b></pre> <pre></pre>
<dl> 
 
<dd>is an OpenSSL client that tries to establish a secure connection to an SSL server. Option cafile specifies a file that contains trust certificates: we trust the server only when it presents one of these certificates and proofs that it owns the related private key. Otherwise the connection is terminated. With cert a file containing the client certificate and the associated private key is specified. This is required in case the server wishes a client authentication; many Internet servers do not. <br/> The first address (’-’) can be replaced by almost any other socat address.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>OPENSSL-LISTEN:4443,reuseaddr,pf=ip4,fork,cert=./server.pem,cafile=./client.crt \ </b>
<b>PIPE</b></pre> <pre></pre>
<dl> 
 
<dd>is an OpenSSL server that accepts TCP connections, presents the certificate from the file server.pem and forces the client to present a certificate that is verified against cafile.crt. <br/> The second address (’PIPE’) can be replaced by almost any other socat address. <br/> For instructions on generating and distributing OpenSSL keys and certificates see the additional socat docu socat-openssl.txt.</dd>
</dl>

<pre><b>echo |</b>
<b>socat -u - \</b></pre> <pre><b>FILE:/tmp/bigfile,create,largefile,seek=100000000000</b></pre> <pre></pre>
<dl> 
 
<dd>creates a 100GB+1B sparse file; this requires a file system type that supports this (ext2, ext3, ext4, reiserfs, xfs; not minix, vfat). The operation of writing 1 byte might take long (reiserfs: some minutes; ext2: &quot;no&quot; time), and the resulting file can consume some disk space with just its inodes (reiserfs: 2MB; ext2: 16KB).</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>TCP-L:7777,reuseaddr,fork \ </b>
<b>SYSTEM:'filan -i 0 -s &gt;&amp;2',nofork</b></pre> <pre></pre>
<dl> 
 
<dd>listens for incoming TCP connections on port 7777. For each accepted connection, invokes a shell. This shell has its stdin and stdout directly connected to the TCP socket (nofork). The shell starts filan and lets it print the socket addresses to stderr (your terminal window).</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>STDIO,cfmakeraw \ </b>
<b>SHELL,pty,setsid,ctty,stderr</b></pre> <pre></pre>
<dl> 
 
<dd>creates a shell in the current terminal that provides job control, history etc.</dd>
</dl>

<pre><b>echo -e &quot;\0\14\0\0\c&quot; |</b>
<b>socat -u - \</b></pre> <pre><b>FILE:/usr/bin/squid.exe,seek=0x00074420</b></pre> <pre></pre>
<dl> 
 
<dd>functions as primitive binary editor: it writes the 4 bytes 000 014 000 000 to the executable /usr/bin/squid.exe at offset 0x00074420 (this was a real world patch to make the squid executable from Cygwin run under Windows, in 2004).</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>TCP:www.blackhat.org:31337,readbytes=1000</b></pre> <pre></pre>
<dl> 
 
<dd>connects to an unknown service and prevents being flooded.</dd>
</dl>

<pre><b>socat -U \</b></pre> <pre><b>TCP:target:9999,end-close \ </b>
<b>TCP-L:8888,reuseaddr,fork</b></pre> <pre></pre>
<dl> 
 
<dd>merges data arriving from different TCP streams on port 8888 to just one stream to target:9999. The end-close option prevents the child processes forked off by the second address from terminating the shared connection to 9999 (<a href="/docs/linux/man/2-close/">close</a>(2) just unlinks the inode which stays active as long as the parent process lives; <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) would actively terminate the connection).</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>TCP-LISTEN:10021,reuseaddr,socktype=6,protocol=33,fork PIPE</b></pre> <pre></pre>
<dl> 
 
<dd>is a simple DCCP echo server. DCCP is now directly provisioned in <b>socat</b>, however this example shows how use <b>socat</b>s TCP procedures and change the socket type to SOCK_DCCP=6 (on Linux) and the IP protocol to IPPROTO_DCCP=33.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>TCP:&lt;server&gt;:10021,reuseaddr,socktype=6,protocol=33,fork</b></pre> <pre></pre>
<dl> 
 
<dd>is a simple DCCP client. DCCP is now directly provisioned in <b>socat</b>, however this example shows how use <b>socat</b>s TCP procedures, but changes the socket type to SOCK_DCCP=6 (on Linux) and the IP protocol to IPPROTO_DCCP=33.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>UDP4-DATAGRAM:192.168.1.0:123,sp=123,broadcast,range=192.168.1.0/24</b></pre> <pre></pre>
<dl> 
 
<dd>sends a broadcast to the network 192.168.1.0/24 and receives the replies of the timeservers there. Ignores NTP packets from hosts outside this network.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>SOCKET-DATAGRAM:2:2:17:x007bxc0a80100x0000000000000000,bind=x007bx00000000x0000000000000000,setsockopt-int=1:6:1,range=x0000xc0a80100x0000000000000000:x0000xffffff00x0000000000000000</b></pre> <pre></pre>
<dl> 
 
<dd>is semantically equivalent to the previous example, but all parameters are specified in generic form. the value 6 of setsockopt-int is the Linux value for SO_BROADCAST.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>IP4-DATAGRAM:255.255.255.255:44,broadcast,range=10.0.0.0/8</b></pre> <pre></pre>
<dl> 
 
<dd>sends a broadcast to the local network(s) using protocol 44. Accepts replies from the private address range only.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>UDP4-DATAGRAM:224.255.0.1:6666,bind=:6666,ip-add-membership=224.255.0.1:eth0</b></pre> <pre></pre>
<dl> 
 
<dd>transfers data from stdin to the specified multicast address using UDP. Both local and remote ports are 6666. Tells the interface eth0 to also accept multicast packets of the given group. Multiple hosts on the local network can run this command, so all data sent by any of the hosts will be received by all the other ones. Note that there are many possible reasons for failure, including IP-filters, routing issues, wrong interface selection by the operating system, bridges, or a badly configured switch.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>UDP:host2:4443 \ </b>
<b>TUN:192.168.255.1/24,up</b></pre> <pre></pre>
<dl> 
 
<dd>establishes one side of a virtual (but not private!) network with host2 where a similar process might run, with UDP-L and tun address 192.168.255.2. They can reach each other using the addresses 192.168.255.1 and 192.168.255.2. Note that streaming eg.via TCP or SSL does not guarantee to retain packet boundaries and might thus cause packet loss.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>VSOCK-CONNECT:2:1234</b></pre> <pre></pre>
<dl> 
 
<dd>establishes a VSOCK connection with the host (host is always reachable with the well-know CID=2) on 1234 port.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>VSOCK-LISTEN:1234</b></pre> <pre></pre>
<dl> 
 
<dd>listens for a VSOCK connection on 1234 port.</dd>
</dl>

<pre><b>socat - \</b></pre> <pre><b>VSOCK-CONNECT:31:4321,bind:5555</b></pre> <pre></pre>
<dl> 
 
<dd>establishes a VSOCK connection with the guest that have CID=31 on 1234 port, binding the local socket to the 5555 port.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>VSOCK-LISTEN:3333,reuseaddr,fork \ </b>
<b>VSOCK-CONNECT:42,3333</b></pre> <pre></pre>
<dl> 
 
<dd>starts a forwarder that accepts VSOCK connections on port 3333, and directs them to the guest with CID=42 on the same port.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>VSOCK-LISTEN:22,reuseaddr,fork \ </b>
<b>TCP:localhost:22</b></pre> <pre></pre>
<dl> 
 
<dd>forwards VSOCK connections from 22 port to the local SSH server. Running this in a VM allows you to connect via SSH from the host using VSOCK, as in the example below.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>TCP4-LISTEN:22222,reuseaddr,fork \ </b>
<b>VSOCK-CONNECT:33:22</b></pre> <pre></pre>
<dl> 
 
<dd>forwards TCP connections from 22222 port to the guest with CID=33 listening on VSOCK port 22. Running this in the host, allows you to connect via SSH running &quot;ssh -p 22222 user@localhost&quot;, if the guest runs the example above.</dd>
</dl>

<pre><b>socat \</b></pre> <pre><b>PTY,link=/var/run/ppp,rawer \ </b>
<b>INTERFACE:hdlc0</b></pre> <pre></pre>
<dl> 
 
<dd>circumvents the problem that pppd requires a serial device and thus might not be able to work on a synchronous line that is represented by a network device. socat creates a PTY to make pppd happy, binds to the network interface hdlc0, and can transfer data between both devices. Use pppd on device /var/run/ppp then.</dd>
</dl>

<pre><b>socat -u \</b></pre> <pre><b>STDIO \ </b>
<b>POSIXMQ-SEND:/queue1,unlink-early,mq-prio=10</b></pre> <pre></pre>
<dl> 
 
<dd>Writes packets read from stdio (i.e., lines of input when run interactively) into POSIX message queue, with priority 10.</dd>
</dl>

<pre><b>socat -u \</b></pre> <pre><b>POSIXMQ-RECV:/queue1,fork,max-children=3 \ </b>
<b>SYSTEM:&quot;worker.sh&quot;</b></pre> <pre></pre>
<dl> 
 
<dd>Receives messages (packets) from POSIX message queue and, for each message, forks a sub process that reads and processes the message. At most 3 sub processes are allowed at the same time.</dd>
</dl>

<pre><b>socat -T 1 -d -d \</b></pre> <pre><b>TCP-L:10081,reuseaddr,fork,crlf \ </b>
<b>SYSTEM:&quot;echo -e \&quot;\\\&quot;HTTP/1.0 200 OK\\\nDocumentType: text/plain\\\n\\\ndate: \$\(date\)\\\nserver:\$SOCAT_SOCKADDR:\$SOCAT_SOCKPORT\\\nclient: \$SOCAT_PEERADDR:\$SOCAT_PEERPORT\\\n\\\&quot;\&quot;; cat; echo -e \&quot;\\\&quot;\\\n\\\&quot;\&quot;&quot;</b></pre> <pre></pre>
<dl> 
 
<dd>creates a very primitive HTTP echo server: each HTTP client that connects gets a valid HTTP reply that contains information about the client address and port as it is seen by the server host, the host address (which might vary on multihomed servers), and the original client request.</dd>
</dl>

<pre><b>socat -d -d \</b></pre> <pre><b>UDP4-RECVFROM:9999,so-broadcast,so-timestamp,ip-pktinfo,ip-recverr,ip-recvopts,ip-recvtos,ip-recvttl!!- \ </b>
<b>SYSTEM:'export; sleep 1' |</b></pre> <pre><b>grep SOCAT</b>
</pre>
<dl> 
 
<dd>waits for an incoming UDP packet on port 9999 and prints the environment variables provided by socat. On BSD based systems you have to replace ip-pktinfo with ip-recvdstaddr,ip-recvif. Especially of interest is SOCAT_IP_DSTADDR: it contains the target address of the packet which may be a unicast, multicast, or broadcast address.</dd>
</dl>

<pre><b>echo -e &quot;M-SEARCH * HTTP/1.1\nHOST: 239.255.255.250:1900\nMAN: \&quot;ssdp:discover\&quot;\nMX: 4\nST: \&quot;ssdp:all\&quot;\n&quot; |</b>
<b>socat - \</b></pre> <pre><b>UDP-DATAGRAM:239.255.255.250:1900,crlf</b></pre> <pre></pre>
<dl> 
 
<dd>sends an SSDP (Simple Service Discovery Protocol) query to the local network and collects and outputs the answers received.</dd>
</dl>

<pre><b>systemd-socket-activate -l 1077 --inetd socat ACCEPT:0,fork PIPE</b>
</pre>
<dl> 
 
<dd>systemd-socket-activate is a program for testing systemd socket activation of daemons. With --inetd it waits for a connection on the specified port. It does not accept the connection but passes the listening file descriptor as FDs 0 and 1. <b>Socat</b> accepts the waiting connection and starts data transfer.</dd>
</dl>

<pre><b>sudo socat -u TEXT:&quot;0 $((2**31-1))&quot; /proc/sys/net/ipv4/ping_group_range</b>
</pre>
<dl> 
 
<dd>Writes text into a /proc/sys/ file using sudo using <b>socat</b> TEXT address instead of piping it to a tee under sudo.</dd> 
<dt><b></b><b></b></dt> 

</dl> <h2>DIAGNOSTICS</h2>
<p><b>Socat</b> uses a logging mechanism that allows filtering messages by severity. The severities provided are more or less compatible to the appropriate syslog priority. With one or up to four occurrences of the -d command line option, the lowest priority of messages that are issued can be selected. Each message contains a single uppercase character specifying the messages severity (one of F, E, W, N, I, or D)</p>
<dl> 
<dt>FATAL:</dt> 
<dd>Conditions that require unconditional and immediate program termination.</dd> 
<dt>ERROR:</dt> 
<dd>Conditions that prevent proper program processing. Usually the program is terminated (see option -s).</dd> 
<dt>WARNING:</dt> 
<dd>Something did not function correctly or is in a state where correct further processing cannot be guaranteed, but might be possible.</dd> 
<dt>NOTICE:</dt> 
<dd>Interesting actions of the program, e.g. for supervising <b>socat</b> in some kind of server mode.</dd> 
<dt>INFO:</dt> 
<dd>Description of what the program does, and maybe why it happens. Allows monitoring the lifecycles of file descriptors.</dd> 
<dt>DEBUG:</dt> 
<dd>Description of how the program works, all system or library calls and their results.  </dd>
</dl>
<p>Log messages can be written to stderr, to a file, or to syslog.</p>
<p>On exit, <b>socat</b> gives status 0 if it terminated due to EOF or inactivity timeout, with a positive value on error, and with a negative value on fatal error.</p> <h2>FILES</h2>
<p>/usr/bin/socat <br/> /usr/bin/filan <br/> /usr/bin/procan</p> <h2>SIGNALS</h2>
<dl> 
<dt>SIGUSR1:</dt> 
<dd>Causes logging of current transfer statistics. <br/> See also option --statistics  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Input variables carry information from the environment to socat, output variables are set by socat for use in executed scripts and programs.</p>
<p>In the output variables beginning with &quot;SOCAT&quot; this prefix is actually replaced by the upper case name of the executable or the value of option -lp.</p>
<dl> 
<dt><b>SOCAT_DEFAULT_LISTEN_IP</b> (input)</dt> 
<dd>(Values 4 or 6) Sets the IP version to be used for listen, recv, and recvfrom addresses if no pf (protocol-family) option is given. Is overridden by socat options -4 or -6.</dd> 
<dt><b>SOCAT_PREFERRED_RESOLVE_IP</b> (input)</dt> 
<dd>(Values 0, 4, or 6) Sets the IP version to be used when resolving target host names when version is not specified by address type, option pf (protocol-family), or address format. If name resolution does not return a matching entry, the first result (with differing IP version) is taken. With value 0, socat always selects the first record and its IP version.</dd> 
<dt><b>SOCAT_MAIN_WAIT</b> (input)</dt> 
<dd>Specifies the time (seconds) to sleep the main process on begin of main\(). Useful for debugging.</dd> 
<dt><b>SOCAT_TRANSFER_WAIT</b> (input)</dt> 
<dd>Specifies the time (seconds) to sleep the process after opening addresses before entering the transfer loop. Useful for debugging.</dd> 
<dt><b>SOCAT_FORK_WAIT</b> (input)</dt> 
<dd>Specifies the time (seconds) to sleep the parent and child processes after successful fork(). Useful for debugging.</dd> 
<dt><b>SOCAT_VERSION</b> (output)</dt> 
<dd>Socat sets this variable to its version string, e.g. &quot;1.7.0.0&quot; for released versions or e.g. &quot;1.6.0.1+envvar&quot; for temporary versions; can be used in scripts invoked by socat.</dd> 
<dt><b>SOCAT_PID</b> (output)</dt> 
<dd>Socat sets this variable to its process id. In case of fork address option, SOCAT_PID gets the child processes id. Forking for exec, system, and SHELL does not change SOCAT_PID.</dd> 
<dt><b>SOCAT_PPID</b> (output)</dt> 
<dd>Socat sets this variable to its process id. In case of fork, SOCAT_PPID keeps the pid of the master process.</dd> 
<dt><b>SOCAT_PEERADDR</b> (output)</dt> 
<dd>With passive socket addresses (all LISTEN and RECVFROM addresses), this variable is set to a string describing the peers socket address. Port information is not included.</dd> 
<dt><b>SOCAT_PEERPORT</b> (output)</dt> 
<dd>With appropriate passive socket addresses (TCP, UDP, and SCTP - LISTEN and RECVFROM), this variable is set to a string containing the number of the peer port.</dd> 
<dt><b>SOCAT_SOCKADDR</b> (output)</dt> 
<dd>With all LISTEN addresses, this variable is set to a string describing the local socket address. Port information is not included example</dd> 
<dt><b>SOCAT_SOCKPORT</b> (output)</dt> 
<dd>With TCP-LISTEN, UDP-LISTEN, and SCTP-LISTEN addresses, this variable is set to the local port.</dd> 
<dt><b>SOCAT_TIMESTAMP</b> (output)</dt> 
<dd>With all RECVFROM addresses where address option so-timestamp is applied, socat sets this variable to the resulting timestamp.</dd> 
<dt><b>SOCAT_IP_OPTIONS</b> (output)</dt> 
<dd>With all IPv4 based RECVFROM addresses where address option ip-recvopts is applied, socat fills this variable with the IP options of the received packet.</dd> 
<dt><b>SOCAT_IP_DSTADDR</b> (output)</dt> 
<dd>With all IPv4 based RECVFROM addresses where address option ip-recvdstaddr (BSD) or ip-pktinfo (other platforms) is applied, socat sets this variable to the destination address of the received packet. This is particularly useful to identify broadcast and multicast addressed packets.</dd> 
<dt><b>SOCAT_IP_IF</b> (output)</dt> 
<dd>With all IPv4 based RECVFROM addresses where address option ip-recvif (BSD) or ip-pktinfo (other platforms) is applied, socat sets this variable to the name of the interface where the packet was received.</dd> 
<dt><b>SOCAT_IP_LOCADDR</b> (output)</dt> 
<dd>With all IPv4 based RECVFROM addresses where address option ip-pktinfo is applied, socat sets this variable to the address of the interface where the packet was received.</dd> 
<dt><b>SOCAT_IP_TOS</b> (output)</dt> 
<dd>With all IPv4 based RECVFROM addresses where address option ip-recvtos is applied, socat sets this variable to the TOS (type of service) of the received packet.</dd> 
<dt><b>SOCAT_IP_TTL</b> (output)</dt> 
<dd>With all IPv4 based RECVFROM addresses where address option ip-recvttl is applied, socat sets this variable to the TTL (time to live) of the received packet.</dd> 
<dt><b>SOCAT_IPV6_HOPLIMIT</b> (output)</dt> 
<dd>With all IPv6 based RECVFROM addresses where address option ipv6-recvhoplimit is applied, socat sets this variable to the hoplimit value of the received packet.</dd> 
<dt><b>SOCAT_IPV6_DSTADDR</b> (output)</dt> 
<dd>With all IPv6 based RECVFROM addresses where address option ipv6-recvpktinfo is applied, socat sets this variable to the destination address of the received packet.</dd> 
<dt><b>SOCAT_IPV6_TCLASS</b> (output)</dt> 
<dd>With all IPv6 based RECVFROM addresses where address option ipv6-recvtclass is applied, <b>socat</b> sets this variable to the transfer class of the received packet.</dd> 
<dt><b>SOCAT_OPENSSL_X509_ISSUER</b> (output)</dt> 
<dd>Issuer field from peer certificate</dd> 
<dt><b>SOCAT_OPENSSL_X509_SUBJECT</b> (output)</dt> 
<dd>Subject field from peer certificate</dd> 
<dt><b>SOCAT_OPENSSL_X509_COMMONNAME</b> (output)</dt> 
<dd>commonName entries from peer certificates subject. Multiple values are separated by &quot; // &quot;.</dd> 
<dt><b>SOCAT_OPENSSL_X509_*</b> (output)</dt> 
<dd>all other entries from peer certificates subject</dd> 
<dt><b>SOCAT_OPENSSL_X509V3_DNS</b> (output)</dt> 
<dd>DNS entries from peer certificates extensions - subjectAltName field. Multiple values are separated by &quot; // &quot;.</dd> 
<dt><b>HOSTNAME</b> (input)</dt> 
<dd>Is used to determine the hostname for logging (see -lh).</dd> 
<dt><b>LOGNAME</b> (input)</dt> 
<dd>Is used as name for the socks client user name if no socksuser is given. <br/> With options su and su-d, LOGNAME is set to the given user name.</dd> 
<dt><b>USER</b> (input)</dt> 
<dd>Is used as name for the socks client user name if no socksuser is given and LOGNAME is empty. <br/> With options su and su-d, USER is set to the given user name.</dd> 
<dt><b>SHELL</b> (output)</dt> 
<dd>With options su and su-d, SHELL is set to the login shell of the given user.</dd> 
<dt><b>PATH</b> (output)</dt> 
<dd>Can be set with option path for exec, system, and SHELL addresses.</dd> 
<dt><b>HOME</b> (output)</dt> 
<dd>With options su and su-d, HOME is set to the home directory of the given user.</dd>
</dl> <h2>CREDITS</h2>
<p>The work of the following groups and organizations was invaluable for this project:</p>
<p>The <i>FSF</i> (GNU, http://www.fsf.org/) project with their free and portable development software and lots of other useful tools and libraries.</p>
<p>The <i>Linux developers community</i> (http://www.linux.org/) for providing a free, open source operating system.</p>
<p>The <i>Open Group</i> (http://www.unix-systems.org/) for making their standard specifications available on the Internet for free.</p> <h2>VERSION</h2>
<p>This man page describes version 1.8.1 of <b>socat</b>.</p> <h2>BUGS</h2>
<p>Addresses cannot be nested, so a single socat process cannot, e.g., drive ssl over socks.</p>
<p>Address option ftruncate without value uses default 1 instead of 0.</p>
<p>Verbose modes (-x and/or -v) display line termination characters inconsistently when address options cr or crnl are used: They show the data <i>after</i> conversion in either direction.</p>
<p>The licenses of OpenSSL and GNU Readline are incompatible. Therefore readline support is disabled in Debian.</p>
<p>Send bug reports to &lt;socat@dest-unreach.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nc/">nc</a>(1), rinetd(8), openssl(1), <a href="/docs/linux/man/8-stunnel/">stunnel</a>(8), <a href="/docs/linux/man/1-rlwrap/">rlwrap</a>(1), <a href="/docs/linux/man/1-setsid/">setsid</a>(1)</p>
<p><b>Socat</b> home page http://www.dest-unreach.org/socat/</p> <h2>AUTHOR</h2>
<p>Gerhard Rieger &lt;rieger@dest-unreach.org&gt; and contributors</p>
