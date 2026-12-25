---

title: "iperf3(1)"
name: "iperf3"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iperf3/"
description: "iperf3 – perform network throughput tests"
---

<p>iperf3 – perform network throughput tests</p> <h2>SYNOPSIS</h2>
<pre><code>iperf3 -s [ options ]
  
  iperf3 -c server [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>iperf3 is a tool for performing network throughput measurements. It can test TCP, UDP, or SCTP throughput. To perform an iperf3 test the user must establish both a server and a client.</p>
<p>The iperf3 executable contains both client and server functionality. An iperf3 server can be started using either of the -s or --server command-line parameters, for example:</p>
<dl> 
 
<dd><b>iperf3 -s</b></dd> 
 
<dd><b>iperf3 --server </b></dd>
</dl>
<p>Note that many iperf3 parameters have both short (-s) and long (--server) forms. In this section we will generally use the short form of command-line flags, unless only the long form of a flag is available.</p>
<p>By default, the iperf3 server listens on TCP port 5201 for connections from an iperf3 client. A custom port can be specified by using the -p flag, for example:</p>
<dl> 
 
<dd><b>iperf3 -s -p 5002</b></dd>
</dl>
<p>After the server is started, it will listen for connections from iperf3 clients (in other words, the iperf3 program run in client mode). The client mode can be started using the -c command-line option, which also requires a host to which iperf3 should connect. The host can be specified by hostname, IPv4 literal, or IPv6 literal:</p>
<dl> 
 
<dd><b>iperf3 -c iperf3.example.com</b></dd> 
 
<dd><b>iperf3 -c 192.0.2.1</b></dd> 
 
<dd><b>iperf3 -c 2001:db8::1</b></dd>
</dl>
<p>If the iperf3 server is running on a non-default TCP port, that port number needs to be specified on the client as well:</p>
<dl> 
 
<dd><b>iperf3 -c iperf3.example.com -p 5002</b></dd>
</dl>
<p>The initial TCP connection is used to exchange test parameters, control the start and end of the test, and to exchange test results. This is sometimes referred to as the &quot;control connection&quot;. The actual test data is sent over a separate TCP connection, as a separate flow of UDP packets, or as an independent SCTP connection, depending on what protocol was specified by the client.</p>
<p>Normally, the test data is sent from the client to the server, and measures the upload speed of the client. Measuring the download speed from the server can be done by specifying the -R flag on the client. This causes data to be sent from the server to the client.</p>
<dl> 
 
<dd><b>iperf3 -c iperf3.example.com -p 5202 -R</b></dd>
</dl>
<p>Results are displayed on both the client and server. There will be at least one line of output per measurement interval (by default a measurement interval lasts for one second, but this can be changed by the -i option). Each line of output includes (at least) the time since the start of the test, amount of data transferred during the interval, and the average bitrate over that interval. Note that the values for each measurement interval are taken from the point of view of the endpoint process emitting that output (in other words, the output on the client shows the measurement interval data for the client.</p>
<p>At the end of the test is a set of statistics that shows (at least as much as possible) a summary of the test as seen by both the sender and the receiver, with lines tagged accordingly. Recall that by default the client is the sender and the server is the receiver, although as indicated above, use of the <b>-R</b> flag will reverse these roles.</p>
<p>The client can be made to retrieve the server-side output for a given test by specifying the --get-server-output flag.</p>
<p>Either the client or the server can produce its output in a JSON structure, useful for integration with other programs, by passing it the -J flag. Normally the contents of the JSON structure are only completely known after the test has finished, no JSON output will be emitted until the end of the test. By enabling line-delimited JSON multiple objects will be emitted to provide a real-time parsable JSON output.</p>
<p>iperf3 has a (overly) large set of command-line options that can be used to set the parameters of a test. They are given in the &quot;GENERAL OPTIONS&quot; section of the manual page below, as well as summarized in iperf3's help output, which can be viewed by running iperf3 with the -h flag.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--port</b> <i>n</i></dt> 
<dd>Set server port to listen on/connect to to <i>n</i> (default 5201)</dd> 
<dt><b>-f</b>, <b>--format</b> [kmgtKMGT]</dt> 
<dd>Set format to report: Kbits/Mbits/Gbits/Tbits</dd> 
<dt><b>-i</b>, <b>--interval</b> <i>n</i></dt> 
<dd>Pause <i>n</i> seconds between periodic throughput reports; default is 1, use 0 to disable.</dd> 
<dt><b>-I</b>, <b>--pidfile</b> <i>file</i></dt> 
<dd>Write a file with the process ID. This option is most useful when running as a daemon.</dd> 
<dt><b>-F</b>, <b>--file</b> <i>name</i></dt> 
<dd>Use a file as the source (on the sender) or sink (on the receiver) of data, rather than just generating random data or throwing it away. This feature is used for finding whether or not the storage subsystem is the bottleneck for file transfers. It does not turn iperf3 into a file transfer tool. The length, attributes, and in some cases contents of the received file may not match those of the original file. This option is unavailable when doing <b>--udp</b> tests.</dd> 
<dt><b>-A</b>, <b>--affinity</b> <i>n/n,m</i></dt> 
<dd>Set the CPU affinity, if possible (Linux, FreeBSD, and Windows only). On both the client and server you can set the local affinity by using the <i>n</i> form of this argument (where <i>n</i> is a CPU number). In addition, on the client side you can override the server's affinity for just that one test, using the <i>n,m</i> form of argument. Note that when using this feature, a process will only be bound to a single CPU (as opposed to a set containing potentially multiple CPUs).</dd> 
<dt><b>-B</b>, <b>--bind</b> <i>host</i>[<b>%</b><i>dev</i>]</dt> 
<dd>Bind to the specific interface associated with address <i>host</i>. If an optional interface is specified, it is treated as a shortcut for <b>--bind-dev </b><i>dev</i>. Note that a percent sign and interface device name are required for IPv6 link-local address literals, in order to set the link-local scope.</dd> 
<dt><b>--bind-dev</b> <i>dev</i></dt> 
<dd>Bind to the specified network interface. This option uses SO_BINDTODEVICE, and may require root permissions. (Available on Linux and possibly other systems.)</dd> 
<dt><b>-V</b>, <b>--verbose</b> </dt> 
<dd>Produce more detailed output.</dd> 
<dt><b>-J</b>, <b>--json</b> </dt> 
<dd>Output in JSON format instead of the default human-readable output.</dd> 
<dt><b>--json-stream</b> </dt> 
<dd>Output in line-delimited JSON format instead of the default human-readable output. This option overrides the <b>--json</b> option, if that option was also specified.</dd> 
<dt><b>--json-stream-full-output</b> </dt> 
<dd>Output in JSON format with JSON streams enabled. This flag only takes effect if the <b>--json-stream</b> option was also specified.</dd> 
<dt><b>--logfile</b> <i>file</i></dt> 
<dd>Send output to a log file.</dd> 
<dt><b>--forceflush</b> </dt> 
<dd>Force flushing output at every interval. Used to avoid buffering when sending output to pipe.</dd> 
<dt><b>--timestamps</b>[<b>=</b><i>format</i>]</dt> 
<dd>Prepend a timestamp at the start of each output line. By default, timestamps have the format emitted by <b>ctime</b>(<b>1</b>). Optionally, <b>=</b> followed by a format specification can be passed to customize the timestamps, see <b>strftime</b>(<b>3</b>). If this optional format is given, the <b>=</b> must immediately follow the <b>--timestamps</b> option with no whitespace intervening.</dd> 
<dt><b>--rcv-timeout</b> <i>#</i></dt> 
<dd>Set idle timeout for receiving data during active tests. The receiver will halt a test if no data is received from the sender for this number of ms (default to 120000 ms, or 2 minutes).</dd> 
<dt><b>--snd-timeout</b> <i>#</i></dt> 
<dd>Set timeout for unacknowledged TCP data (on both test and control connections) This option can be used to force a faster test timeout in case of a network partition during a test. The required parameter is specified in ms, and defaults to the system settings. This functionality depends on the TCP_USER_TIMEOUT socket option, and will not work on systems that do not support it.</dd> 
<dt><b>--use-pkcs1-padding</b></dt> 
<dd>This option is only meaningful when using iperf3's authentication features. Versions of iperf3 prior to 3.17 used PCKS1 padding in the RSA-encrypted credentials, which was vulnerable to a side-channel attack that could reveal a server's private key. Beginning with iperf-3.17, OAEP padding is used, however this is a breaking change that is not compatible with older iperf3 versions. Use this option to preserve the less secure, but more compatible, behavior.</dd> 
<dt><b>-m</b>, <b>--mptcp</b> </dt> 
<dd>Use the MPTCP variant for the current protocol. This only applies to TCP and enables MPTCP usage.</dd> 
<dt><b>-d</b>, <b>--debug</b> </dt> 
<dd>Emit debugging output. Primarily (perhaps exclusively) of use to developers.</dd> 
<dt><b>-v</b>, <b>--version</b> </dt> 
<dd>Show version information and quit.</dd> 
<dt><b>-h</b>, <b>--help</b> </dt> 
<dd>Show a help synopsis.  </dd>
</dl> <h2>SERVER SPECIFIC OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--server</b> </dt> 
<dd>Run in server mode.</dd> 
<dt><b>-D</b>, <b>--daemon</b> </dt> 
<dd>Run the server in background as a daemon.</dd> 
<dt><b>-1</b>, <b>--one-off</b></dt> 
<dd>Handle (at most) one client connection, then exit. If an idle time is set, the server will exit after that amount of time with no connection.</dd> 
<dt><b>--idle-timeout</b> <i>n</i></dt> 
<dd>Restart the server after <i>n</i> seconds in case it gets stuck. In one-off mode, this is the number of seconds the server will wait before exiting.</dd> 
<dt><b>--server-max-duration</b> </dt> 
<dd>The maximum time, in seconds, that an iperf client can run against the server. When the sum of the client's time and omit values exceeds the max duration set by the server or the client's time value is 0, the measurement is rejected.</dd> 
<dt><b>--server-bitrate-limit</b> <i>n</i>[KMGT][/<b>n</b>]</dt> 
<dd>Set a limit on the server side, which will cause a test to abort if the client specifies a test of more than <i>n</i> bits per second, or if the average data sent or received by the client (including all data streams) is greater than <i>n</i> bits per second. The default limit is 0, which implies no limit. The interval over which to average the data rate is 5 seconds by default, but can be specified by adding a <b>/</b> character and a number to the bitrate specifier.</dd> 
<dt><b>--rsa-private-key-path</b> <i>file</i></dt> 
<dd>Path to the RSA private key (not password-protected) used to decrypt authentication credentials from the client (if built with OpenSSL support).</dd> 
<dt><b>--authorized-users-path</b> <i>file</i></dt> 
<dd>Path to the configuration file containing authorized users credentials to run iperf tests (if built with OpenSSL support). The file is a comma separated list of usernames and password hashes; more information on the structure of the file can be found in the EXAMPLES section.</dd> 
<dt><b>--time-skew-threshold</b> <i>seconds</i></dt> 
<dd>Specify the allowable time skew threshold (in seconds) between the server and client during the authentication process.</dd>
</dl> <h2>CLIENT SPECIFIC OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--client</b> <i>host</i>[<b>%</b><i>dev</i>]</dt> 
<dd>Run in client mode, connecting to the specified server. By default, a test consists of sending data from the client to the server, unless the -R flag is specified. If an optional interface is specified, it is treated as a shortcut for <b>--bind-dev </b><i>dev</i>. Note that a percent sign and interface device name are required for IPv6 link-local address literals.</dd> 
<dt><b>--sctp</b></dt> 
<dd>Use SCTP for tests rather than TCP (FreeBSD and Linux). Note that TCP communication is still used for the control connection between client and server.</dd> 
<dt><b>-u</b>, <b>--udp</b></dt> 
<dd>Use UDP for tests rather than TCP. Note that TCP communication is still used for the control connection between client and server.</dd> 
<dt><b>--connect-timeout</b> <i>n</i></dt> 
<dd>Set timeout for establishing the initial control connection to the server, in milliseconds. The default behavior is the operating system's timeout for TCP connection establishment. Providing a shorter value may speed up detection of a down iperf3 server.</dd> 
<dt><b>-b</b>, <b>--bitrate</b> <i>n</i>[KMGT]</dt> 
<dd>Set target bitrate to <i>n</i> bits/sec (default 1 Mbit/sec for UDP, unlimited for TCP/SCTP). If there are multiple streams (-P flag), the throughput limit is applied separately to each stream. You can also add a '/' and a number to the bitrate specifier. This is called &quot;burst mode&quot;. It will perform the given number of sends without pausing, even if that temporarily exceeds the specified throughput limit. Setting the target bitrate to 0 will disable bitrate limits (particularly useful for UDP tests). This throughput limit is implemented internally inside iperf3, and is available on all platforms. Compare with the <b>--fq-rate</b> flag. This option replaces the <b>--bandwidth</b> flag, which is now deprecated but (at least for now) still accepted.</dd> 
<dt><b>--pacing-timer</b> <i>n</i>[KMGT]</dt> 
<dd>Set pacing timer interval in microseconds (default 1000 microseconds, or 1 ms). This controls iperf3's internal pacing timer for the -b/--bitrate option. The timer fires at the interval set by this parameter. Smaller values of the pacing timer parameter smooth out the traffic emitted by iperf3, but potentially at the cost of performance due to more frequent timer processing.</dd> 
<dt><b>--fq-rate</b> <i>n</i>[KMGT]</dt> 
<dd>Set a rate to be used with fair-queueing based socket-level pacing, in bits per second. This pacing (if specified) will be in addition to any pacing due to iperf3's internal throughput pacing (-b/--bitrate flag), and both can be specified for the same test. Only available on platforms supporting the <b>SO_MAX_PACING_RATE</b> socket option (currently only Linux). The default is no fair-queueing based pacing.</dd> 
<dt><b>--no-fq-socket-pacing</b></dt> 
<dd>This option is deprecated and will be removed. It is equivalent to specifying --fq-rate=0 .</dd> 
<dt><b>-t</b>, <b>--time</b> <i>n</i></dt> 
<dd>Set the test duration in seconds (default 10 secs). The -t , -n &quot;, and&quot; -k options are mutually exclusive.</dd> 
<dt><b>-n</b>, <b>--bytes</b> <i>n</i>[KMGT]</dt> 
<dd>Set the number of bytes to transmit. The -t , -n &quot;, and&quot; -k options are mutually exclusive.</dd> 
<dt><b>-k</b>, <b>--blockcount</b> <i>n</i>[KMGT]</dt> 
<dd>Set the number of blocks (packets) to transmit. The -t , -n &quot;, and&quot; -k options are mutually exclusive.</dd> 
<dt><b>-l</b>, <b>--length</b> <i>n</i>[KMGT]</dt> 
<dd>Set the length of the buffer to read or write. For TCP tests, the default value is 128KB. In the case of UDP, iperf3 tries to dynamically determine a reasonable sending size based on the path MTU; if that cannot be determined it uses 1460 bytes as a sending size. For SCTP tests, the default size is 64KB.</dd> 
<dt><b>--cport</b> <i>port</i></dt> 
<dd>Bind data streams to a specific TCP or UDP client port (for TCP and UDP only, default is to use an ephemeral port).</dd> 
<dt><b>-P</b>, <b>--parallel</b> <i>n</i></dt> 
<dd>Set the number of parallel client streams to run. Beginning with iperf-3.16, iperf3 will spawn off a separate thread for each test stream. Using multiple streams may result in higher throughput than a single stream, in cases where network throughput is CPU-limited.</dd> 
<dt><b>-R</b>, <b>--reverse</b></dt> 
<dd>Reverse the direction of a test, so that the server sends data to the client.</dd> 
<dt><b>--bidir</b></dt> 
<dd>Test in both directions (normal and reverse), with both the client and server sending and receiving data simultaneously</dd> 
<dt><b>-w</b>, <b>--window</b> <i>n</i>[KMGT]</dt> 
<dd>Set t he socket buffer size / window size. This value gets sent to the server and used on that side too; on both sides this option sets both the sending and receiving socket buffer sizes. This option can be used to set (indirectly) the maximum TCP window size. Note that on Linux systems, the effective maximum window size is approximately double what is specified by this option. This behavior is not a bug in iperf3 but a feature of the Linux kernel, as documented by <b>tcp</b>(<b>7</b>) and <b>socket</b>(<b>7</b>)).</dd> 
<dt><b>-M</b>, <b>--set-mss</b> <i>n</i></dt> 
<dd>Set the TCP/SCTP maximum segment size (MTU - 40 bytes).</dd> 
<dt><b>-N</b>, <b>--no-delay</b> </dt> 
<dd>Set the TCP/SCTP no delay option, disabling Nagle's Algorithm.</dd> 
<dt><b>-4</b>, <b>--version4</b> </dt> 
<dd>Force the use of IPv4.</dd> 
<dt><b>-6</b>, <b>--version6</b> </dt> 
<dd>Force the use of IPv6.</dd> 
<dt><b>-S</b>, <b>--tos</b> <i>n</i></dt> 
<dd>Set the IP type of service bits. The usual prefixes for octal and hex can be used, i.e. 52, 064 and 0x34 all specify the same value.</dd> 
<dt><b>--dscp </b><i>dscp</i></dt> 
<dd>Set the IP DSCP bits. Both numeric and symbolic values are accepted. Numeric values can be specified in decimal, octal and hex (see <b>--tos</b> above).</dd> 
<dt><b>-L</b>, <b>--flowlabel</b> <i>n</i></dt> 
<dd>Set the IPv6 flow label (currently only supported on Linux).</dd> 
<dt><b>-X</b>, <b>--xbind</b> <i>name</i></dt> 
<dd>Bind SCTP associations to a specific subset of links using <a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a>(3). The <b>--B</b> flag will be ignored if this flag is specified. Normally SCTP will include the protocol addresses of all active links on the local host when setting up an association. Specifying at least one <b>--X</b> name will disable this behaviour. This flag must be specified for each link to be included in the association, and is supported for both iperf servers and clients (the latter are supported by passing the first <b>--X</b> argument to <a href="/docs/linux/man/2-bind/">bind</a>(2)). Hostnames are accepted as arguments and are resolved using <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3). If the <b>--4</b> or <b>--6</b> flags are also specified, names which do not resolve to addresses within the specified protocol family will be ignored.</dd> 
<dt><b>--nstreams</b> <i>n</i></dt> 
<dd>Set number of SCTP streams.</dd> 
<dt><b>-Z</b>, <b>--zerocopy</b> </dt> 
<dd>Use a &quot;zero copy&quot; method of sending data, such as <a href="/docs/linux/man/2-sendfile/">sendfile</a>(2), instead of the usual <a href="/docs/linux/man/2-write/">write</a>(2).</dd> 
<dt><b>--skip-rx-copy</b></dt> 
<dd>Ignored received packet data, using the MSG_TRUNC flag to the <a href="/docs/linux/man/2-recv/">recv</a>(2) system call.</dd> 
<dt><b>-O</b>, <b>--omit</b> <i>n</i></dt> 
<dd>Perform pre-test for <i>n</i> seconds and omit the pre-test statistics, to skip past the TCP slow-start period.</dd> 
<dt><b>-T</b>, <b>--title</b> <i>str</i></dt> 
<dd>Prefix every output line with the string <i>str</i>.</dd> 
<dt><b>--extra-data</b> <i>str</i></dt> 
<dd>Specify an extra data string field to be included in JSON output.</dd> 
<dt><b>-C</b>, <b>--congestion</b> <i>algo</i></dt> 
<dd>Set the congestion control algorithm (Linux and FreeBSD only). An older <b>--linux-congestion</b> synonym for this flag is accepted but is deprecated.</dd> 
<dt><b>--get-server-output</b></dt> 
<dd>Get the output from the server. The output format is determined by the server (in particular, if the server was invoked with the <b>--json</b> flag, the output will be in JSON format, otherwise it will be in human-readable format). If the client is run with <b>--json</b>, the server output is included in a JSON object; otherwise it is appended at the bottom of the human-readable output. Note that the server output is available only if the test completes, not if it is interrupted.</dd> 
<dt><b>--udp-counters-64bit</b></dt> 
<dd>Use 64-bit counters in UDP test packets. The use of this option can help prevent counter overflows during long or high-bitrate UDP tests. Both client and server need to be running at least version 3.1 for this option to work. It may become the default behavior at some point in the future.</dd> 
<dt><b>--repeating-payload</b></dt> 
<dd>Use repeating pattern in payload, instead of random bytes. The same payload is used in iperf2 (ASCII '0..9' repeating). It might help to test and reveal problems in networking gear with hardware compression (including some WiFi access points), where iperf2 and iperf3 perform differently, just based on payload entropy.</dd> 
<dt><b>--dont-fragment</b></dt> 
<dd>Set the IPv4 Don't Fragment (DF) bit on outgoing packets. Only applicable to tests doing UDP over IPv4.</dd> 
<dt><b>--username</b> <i>username</i></dt> 
<dd>Specify username to use for authentication to the iperf server (if built with OpenSSL support). The password will be prompted for interactively when the test is run. Note the password can also be specified via the IPERF3_PASSWORD environment variable. If this variable is present, the password prompt will be skipped.</dd> 
<dt><b>--rsa-public-key-path</b> <i>file</i></dt> 
<dd>Set path to the RSA public key used to encrypt authentication credentials (if built with OpenSSL support).  </dd>
</dl> <h2>EXAMPLES</h2> <h3>Authentication - RSA Keypair</h3>
<p>The authentication feature of iperf3 requires an RSA public keypair. The public key is used to encrypt the authentication token containing the user credentials, while the private key is used to decrypt the authentication token. The private key must be in PEM format and additionally must not have a password set. The public key must be in PEM format and use SubjectPrefixKeyInfo encoding. An example of a set of UNIX/Linux commands using OpenSSL to generate a correctly-formed keypair follows:</p>
<dl> 
 
