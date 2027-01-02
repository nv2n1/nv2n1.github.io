---
title: "turnutils_natdiscovery(1)"
name: "turnutils_natdiscovery"
section: "1"
letter: "t"
url: "/docs/linux/man/1-turnutils_natdiscovery/"
description: "turnutils_natdiscovery"
---

<h2>GENERAL INFORMATION</h2>
<p>A set of turnutils_* programs provides some utility functionality to be used for testing and for setting up the TURN server.</p>
<dl> 
<dt><b>1.</b></dt> 
<dd>turnutils_uclient: emulates multiple UDP,TCP,TLS or DTLS clients. (this program is provided for the testing purposes only !) The compiled binary image of this program is located in bin/ sub-directory.</dd> 
<dt><b>2.</b></dt> 
<dd>turnutils_peer: a simple stateless UDP-only &quot;echo&quot; server, to be used as the final server in relay pattern (&quot;peer&quot;). For every incoming UDP packet, it simply echoes it back. (this program is provided for the testing purposes only !) When the test clients are communicating in the client-to-client manner (when the &quot;turnutils_uclient&quot; program is used with &quot;-y&quot; option) then the turnutils_peer is not needed.</dd>
</dl>
<p>The compiled binary image of this program is located in bin/ subdirectory.</p>
<dl> 
<dt><b>3.</b></dt> 
<dd>turnutils_stunclient: a simple STUN client example. The compiled binary image of this program is located in bin/ subdirectory.</dd> 
<dt><b>4.</b></dt> 
<dd>turnutils_rfc5769check: a utility that checks the correctness of the STUN/TURN protocol implementation. This utility is used only for the compilation check procedure, it is not copied to the installation destination.</dd>
</dl>
<p>In the &quot;examples/scripts&quot; subdirectory, you will find the examples of command lines to be used to run the programs. The scripts are meant to be run from examples/ subdirectory, for example:</p>
<p>$ cd examples</p>
<p>$ ./scripts/secure_relay.sh</p>
<dl> 
<dt><b>5.</b></dt> 
<dd>turnutils_natdiscovery: a utility that provides NAT behavior discovery according RFC5780. This utility discovers the actual NAT Mapping and Filtering behavior, etc. Be aware that on TURN server side two different listening IP addresses should be configured to be able to work properly!</dd> 
<dt><b>6.</b></dt> 
<dd>turnutils_oauth: a utility that provides OAuth access_token <b>generation</b>(AEAD encryption), validation and decryption. This utility inputs all the keys and lifetimes and any related information that needed for creation and validationi of an access_token. It outputs a JSON with all OAuth PoP parameters that need to pass to the client. Output is generated accoriding RFC7635 Appendix B, Figure 8.</dd>
</dl>
<p>For more details, and for the access_token structure, read rfc7635, and see script in examples/scripts/oauth.sh.</p> <h2>=====================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnutils_uclient - this client emulation application is supplied for the test purposes only.</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnutils_uclient [-tTSvsyhcxg] [options] &lt;TURN-Server-IP-address&gt;
</pre><h3>DESCRIPTION</h3>
<p>It was designed to simulate multiple clients. It uses asynch IO API in libevent to handle multiple clients. A client connects to the relay, negotiates the session, and sends multiple (configured number) messages to the server (relay), expecting the same number of replies. The length of the messages is configurable. The message is an arbitrary octet stream. The number of the messages to send is configurable.</p>
<p>Flags:</p>
<dl> 
<dt><b><b>-t</b></b></dt> 
<dd>Use TCP for communications between client and TURN server (default is UDP).</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>Use SCTP for communications between client and TURN server (default is UDP).</dd> 
<dt><b><b>-T</b></b></dt> 
<dd>Use TCP for the relay transport (default - UDP). Implies options -t, -y, -c, and ignores flags and options -s, -e, -r and -g. Can be used together</dd>
</dl><p><br/>
with -b.</p> <dl> 
<dt><b><b>-P</b></b></dt> 
<dd>Passive TCP (RFC6062 with active peer). Implies -T.</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Secure SSL connection: SSL/TLS for TCP, DTLS for UDP, TLS/SCTP for SCTP.</dd> 
<dt><b><b>-U</b></b></dt> 
<dd>Secure unencrypted connection (suite eNULL): SSL/TLS for TCP, DTLS for UDP.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose.</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Use &quot;Send&quot; method in TURN; by default, it uses TURN Channels.</dd> 
<dt><b><b>-y</b></b></dt> 
<dd>Use client-to-client connections: RTP/RTCP pair of channels to another RTP/RTCP pair of channels.</dd>
</dl><p>with this option the turnutils_peer application is not used, as the allocated relay endpoints are talking to each other.</p> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Hang on indefinitely after the last sent packet.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Do not create rtcp connections.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Request IPv6 relay address (RFC6156).</dd> 
<dt><b><b>-X</b></b></dt> 
<dd>IPv4 relay address explicitly requested.</dd> 
<dt><b><b>-g</b></b></dt> 
<dd>Set DONT_FRAGMENT parameter in TURN requests.</dd> 
<dt><b><b>-D</b></b></dt> 
<dd>Do mandatory channel padding even for UDP (like pjnath).</dd> 
<dt><b><b>-N</b></b></dt> 
<dd>do negative tests (some limited cases only).</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>do negative protocol tests.</dd> 
<dt><b><b>-O</b></b></dt> 
<dd>DOS attack mode.</dd> 
<dt><b><b>-M</b></b></dt> 
<dd>Use TURN ICE Mobility.</dd> 
<dt><b><b>-I</b></b></dt> 
<dd>Do not set permissions on TURN relay endpoints (for testing the non-standard server relay functionality).</dd>
</dl>  <dl> 
<dt><b><b>-G</b></b></dt> 
<dd>Generate extra requests (create permissions, channel bind).</dd> 
<dt><b><b>-B</b></b></dt> 
<dd>Random disconnect after a few initial packets.</dd> 
<dt><b><b>-Z</b></b></dt> 
<dd>Dual allocation (SSODA). Implies -c option.</dd> 
<dt><b><b>-J</b></b></dt> 
<dd>Use oAuth with default test keys kid='north', 'union' or 'oldempire'.</dd> 
<dt><b><b>-Y</b></b></dt> 
<dd>Load-generator mode: packet floods data through a single TURN allocation as fast as possible,</dd>
</dl><p>alloc creates allocations as fast as possible, and invalid sends small invalid packets to the TURN listener as fast as possible. Load-generator modes imply -c and do not support -y.</p> <dl> 
<dt><b><b>--no-even-port</b></b></dt> 
<dd>Never attach an EVEN-PORT attribute to ALLOCATE requests. The default clnet_allocate path picks 0 or -1 randomly even under -c,</dd>
</dl><p>which the turnserver --multiplex-peer mode strictly rejects with error 400. Use --no-even-port for clean alloc-flood runs and any other testing against --multiplex-peer.</p> <dl> 
<dt><b><b>--listener-threads</b> &lt;N&gt;</b></dt> 
<dd>Number of receive (listener) threads on the loadgen (also available as -K N). Default auto: 0 for -m &lt; 4, bumped to 1</dd>
</dl><p>when -m &gt;= 4. 0 keeps the legacy single-event-base behaviour. Each listener owns its own libevent base; sessions are sharded round-robin. Max 4.</p> <dl> 
<dt><b><b>--sender-threads</b> &lt;N&gt;</b></dt> 
<dd>Number of send (timer-driven) threads on the loadgen. Default auto: 0 for -m &lt; 4, bumped to 2 when -m &gt;= 4. 0 keeps the</dd>
</dl><p>legacy single-threaded send (main thread's timer_handler iterates all sessions). Each sender owns its own libevent base and a session shard; per-tick sends coalesce into one UDP-GSO sendmsg (or one sendmmsg when GSO is unavailable). Max 4.</p>
<p>Options with required values:</p><dl> 
<dt><b><b>-l</b></b></dt> 
<dd>Message length (Default: 100 Bytes).</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Certificate file (for secure connections only, optional).</dd> 
<dt><b><b>-k</b></b></dt> 
<dd>Private key file (for secure connections only).</dd> 
<dt><b><b>-E</b></b></dt> 
<dd>CA file for server certificate verification, if the server certificate to be verified.</dd>
</dl>  <dl> 
<dt><b><b>-p</b></b></dt> 
<dd>TURN Server port (Defaults: 3478 unsecure, 5349 secure).</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>Number of messages to send (Default: 5). In load-generator mode, -n is the number of operations per client.</dd>
</dl><p>If omitted there, the client runs until interrupted.</p> <dl> 
<dt><b><b>-d</b></b></dt> 
<dd>Local interface device (optional, Linux only).</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Local IP address (optional).</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>Number of clients (Default: 1, 2 or 4, depending on options).</dd> 
<dt><b><b>-e</b></b></dt> 
<dd>Peer address.</dd> 
<dt><b><b>-r</b></b></dt> 
<dd>Peer port (Default: 3480).</dd> 
<dt><b><b>-z</b></b></dt> 
<dd>Per-session packet interval in milliseconds (Default: 20). In packet and invalid load-generator modes the default is 0 ms.</dd>
</dl>  <dl> 
<dt><b><b>-u</b></b></dt> 
<dd>STUN/TURN user name.</dd> 
<dt><b><b>-w</b></b></dt> 
<dd>STUN/TURN user password.</dd> 
<dt><b><b>-W</b></b></dt> 
<dd>TURN REST API secret. The &quot;plain text&quot; secret e.g. &quot;north&quot; that is stored in the value column of the turn_secret</dd>
</dl><p>table in the database if dynamic, or the static-auth-secret value set in the configuration file if using static.</p> <dl> 
<dt><b><b>-C</b></b></dt> 
<dd>This is the timestamp/username separator symbol (character) in TURN REST API. The default value is :.</dd>
</dl>  <dl> 
<dt><b><b>-F</b></b></dt> 
<dd>Cipher suite for TLS/DTLS. Default value is DEFAULT.</dd> 
<dt><b><b>-o</b></b></dt> 
<dd>the ORIGIN STUN attribute value.</dd> 
<dt><b><b>-a</b></b></dt> 
<dd>Bandwidth for the bandwidth request in ALLOCATE. The default value is zero.</dd>
</dl>
<p>Notes for load-generator mode:</p>
<ul> <li>packet mode still performs the normal TURN allocation/setup and then starts sending immediately with no pacing.</li> <li>alloc mode does not require -e; it repeatedly establishes new allocations and closes them again.</li> <li>alloc mode does not require -e; it repeatedly establishes new allocations, uses a unique client local port for each one, attaches each one to a unique synthetic peer ip:port, and closes them again.</li> <li>invalid mode does not require -e; by default it uses 16-byte payloads unless -l is specified.</li>
</ul>
<p>See the examples in the &quot;examples/scripts&quot; directory.</p> <h2>======================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnutils_peer - a simple UDP-only echo backend server.</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnutils_peer [-v] [options]
</pre><h3>DESCRIPTION</h3>
<p>This application is used for the test purposes only, as a peer for the turnutils_uclient application.</p>
<p>Options with required values:</p>
<dl> 
<dt><b><b>-p</b></b></dt> 
<dd>Listening UDP port (Default: 3480).</dd> 
<dt><b><b>-d</b></b></dt> 
<dd>Listening interface device (optional)</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Listening address of turnutils_peer server. Multiple listening addresses can be used, IPv4 and IPv6. If no listener address(es) defined, then it listens on all IPv4 and IPv6 addresses.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose</dd>
</dl> <h2>========================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnutils_stunclient - a basic STUN client.</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnutils_stunclient [options] &lt;STUN-Server-IP-address&gt;
</pre><h3>DESCRIPTION</h3>
<p>It sends a &quot;new&quot; STUN RFC 5389 request (over UDP) and shows the reply information.</p>
<p>Options with required values:</p>
<dl> 
<dt><b><b>-p</b></b></dt> 
<dd>STUN server port (Default: 3478).</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Local address to use (optional).</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>Force RFC 5780 processing.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Continuously send STUN binding requests and report round-trip latency until interrupted.</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Interval between continuous requests in milliseconds (Default: 1000).</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>Response timeout in milliseconds (Default: 3000).</dd>
</dl>
<p>The turnutils_stunclient program checks the results of the first request, and if it finds that the STUN server supports RFC 5780 (the binding response reveals that) then the turnutils_stunclient makes a couple more requests with different parameters, to demonstrate the NAT discovery capabilities.</p>
<p>Continuous mode reports every response or timeout and prints packet loss and minimum/average/maximum round-trip latency when interrupted with Ctrl-C.</p>
<p>This utility does not support the &quot;old&quot; &quot;classic&quot; STUN protocol (RFC 3489).</p> <h2>=====================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnutils_rfc5769check - a utility that tests the correctness of STUN protocol implementation.</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnutils_rfc5769check
</pre><h3>DESCRIPTION</h3>
<p><i>turnutils_rfc5769check</i> tests the correctness of STUN protocol implementation against the test vectors predefined in RFC 5769 and prints the results of the tests on the screen. This utility is used only for the compilation check procedure, it is not copied to the installation destination.</p>
<p>Usage:</p>
<p>$ turnutils_rfc5769check</p> <h2>=====================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnutils_natdiscovery - a utility that discovers NAT mapping and filtering</b> <b></b><b>behavior according RFC5780.</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnutils_natdiscovery [options] &lt;STUN-Server-FQDN-or-IP-address&gt;
</pre><h3>DESCRIPTION</h3>
<p><i>turnutils_natdiscovery</i> discovers the NAT Mapping and Filtering behavior, to determine if that NAT is currently using Endpoint-Independent, Address-Dependent, or Address and Port-Dependent Mapping and/or to determine if that NAT is currently using Endpoint-Independent, Address-Dependent, or Address and Port-Dependent Filtering.</p>
<p>Use either -m, -f, -c, -H flag to discover NAT behavior.</p>
<p>Flags:</p>
<dl> 
<dt><b><b>-m</b></b></dt> 
<dd>NAT mapping behavior discovery</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>NAT filtering behavior discovery</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>NAT mapping lifetime behavior discovery Requires a timer (-T)</dd>
</dl>
 <dl> 
<dt><b><b>-c</b></b></dt> 
<dd>NAT collision behavior discovery</dd> 
<dt><b><b>-H</b></b></dt> 
<dd>NAT hairpinning behavior discovery</dd> 
<dt><b><b>-P</b></b></dt> 
<dd>Add 1500 byte Padding to the behavior discovery Applicable with all except NAT mapping Lifetime discovery</dd>
</dl> 
<p>Options with required values:</p><dl> 
<dt><b><b>-p</b></b></dt> 
<dd>STUN server port (Default: 3478)</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Local address to use (optional)</dd> 
<dt><b><b>-l</b></b></dt> 
<dd>Local port to use (use with -L)</dd> 
<dt><b><b>-A</b></b></dt> 
<dd>Secondary Local address (optional) Required for collision discovery</dd>
</dl>  <dl> 
<dt><b><b>-T</b></b></dt> 
<dd>Mapping lifetime timer (sec) Used by mapping lifetime behavior discovery</dd>
</dl> 
<p>Usage:</p><p>$ turnutils_natdiscovery -m -f stun.example.com</p> <h2>=====================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnutils_oauth - a utility that helps OAuth access_token generation/encryption and validation/decyption</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnutils_oauth [options]
</pre><h3>DESCRIPTION</h3>
<p><i>turnutils_oauth</i> utility provides help in OAuth access_token encryption and/or decryption with AEAD (Atuthenticated Encryption with Associated Data). It helps for an Auth Server in access_token creation, and also for debugging purposes it helps the access_token validation and decryption. This utility inputs all the keys and lifetimes and any related information that are needed for encryption or decryption of an access_token. It outputs a JSON with all OAuth PoP parameters that need to pass to the client. Output is generated accoriding RFC7635 Appendix B, Figure 8. This utility could help to build an Auth Server service, but be awere that this utility does not generate &quot;session key&quot; / &quot;mac_key&quot; and not verifies lifetime of &quot;session key&quot; / &quot;mac_key&quot; or &quot;Auth key&quot;. For more details, and for the access_token structure, read rfc7635, and see the example in examples/scripts/oauth.sh.</p>
<p>Use either -e and/or -d flag to encrypt or decrypt access_token.</p>
<p>Flags:</p>
<dl> 
<dt><b><b>-h</b>, --help</b></dt> 
<dd>usage</dd> 
<dt><b><b>-v</b>, --verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b><b>-e</b>, --encrypt</b></dt> 
<dd>encrypt token</dd> 
<dt><b><b>-d</b>, --decrypt</b></dt> 
<dd>decrypt validate token</dd>
</dl>
<p>Options with required values:</p>
<dl> 
<dt><b><b>-i</b>, --server-name</b></dt> 
<dd>server name (max. 255 char)</dd> 
<dt><b><b>-j</b>, --auth-key-id</b></dt> 
<dd>Auth key id (max. 32 char)</dd> 
<dt><b><b>-k</b>, --auth-key</b></dt> 
<dd>base64 encoded Auth key</dd> 
<dt><b><b>-l</b></b></dt> 
<dd>--auth-key-timestamp Auth key timestamp (sec since epoch)</dd> 
<dt><b><b>-m</b>, --auth-key-lifetime</b></dt> 
<dd>Auth key lifetime in sec</dd> 
<dt><b><b>-n</b>, --auth-key-as-rs-alg</b></dt> 
<dd>Authorization Server(AS) - Resource Server(RS) encryption algorithm</dd> 
<dt><b><b>-o</b>, --token-nonce</b></dt> 
<dd>base64 encoded nonce base64(12 octet) = 16 char</dd> 
<dt><b><b>-p</b>, --token-mac-key</b></dt> 
<dd>base64 encoded MAC key base64(32 octet) = 44 char</dd> 
<dt><b><b>-q</b>, --token-timestamp</b></dt> 
<dd>timestamp in format 64 bit unsigned (Native format - Unix), so 48 bit for secs since epoch UTC + 16 bit for 1/64000 fractions of a second.</dd>
</dl><p><br/>
e.g.: the actual unixtimestamp 16 bit left shifted. (Default: actual gmtime)</p><dl> 
<dt><b><b>-r</b>, --token-lifetime</b></dt> 
<dd>lifetime in sec (Default: 3600)</dd> 
<dt><b><b>-t</b>, --token</b></dt> 
<dd>base64 encoded encrypted token for validation and decryption</dd> 
<dt><b><b>-u</b>, --hmac-alg</b></dt> 
<dd>stun client hmac algorithm</dd>
</dl>
<p>Usage:</p>
<p>$ turnutils_natdiscovery</p>  <h2>DOCS</h2>
<p>After installation, run the command:</p>
<p>$ man turnutils</p>
<p>or in the project root directory:</p>
<p>$ man -M man turnutils</p>
<p>to see the man page.</p>  <h2>FILES</h2>
<p>/etc/turnserver.conf</p>
<p>/var/db/turndb</p>
<p>/usr/local/var/db/turndb</p>
<p>/var/lib/turn/turndb</p>
<p>/usr/local/etc/turnserver.conf</p>  <h2>DIRECTORIES</h2>
<p>/usr/local/share/turnserver</p>
<p>/usr/local/share/doc/turnserver</p>
<p>/usr/local/share/examples/turnserver</p>  <h2>STANDARDS</h2>
<p>new STUN RFC 5389</p> <h2>TURN RFC 5766</h2>
<p>TURN-TCP extension RFC 6062</p>
<p>TURN IPv6 extension RFC 6156</p>
<p>STUN/TURN test vectors RFC 5769</p>
<p>STUN NAT behavior discovery RFC 5780</p>  <h2>SEE ALSO</h2>
<p>turnserver, turnadmin</p>
 <h2>======================================</h2> <h3>WEB RESOURCES</h3>
<p>project page:</p>
<p>https://github.com/coturn/coturn/</p>
<p>Wiki page:</p>
<p>https://github.com/coturn/coturn/wiki</p>
<p>forum:</p>
<p>https://groups.google.com/forum/?fromgroups=#!forum/turn-server-project-rfc5766-turn-server/</p>
 <h2>======================================</h2> <h3>AUTHORS</h3>
<p>See the AUTHORS.md file in the coturn source distribution.</p>