<dd><b>&gt; openssl genrsa -des3 -out private.pem 2048</b> <p><b>&gt; openssl rsa -in private.pem -outform PEM -pubout -out public.pem</b></p> <p><b>&gt; openssl rsa -in private.pem -out private_not_protected.pem \ </b></p> <p><b> -outform PEM</b></p> </dd>
</dl>
<p>After these commands, the public key will be contained in the file public.pem and the private key will be contained in the file private_not_protected.pem.</p> <h3>Authentication - Authorized users configuration file</h3>
<p>A simple plaintext file must be provided to the iperf3 server in order to specify the authorized user credentials. The file is a simple list of comma-separated pairs of a username and a corresponding password hash. The password hash is a SHA256 hash of the string &quot;{$user}$password&quot;. The file can also contain commented lines (starting with the <b>#</b> character). An example of commands to generate the password hash on a UNIX/Linux system is given below:</p>
<dl> 
 
<dd><b>&gt; S_USER=mario S_PASSWD=rossi</b> <p><b>&gt; echo -n &quot;{$S_USER}$S_PASSWD&quot; | sha256sum | awk '{ print $1 }'</b></p> </dd>
</dl>
<p>An example of a password file (with an entry corresponding to the above username and password) is given below:</p>
<dl> 
 
<dd><b>&gt; cat credentials.csv</b> <br/> <p><b># file format: username,sha256</b></p> <p><b>mario,bf7a49a846d44b454a5d11e7acfaf13d138bbe0b7483aa3e050879700572709b</b></p> </dd>
</dl> <h2>AUTHORS</h2>
<p>A list of the contributors to iperf3 can be found within the documentation located at <b>https://software.es.net/iperf/dev.html#authors</b>.</p>
 <h2>SEE ALSO</h2>
<p>libiperf(3), https://software.es.net/iperf</p>
