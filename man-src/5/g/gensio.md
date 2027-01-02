---
title: "gensio(5)"
name: "gensio"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gensio/"
description: "gensio – How to specify a gensio"
---

<p>gensio – How to specify a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;type&gt;[(options)][,gensio|terminaloptions]</code></pre><h2>DESCRIPTION</h2>
<p><b>gensio</b> stands for GENeral Stream Input Output. It provides an abstraction for all kinds of stream I/O, and even makes some packet I/O look like stream I/O (like UDP). In particular, gensio makes it easy to create encrypted and authenticated connections.</p>
<p>The <b>gensio</b> library specifies a connection (gensio) using a string format. This consists of a gensio type, optional options in parenthesis. For a terminal gensio (one that is at the bottom of the stack), it may take more options separated by a comma. For filter gensios (ones not on the bottom of the stack) another gensio must be specified after the comma. For instance:</p>
<dl> 
 
<dd>serialdev,/dev/ttyS0</dd>
</dl>
<p>specifies a serial port gensio. Or:</p>
<dl> 
 
<dd>tcp(readbuf=100),localhost,4000</dd>
</dl>
<p>specifies a TCP connection with a 100 byte read buffer, to connect to port 4000 on localhost. Or:</p>
<dl> 
 
<dd>telnet,tcp,localhost,4000</dd>
</dl>
<p>specifies a telnet filter on top of a TCP connection.</p>
<p>When specifying a gensio, you can add quotes (single or double) to remove the special meaning for some characters, so you can have commas in options and such. They may also be escaped with a &quot;\&quot;. For instance, if you are specifying a laddr in an sctp address, you need to do this. The following address:</p>
<dl> 
 
<dd>sctp(laddr=localhost,4001),localhost,3023</dd>
</dl>
<p>will result in a failure because the option splitting code will split at the commas. Instead, do:</p>
<dl> 
 
<dd>sctp(laddr=&quot;localhost,4001&quot;),localhost,3023</dd>
</dl>
<p>and it will work.</p>
<p>Accepter gensios, gensios used for accepting connections, as opposed to connecting gensios, are specified in the same way. Each individual type can vary, and some gensios are only connecting gensios. The options can vary from the accepter and connecting gensios of the same type. For instance, an accepting TCP gensio does not have to have a hostname, but a connecting one does.</p>
<p>When an accepter gensio receives a connection, it will create an accepted gensio. This works mostly like a connecting gensio, except some functions may be limited. You may not be able to close and then open an accepted gensio.</p>
<p>The gensio library has a concept of client and server. The accepted gensios are generally considered servers. Connecting gensios are generally considered clients. Some gensios may allow this to be overridden.</p>
<p>A gensio may be reliable or not. A reliable gensio will reliably deliver all data in sequence, like TCP. An gensio that is not reliable may drop data or deliver data out of sequence, like UDP. This can be queried with <b>gensio_is_reliable().</b></p>
<p>A gensio may be packet or not. A packet gensio will exactly match up writes and reads. So if you write 15 bytes into one side, a 15 byte read for that data will appear on the other side. A gensio that is not packet will not respect write boundaries, that 15 byte write may result in multiple reads or it may be combined with another write into more than 15 bytes. Packet I/O requires careful use to make it work correctly. If the gensio doesn't have room for another packet, a write will succeed but write 0 bytes. Otherwise if you write larger than a packet size, it will only take the number of bytes that can fit into a packet, so it will truncate. This is useful if you want to stream over a packet interface, but if you really want packets you have to make sure all the sizes are set properly. Particularly, you must set the max read and write size to the same value. You should check on writes that it wrote all the data. You can do partial read handling, if you like, but you will only get the rest of the packet on the second and following read.</p>
<p>A gensio may be message oriented. This implementation is stolen from SCTP (even though it's not really supported on Linux at the moment). It basically means you can explicitly mark message boundaries when sending data, and that explicit mark will be set on the read side. You do this by adding an &quot;eom&quot; auxdata on the write; the end of that write it assumed to be the end of a message. If the write does not accept all the data, the &quot;eom&quot; is ignored, you must write the remaining data again with &quot;eom&quot; set. You may also do partial write of messages and set &quot;eom&quot; at the end. On the receive side, &quot;eom&quot; will be set when the end of a message is delivered. The data delivered in the receive callback will be only the data for that message. If the user does not accept all the data, the data left in the message is again presented to the user with &quot;eom&quot; set.</p>
<p>The options vary greatly between the different gensios. Each gensio type will be covered in a separate section. Also note that gensio types can be dynamically added by the user, so there may be gensios available that are not described here.</p>
<p>Unless otherwise noted, every gensio takes a:</p>

<dl> 
<dt><b>readbuf=&lt;n&gt;</b></dt> 
<dd>option to specify the read buffer size.</dd>
</dl> <h2>DEFAULTS</h2>
<p>Every option to a gensio (including the serialdev and ipmisol options), unless othersize stated, is available as a default for the gensios. You can use gensio_set_default() to set the default value used by all gensios allocated after that point. If you leave the class NULL, it will set the base default, which will affect all gensios unless they have an override. If you set the class, it will only affect gensios with that class name.</p>
<p>Be very careful with some defaults. Setting &quot;mode&quot; default, for instance, could really screw things up.</p>
<p>For string defaults, setting the default value to NULL causes the gensio to use it's backup default.</p> <h2>Streams and Channels</h2>
<p>Some gensios support the concept of a stream and/or a channel.</p>
<p>A stream is delivered as part of the normal data stream of a gensio. The &quot;default&quot; stream will be treated normally. All other streams will have &quot;stream=&lt;x&gt;&quot; given in the auxdata to specify which stream to write on or which stream was read from. Streams cannot be individually flow controlled.</p>
<p>A channel is a flow of data like a stream, but it can be individually flow controlled. It appears as a new gensio in the <i>GENSIO_EVENT_NEW_CHANNEL</i> callback. You can create a channel with <b>gensio_alloc_channel()</b> and then open it with <b>gensio_open().</b> Once open, a channel works like a normal gensio. If you close the main channel for a gensio, the other channels will stay open; the resources for the main channel will still be kept around until all channels are closed.</p>
<p>See the indvidual gensio description for more information on streams and channels.</p> <h2>PUBLIC KEY CRYPTOGRAPHY</h2>
<p>The ssl and certauth gensios use public key cryptography. This section gives a little overview of how that works. You can safely skip this section if you already understand these concepts.</p>
<p>Public key cryptography is used to authenticate and encrypt information at the beginning of a session. It is a fairly expensive operation and is not generally used to encrypt information after the beginning.</p>
<p>In public key cryptography, you have three basic things: A private key, a certificate (or public key), and a certificate authority (CA).</p>
<p>The private key is just that: private. You don't even send your private key to a certificate authority for signing of your certificate. Keep it private, non-readable by everyone else. Protect it, if it becomes known your certificate becomes useless to you, anyone can impersonate you.</p>
<p>The certificate is the public key, and is mathematically associated with a single private key. It's just that, public, anyone can use it to test that you have the private key by asking you to sign some data. The data in the certificate (like the Common Name) is part of the certificate. If that data is modified, the certificate validation will fail.</p>
<p>The CA is generally a trusted third-party that validates you and signs your certificate (generally for a fee). CAs issue their own public certificates that are well-known and generally available on your system. The CA certificates are used to prove that your certificate is valid.</p> <h3>SIGNING</h3>
<p>The process if signing has been mentioned already, but not described. Basically, you use your private key to generate a value over some given data that proves you have the private key. The certificate is ised to mathematically verify the signature.</p>
<p>Two things are normally done with this:</p>
<p>In a public key exchange, the entity wishing to be authorized sends a certificate. The authorizing entity will look through it's CA for a certificate that has signed the sent certificate. If the authorizing entity finds a certificate that can be used to validate the sent certificate, the sent certificate is valid.</p>
<p>After that, the authorizing entity sends some generally random data to the other entity. The other entity will take that data, perhaps some other important data that it want to make sure is not modified in the transfer, and signs that data. It sends the signature back to the authorizing entity. The authorizing entity can then use the data and the signature to validate that the sending entity has the private key associated with the certificate.</p>
<p>This is basically how https works. Note it is the <b>web client</b> that authenticates the <b>web server,</b> not the other way around. This proves that you are connecting to the entity you say you are connecting to. The authentication of a web client to the web server is generally done via a different mechanism (though SSL/TLS used by the ssl gensio has a way to do it, it is not generally used for that purpose).</p>
<p>In the web server scenario, data in the certificate (specifically the Common Name and Subject Alternate Name) must match the name of the web page to which you are connecting. The ssl and certauth gensios do not do this authentication, that is up to the user if it is necessary.</p> <h3>ENCRYPTING</h3>
<p>The certificate can be used to encrypt data that can only be decrypted with the private key. When establishing an encrypted connection, this is generally used to transfer a symmetric cryptography key from one entity to another (the authorizing entity to the requesting entity in the case above). You could encrypt all the data with the public key, but that is very expensive and in our example above would require certificates and private keys on both ends.</p> <h3>SELF-SIGNED CERTIFICATES</h3>
<p>It is possible to create a certificate that can act as its own certificate authority. This is how ssh works. You create a public and private key. You put the public key in the .ssh/authorized_keys directory on systems where you want to log in. The certificate acts as both the public key (as part of the initial transfer) and the CA (in the authorized_key directory) for authorizing you use of the system you are logging in to.</p>
<p>ssh also stores places it has connected to in .ssh/known_hosts, which is the CA in the opposite direction. This is why it asks you if you have never connected to a system before, it doesn't have the key in its CA. Or why, if you connect to a system you have connected to before and the certificates don't match or fail validation, it complains about it.</p>
<p>So if you are using self-signed certificates, you need to be careful to put only ones you trust in the CA. This is obviously not possible in a large system like the world wide web, thus the creation of third-party trusted CAs.</p> <h3>TRUST AND CRYPTOGRAPHY</h3>
<p>The above discussions mention trust several times. Cryptography does not remove the need for trust. It just makes trust more convenient. If someone sends you a certificate, you need to validate that it was actually them that sent you the certificate, and that it was not modified in transit. If you add that certificate to your CA, you are trusting the certificate, and you better make sure (with fingerprints, generally, see the openssl docs for details) that it came from a trusted entity.</p>
<p>The hardest part of cryptography in general is key management. Breaking cryptographic algorithms is really hard. Getting people to divulge private keys or use the wrong keys is a lot easier.</p>
<p>For more on cryptography in general, and cryptography and trust, Bruce Schneier has some excellent books on the subject.</p> <h2>IPv6, IPv4, and host names</h2>
<p>Note that a single hostname may result in more than one address. For instance, it may have both an IPv4 and IPv6 address. These are treated just like multiple hostnames. For instance, if you use localhost as a host name, you generally get the IPv4 and IPv6 version:</p>
<dl> 
 
<dd>$ gensiot -a -p tcp,localhost,1234 <br/> Address 0(0): ipv6,::1,1234 <br/> Address 1(0): ipv4,127.0.0.1,1234</dd>
</dl>
<p>The hostname may be prefixed with ipv4 or ipv6, which will force the connections to those protocols. Specifying ipv6n4 will create a socket that is IPv6 but will handle IPv4 connections.</p>
<p>Note that using ipv6n4 will not automatically create a socket that is available to IPv4. You can do, say <b>tcp,ipv6n4,::1,1234</b> and it will work, but since <b>::1</b> is not IPv4, you won't be able to get to it from IPv4. You have to specify an IPv4 address, like: <b>tcp,ipv6n4,127.0.0.1,1234</b> which will result in a single IPv6 socket mapped into IPv4 space:</p>
<dl> 
 
<dd>$ gensiot -a -p tcp,ipv6n4,localhost,1234 <br/> Address 0(0): ipv6,::ffff:127.0.0.1,1234</dd>
</dl>
<p>If you do not specify a hostname on an accepting gensio (like sctp,1234) it will only create an IPv6 socket that is IPv4 mapped. This way it will accept both IPv4 and IPv6 connections. Even though getaddrinfo would normally return two addresses, only the IPv6 one is used unless there are no IPv6 addresses configured where it will return an IPv4 address.</p>
<p>In general, for connecting gensios only the first address that is found will be used. SCTP is the exception, it will do multi-homing on all the addresses that come up. Do you may need to be fairly specific with addresses.</p>
<p>In general IPv6 addresses are preferred if both are available.</p> <h2>gtime</h2>
<p>Time consists of a set of numbers each followed by a single letter. That letter may be 'D', 'H', 'M', 's', 'm', 'u', or 'n', meaning days, hours, minutes, seconds, milliseconds, microseconds, or nanoseconds. So, for instance, &quot;10D5H4M9s100u&quot; would be ten days, 5 hours, 4 minutes, 9 seconds, 100 microseconds. If a plain number with no letter at the end is given, the value may default to a specific unit. That will be specified by the specific gensio.</p> <h2>Drain Timeout</h2>
<p>Many gensios store data queued to be sent. On a close, by default they will wait until the output has completely been sent before finishing the close.</p>
<p>This is normally what you want, but may not be desirable in some situations. So these gensios will implement a <b>drain_timeout</b> option, and there is a corresponding control for setting it after creation.</p>
<p>The <b>drain_timeout</b> is he amount of time to wait for data to drain on a close. This sets the time (in milliseconds) that the gensio will wait for the data to drain before shutting down with pending data. If you set this to a negative value, it will wait forever, which is the default. Though not really forever, some lower layer is going to time out and shut the connection down before you reach this.</p> <h2>TCP</h2>
<p><b>tcp[(&lt;options&gt;)][,&lt;hostname&gt;],&lt;port&gt;[[,&lt;hostname&gt;],&lt;port&gt;[...]]</b> <br/> <b>hostname = [ipv4|ipv6|ipv6n4,]&lt;name&gt;</b></p>
<p>A TCP connecting gensio must have the hostname specified. Multiple hostname/port pairs may be specified. For a connecting TCP gensio, each one will be tried in sequence until a connection is established. For acceptor gensios, every specified hostname/port pair will be listened to.</p> <h3>Dynamic Ports</h3>
<p>For accepters, if the port is specified as zero, a random port in the dynamic port range specified by IANA will be chosen. If more than one address is present, the same port will be chosen for all addresses. You can fetch the port using the gensio_acc_control() function with the option GENSIO_ACC_CONTROL_LPORT.</p>
 <h3>Out Of Band Data</h3>
<p>TCP supports out of band (oob) data, which is data that will be delivered out of order as soon as possible. This comes in a normal read, but with &quot;oob&quot; in the auxdata. You can send oob data by adding &quot;oob&quot; to the write auxdata, but oob writes are limited to 1 byte and writing any more than this results in undefined behavior. Note that &quot;oobtcp&quot; is also delivered and accepted in auxdata, so you can tell TCP oob data from other oob data.</p> <h3>Options</h3>
<p>In addition to readbuf, the tcp gensio takes the following options:</p>
<dl> 
<dt><b>nodelay[=true|false]</b></dt> 
<dd>Sets nodelay on the socket.</dd> 
<dt><b>laddr=&lt;addr&gt;</b></dt> 
<dd>An address specification to bind to on the local socket to set the local address.</dd> 
<dt><b>reuseaddr[=true|false]</b></dt> 
<dd>Set SO_REUSEADDR on the socket, good for accepting gensios only. Defaults to true.</dd> 
<dt><b>tcpd=on|print|off</b></dt> 
<dd>Accepter only, sets tcpd handling on the socket. If &quot;on&quot;, tcpd is enforced and the connection is just closed on a tcpd denial. &quot;print&quot; is like on, except it writes &quot;Access Denied&quot; on the socket before closing it. &quot;off&quot; disabled tcpd handling on the socket. Defaults to on. Not available if tcpd is disabled at compile time.</dd> 
<dt><b>tcpdname=&lt;name&gt;</b></dt> 
<dd>Accepter only, sets the name to use for tcpd access control. This defaults to &quot;gensio&quot;, and the default can be overridden with gensio_set_progname(). This option allows you to override it on a per-gensio accepter basis. Not available if tcpd is disabled at compile time.</dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address will be in the format &quot;[ipv4|ipv6],&lt;addr&gt;,&lt;port&gt;&quot; where the address is in numeric format, IPv4, or IPv6.</p> <h3>Remote Address</h3>
<p>TCP returns a standard struct sockaddr for GENSIO_CONTROL_RADDR_BIN control.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const struct gensio_addr *&quot;</p> <h2>UDP</h2>
<p><b>udp[(&lt;options&gt;)][,&lt;hostname&gt;],&lt;port&gt;[[,&lt;hostname&gt;],&lt;port&gt;[...]]</b> <br/> <b>hostname = [ipv4|ipv6|ipv6n4,]&lt;name&gt;</b> <b>unixdgram[(&lt;options&gt;)][,&lt;socket_path&gt;]</b></p>
<p>A UDP gensio creates a UDP socket, but it makes it look like an unrealiable stream of data. The specification is the same as a TCP socket, except that a UDP socket is created, obviously.</p>
<p>A unixdgram socket is a Unix datagram socket. It has similar semantics to UDP as described below. The only difference is that if you transmit without assigning an laddr, you will not have an address. The accepting gensio will not get an address, and if it tries to transmit back to you it will get an error.</p>
<p>The semantics of a UDP socket are a little bit strange. A connecting UDP socket is fairly straightforward, it opens a local socket and sends data to the remote socket.</p>
<p>A UDP accepter gensio is not so straightforward. The accepter gensio will create a new accepted gensio for any packet it receives from a new remote host. If you disable read on any of the accepted gensio or disable accepts on the accepting gensio, it will stop all reads on all gensios associated with that accepting gensio.</p>
<p>Note that UDP accepter gensios are not really required for using UDP, the are primarily there for handling ser2net accepter semantics. You can create two connecting UDP gensios and communicate between them.</p>
<p>UDP gensios are not reliable, but are obviously packet-oriented.</p>
<p>Port 0 is supported just like TCP for accepters, see Dynamic Ports in the TCP section above for details.</p>
<p>The destination address defaults to the one specified on the gensio specifier (for connecting gensios) or the remote address that initiated the connection (for accepting gensios), but may be overridden using &quot;addr:&lt;addr&gt;&quot; in the write auxdata.</p> <h3>Options</h3>
<p>In addition to readbuf, the udp gensio takes the following options:</p>
<dl> 
<dt><b>laddr=&lt;addr&gt;</b></dt> 
<dd>An address specification to bind to on the local socket to set the local address.</dd> 
<dt><b>nocon[=true|false]</b></dt> 
<dd>Don't be connection oriented, just receive all packets and deliver them without establishing connections. Only valid for the client gensio. The receive address is passed into the auxdata prefixed by &quot;addr:&quot;, this is the address formatted by gensio_addr_to_str().</dd> 
<dt><b>mloop[=true|false]</b></dt> 
<dd>UDP only. If false, multicast packets transmitted will not be received on the local host. If true, they will.</dd> 
<dt><b>mttl=[1-255]</b></dt> 
<dd>UDP only. Set the multicast time-to-live value. The default is 1, meaning multicast stays in the local network. Increasing this value increases the number of hops over multicast routers a send packet will traverse.</dd> 
<dt><b>mcast=&lt;addr&gt;</b></dt> 
<dd>UDP only. Add an address to receive multicast packets on. There is no port number, this is just addresses. You can specify multiple addresses in a single multicast option and/or the multicast option can be used multiple times to add multiple multicast addresses.</dd> 
<dt><b>reuseaddr[=true|false]</b></dt> 
<dd>UDP only. Set SO_REUSEADDR on the socket, good for connecting and accepting gensios. Defaults to false. <b>delsock[=true|false]</b> unixdomain only. If the socket path already exists, delete it before opening the socket.</dd> 
<dt><b>umode=[0-7|[rwx]*]</b></dt> 
<dd>unixdomain only. Set the user file mode for the unix socket file. This is the usual read(4)/write(2)/execute(2) bitmask per chmod, but only for the user portion. If a mode is specified, all other modes default to &quot;6&quot; (rw) +unless they are specified, and the final mode is modified by the umask +per standard *nix semantics. If no mode is specified, it is set to +the default and not modified. Note that the perm option below is +probably a better way to set this.</dd> 
<dt><b>gmode=[0-7|[rwx]*]</b></dt> 
<dd>unixdomain only. Set the group file mode for the unix socket file, see umode for details.</dd> 
<dt><b>omode=[0-7|[rwx]*]</b></dt> 
<dd>unixdomain only. Set the other file mode for the uix socket file, see umode for details.</dd> 
<dt><b>perm=[0-7][0-7][0-7]</b></dt> 
<dd>unixdomain only. Set the full mode for the unix socket file per standard *nix semantics, modified by umask as the above mode operations are.</dd> 
<dt><b>owner=&lt;name&gt;</b></dt> 
<dd>unixdomain only. Set the owner of the unix socket file to the given user.</dd> 
<dt><b>group=&lt;name&gt;</b></dt> 
<dd>unixdomain only. Set the group of the unix socket file to the given group.</dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address will be in the format &quot;[ipv4|ipv6],&lt;addr&gt;,&lt;port&gt;&quot; where the address is in numeric format, IPv4, or IPv6. Or it will be &quot;unix,&lt;socket path&gt;&quot; for unixdomain.</p> <h3>Remote Address</h3>
<p>UDP returns a standard struct sockaddr for GENSIO_CONTROL_RADDR_BIN control.</p> <h3>UDP Multicast</h3>
<p>Multicast can be used on UDP gensios with the <b>nocon, maddr</b> and <b>laddr</b> options. To set up a multicast, create a client UDP gensio and set the laddr for the receive port and the destination address to the multicast and enable nocon, like:</p>
<dl> 
 
<dd>&quot;udp(mcast='ff02::1',laddr='ipv6,3000',nocon),ff02::1,3000&quot;</dd>
</dl>
<p>and you will receive and send data on the multicast address. The <b>laddr</b> option is required to set the port to receive on. It means you will have a local address, too, and will receive packets on that, too.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const struct gensio_addr *&quot;</p> <h2>SCTP</h2>
<p><b>sctp[(&lt;options&gt;)][,&lt;hostname&gt;],&lt;port&gt;[[,&lt;hostname&gt;],&lt;port&gt;[...]]</b> <br/> <b>hostname = [ipv4|ipv6|ipv6n4,]&lt;name&gt;</b></p>
<p>An SCTP gensio is specified like a UDP or TCP one. However, the semantics are different. For a connecting gensio, it will attempt to create a multi-homed connect with all the specified hostnames and ports. All the ports must be the same.</p>
<p>For an accepter gensio, it will create a single socket with all the specified addresses as possible destinations. Again, all the ports must be the same.</p>
<p>SCTP gensios are reliable. They are not, at the moment, packet oriented. There is currently no support of SCTP_EXPLICIT_EOR in the Linux implementation of SCTP, and without that it would be hard to make it packet oriented.</p>
<p>When specifying IPv6 addresses that might map to IPv4, you must be careful. If one side can do IPv4 and the other side can only do IPv6, the connection may come up, but will disconnect quickly because it cannot communicate on the IPv4 side. For instance, the following accepter:</p>
<dl> 
 
<dd>tools/gensiot -a &quot;sctp,ipv6,::,1234&quot;</dd>
</dl>
<p>and the following connector:</p>
<dl> 
 
<dd>tools/gensiot &quot;sctp,::1,1234&quot;</dd>
</dl>
<p>will fail this way because the connector will support IPv4 add but the accepter will not.</p> <h3>Nagle and SCTP</h3>
<p>SCTP implements the Nagle algorithm by default, which can interact badly if <b>sack_freq</b> is set to more than one. At least Linux defaults <b>sack_freq</b> to 2, but the gensio overrides this to avoid surprising behaviour. What happens is in some situations you can get an outstanding packet that is unacked, since <b>sack_freq</b> is greater than one. The Nagle algorithm will not send any new data until any already sent data is acked. So one end is waiting for a new packet to send a sack, and the other end is holding data until it gets a sack. So you get stuck waiting for the <b>sack_delay</b> where the sack will go out and kick things back off again.</p>
<p>You need to be aware of this if you modify sack_freq.</p> <h3>Options</h3>
<p>In addition to readbuf, the sctp gensio takes the following options:</p>
<dl> 
<dt><b>instreams=&lt;n&gt;</b></dt> 
 
<dt><b>ostreams=&lt;n&gt;</b></dt> 
<dd>These specify the number of incoming and outgoing streams for the connection. The default is one. The stream is given in the auxdata for read and write in the format &quot;stream=&lt;n&gt;&quot;.</dd> 
<dt><b>sack_freq=&lt;n&gt;</b></dt> 
 
<dt><b>sack_delay=&lt;n&gt;</b></dt> 
<dd>These specify the handling of selective acknowledgements (sacks). <b>sack_freq</b> sets the number of outstanding packets that must be received before sending a sack. The default is 1, meaning it doesn't wait at all. <b>sack_delay</b> sets the maximum time before a sack is sent if outstanding packets are present, in milliseconds. The default is 10, but this is disabled if <b>sack_freq</b> is set to 1. Setting either of these to 0 enables the system defaults.</dd> 
<dt><b>nodelay[=true|false]</b></dt> 
<dd>Sets nodelay on the socket.</dd> 
<dt><b>laddr=&lt;addr&gt;</b></dt> 
<dd>An address specification to bind to on the local socket to set the local address.</dd> 
<dt><b>reuseaddr[=true|false]</b></dt> 
<dd>Set SO_REUSEADDR on the socket, good for accepting gensios only. Defaults to true. <p>Port 0 is supported just like TCP for accepters, see Dynamic Ports in the TCP section above for details.</p> <p>SCTP support out of band (oob) data, which is data that will be delivered out of order as soon as possible. This comes in a normal read, but with &quot;oob&quot; in the auxdata. You can send oob data by adding &quot;oob&quot; to the write auxdata.</p> <p>See documentation on SCTP for more details.</p> </dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address will be in the format &quot;[ipv4|ipv6],&lt;addr&gt;,&lt;port&gt;[;[ipv4|ipv6],&lt;addr&gt;,&lt;port&gt;[...]]&quot; where the address is in numeric format, IPv4, or IPv6. Each remote address for the SCTP connection is listed.</p> <h3>Remote Address</h3>
<p>SCTP returns a packed struct sockaddr for GENSIO_CONTROL_RADDR_BIN control, per SCTP semantics.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const struct gensio_addr *&quot;</p> <h2>UNIX</h2>
<p><b>unix[(&lt;options&gt;)],&lt;socket_path&gt;</b> <b>unixseq[(&lt;options&gt;)],&lt;socket_path&gt;</b></p>
<p>Create a unix domain stream socket as an accepter, or connect to a unix domain socket as a connecter. unixseq is like unix, but creates a SOCK_SEQPACKET sockets instead of a SOCK_STREAM socket. It works the same as unix, except that it is packet-oriented.</p>
<p>Though it may sound strange, the unix gensio is available on Windows, and works about the same as it does on Unix systems. unixseq and unixdgram are not currently available on Windows, though. However, you cannot set the permissions like you can on Windows. It's possible to create something that might work, but it's complicated. For permissions, you can create a directory with the permissions you want and then create the socket in that directory. The socket will inherit the permissions of the directory by default.</p>
<p>A file will be created with the given socket path, you must have permissions to create a writeable file in that location. If the file already exists, an error will be returned on an accepter socket unless you specify <i>delsock</i> which will cause the file to be deleted.</p>
<p>You should read the <a href="/docs/linux/man/7-unix/">unix</a>(7) man page for details on the semantics of these sockets, especially permissions. The options below allow setting various permission and ownership of the file, but this may not have any effect on who can open socket depending on the particular operating system. <b>Portable programs should not rely on these permissions for security.</b> Also note that Linux remote credentials are not currently implemented.</p> <h3>Options</h3>
<p>In addition to readbuf, the unix gensio takes the following options:</p>
<dl> 
<dt><b>delsock[=true|false]</b></dt> 
<dd>If the socket path already exists, delete it before opening the socket.</dd> 
<dt><b>umode=[0-7|[rwx]*]</b></dt> 
<dd>Set the user file mode for the unix socket file. This is the usual read(4)/write(2)/execute(1) bitmask per chmod, but only for the user portion. If a mode is specified, all other modes default to &quot;6&quot; (rw) unless they are specified, and the final mode is modified by the umask per standard *nix semantics. If no mode is specified, it is set to the default and not modified. Note that the perm option below is probably a better way to set this. Not available on Windows.</dd> 
<dt><b>gmode=[0-7|[rwx]*]</b></dt> 
<dd>Set the group file mode for the unix socket file, see umode for details.</dd> 
<dt><b>omode=[0-7|[rwx]*]</b></dt> 
<dd>Set the other file mode for the uix socket file, see umode for details.</dd> 
<dt><b>perm=[0-7][0-7][0-7]</b></dt> 
<dd>Set the full mode for the unix socket file per standard *nix semantics, modified by umask as the above mode operations are. Not available on windows.</dd> 
<dt><b>owner=&lt;name&gt;</b></dt> 
<dd>Set the owner of the unix socket file to the given user. Not available on windows.</dd> 
<dt><b>group=&lt;name&gt;</b></dt> 
<dd>Set the group of the unix socket file to the given group. Not available on windows.</dd> 
<dt><b>peerusers=&lt;name&gt;[;&lt;name&gt;[;...]]</b></dt> 
<dd>Sets the *nix users allowed to connect to this socket. If set, any connection received from a user that is not in this user list will cause the connection to be immediately closed. You may use peerusers and peergroups together, if so the connection is permitted if either check succeeds. Not available on windows.</dd> 
<dt><b>peergrps=&lt;name&gt;[;&lt;name&gt;[;...]]</b></dt> 
<dd>Sets the *nix groups allowed to connect to this socket. If set, any connection received from a users that whose group is not in this list will cause the connection to be immediately closed. Not available on windows.</dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address will be: &quot;unix,&lt;socket path&gt;&quot;.</p> <h3>Remote Address</h3>
<p>UNIX returns a standard struct sockaddr_un for GENSIO_CONTROL_RADDR_BIN control.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const struct gensio_addr *&quot;</p> <h2>serialdev</h2>
<p>connecting = <b>serialdev[(&lt;options&gt;)],&lt;device&gt;[,&lt;serialoption&gt;[,&lt;serialoption&gt;]]</b></p>
<p>A serialdev connection is a local serial port. The device is a <b>/dev/xxx</b> type on Unix-type systems, and should be real stream device of some type that normal termios or serial processing work on.</p>
<p>On Windows system, the device is <b>//./COM&lt;n&gt;</b> where &lt;n&gt; is the port number that you see in the device manager. Note that these can move around when you reboot; I'm not sure there is a way to fix that.</p>
<p>For non-serial devices, use the &quot;dev&quot; gensio.</p>
<p>This is, no surprise, a serial gensio.</p>
<p>You can also use &quot;sdev&quot; instead of &quot;serialdev&quot; for shorthand.</p>
<p>One problem with serialdev and UUCP locking is that if you fork() a process while one is open, the forked process will have the serialdev but the value in the UUCP lockfile will be incorrect. There's not much that can be done about this, so be careful.</p> <h3>Options</h3>
<p>In addition to readbuf, the serialdev gensio takes the following options:</p>
<dl> 
<dt><b>uucplock[=true|false]</b></dt> 
<dd>Enable or disable UUCP locking on the device. The default is true for everything except pty devices and /dev/tty. This is ignored on systems that don't support this.</dd> 
<dt><b>flock[=true|false]</b></dt> 
<dd>Enable or disable flock locking on the device. The default is true for everything except /dev/tty. Note that this does both an &quot;flock(fd, LOCK_EX | LOCK_NB)&quot; and an &quot;ioctl(fd, TIOCNXCL)&quot; to lock the device. This is ignored on systems that don't support this.</dd> 
<dt><b>drain_time=off|&lt;time in 100ths of a second&gt;</b></dt> 
<dd>The total amount of time to wait for the data to be sent on the serial port at close time. Close will be delayed this amount of time, or until all the data is transmitted. Default is off. When setting the default value for this, &quot;off&quot; will not be accepted, use -1 instead.</dd> 
<dt><b>char_drain_wait=off|&lt;time in 100ths of a second&gt;</b></dt> 
<dd>At close time, if this much time elapses and no character is sent, finish the close. Default is 50 (.5 seconds). Note that if both this and <b>drain_time</b> are off, if the serial port is hung on flow control, it will never close. When setting the default value for this, &quot;off&quot; will not be accepted, use -1 instead.</dd> 
<dt><b>wronly[=true|false]</b></dt> 
<dd>Set the device to write only. Default is false. <b>rdonly[=true|false]</b> Set the device to read only. Default is false.</dd>
</dl> <h3>Serialoptions</h3>
<p>There are a plethora of serialoptions, available as defaults:</p>
<dl> 
<dt><b>[speed=]&lt;speed&gt;&lt;parity&gt;&lt;databits&gt;&lt;stopbits&gt;</b></dt> 
<dd>This is a normal serial port configuration specification, the default is &quot;9600N81&quot;. The &quot;speed=&quot; at the beginning is optional, but &quot;speed&quot; is a default type for this. <p>The &lt;speed&gt; (or baud rate) setting is a number. Depending on the specific serial port, this can be almost any number. Some serial port on some systems support any arbatrary number, others have specific numbers that are supported.</p> <p>The &lt;parity&gt; setting is one of &quot;N&quot;, &quot;E&quot;, &quot;O&quot;, &quot;M&quot;, &quot;S&quot; for none, even, odd, mark, and space.</p> <p>The &lt;databits&gt; value is a number 5-8. It sets the number of bits sent for each character, and is generally 8.</p> <p>The &lt;stopbits&gt; values is the number of bits to mark the end of a character, either 1 or 2.</p> <p>Really just need to know what the value you are connecting to is. For more details, see https://en.wikipedia.org/wiki/Serial_port.</p> </dd> 
<dt><b>wronly[=true|false]</b></dt> 
<dd>This option is deprecated, use the &quot;dev&quot; gensio for non-serial port devices and the wronly option in the parameters. <p>Set the device to write only. No termios definition is done on the port. This can be done to talk to a line printer port, for instance. False by default. Note that for historical reasons this is different than the <b>wronly</b> option set in the parameters, this one sets both turns off termio process and sets wronly.</p> </dd> 
<dt><b>nobreak[=true|false]</b></dt> 
<dd>Clear the break line at start (or don't clear it). Default it to not clear it (false).</dd> 
<dt><b>rs485=off|&lt;delay rts before send&gt;:&lt;delay rts after send&gt;[:&lt;conf&gt;[:&lt;conf&gt;]]</b></dt> 
<dd>Set up RS-485 for the serial port. The first two parameters set the RTS delay (in milliseconds) of RTS before and after sending. The conf values can be: &quot;rts_on_send&quot; - RTS set when sending, &quot;rts_after_send&quot; - RTS set after sending, &quot;rx_during_tx&quot; - can receive and transmit at the same time, and &quot;terminate_bus&quot; - enable bus termination. <p>Using &quot;off&quot; will disable rs485; that is useful for overriding a user-defined default setting. Default is &quot;off&quot;.</p> </dd> 
<dt><b>xonxoff[=true|false]</b></dt> 
<dd>Enable/disable xon/xoff flow control. Default is false.</dd> 
<dt><b>rtscts[=true|false]</b></dt> 
<dd>Enable/disable rts/cts flow control. Default is false.</dd> 
<dt><b>local[=true|false]</b></dt> 
<dd>Ignore/don't ignore the modem control lines. The default it to not ignore them (false). However, if you don't ignore the modem control lines, it can result in long shutdown delays.</dd> 
<dt><b>dtr[=on|off]</b></dt> 
<dd>Force the DTR line to be on or off when the gensio is opened. Note that the order of the <b>dtr</b> and <b>rts</b> options matter. Whichever comes first in the options will be set first. This can be useful if the lines need to be sequenced in a certain order for the piece of hardware involved.</dd> 
<dt><b>rts[=on|off]</b></dt> 
<dd>Force the RTS line to be on or off when the gensio is opened. See the <b>dtr</b> section above for notes on ordering of lines.</dd> 
<dt><b>hangup-when-done[=true|false]</b></dt> 
<dd>When set to true, raise the modem control lines (DTR and possibly RTS) when the device is opened, and lower them on close. This will cause DTR to be asserted on open and be cleared on close. If RTS is not assigned with <b>rtscts</b> it will do the same with the RTS line. Default is to not modify the value at startup and inherit the previous value. If you modify the value, the value will be retained after close. Otherwise it won't work properly on close. <p>On the default for this, it's a integer, -1 means don't set the value, 0 means turn off, 1 means turn on.</p> </dd> 
<dt><b>custspeed[=true|false]</b></dt> 
<dd>Allow/don't allow setting of custom baud rates. Ignored if custom baud rates are not supported. Normally only standard baud rates are supported (1200, 2400, etc). If supported by the hardware, this allows any arbitrary value to be set.</dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address string is the device and serial parms, in a format like &quot;9600N81[,&lt;option&gt;[,&lt;option&gt;[...]]]&quot;. Options are one of: XONXOFF, RTSCTS, CLOCAL, HANGUP_WHEN_DONE, RTSHI, RTSLO, DTRHI, DRLO, offline.</p> <h3>Remote ID</h3>
<p>The remote ID for the serial dev is the file descriptor returned as an integer.</p> <h3>Direct Allocation x</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const char *&quot; with the device and parameters string.</p> <h2>dev</h2>
<p><b>dev[(&lt;options&gt;)],&lt;device&gt;</b> This is like a <b>serialdev</b> gensio, but doesn't do any serial port processing like termios or break processing. This can be used for /dev/lpX devices for instance. This is read/write by default, you must set the wronly option to disable read access for a write-only device and rdonly to disable write access for read-only devices.</p>
<p>This takes the same options as <b>serialdev</b> except that it does not do locking. The <b>drain_time</b> and <b>char_drain_wait</b> options may or may not work. It does not take serial options.</p> <h2>stdio</h2>
<p>accepter = <b>stdio[(options)]</b> <br/> connecting = <b>stdio[(options)],&lt;program&gt;</b></p>
<p>The stdio gensio is a fairly strange one, but it's fairly useful.</p>
<p>A connecting stdio gensio runs the given program (unless self is set as an option) and connects its standard input and output to the gensio's main channel. So it's easy to run a program and interact with it. If you want to get stderr from the gensio, open a channel on the main channel gensio, see below.</p>
<p><b>NOTE:</b> Though epoll() doesn't work with normal files, the stdio gensio has special handling for normal files so they mostly work. This can have surprising side effects if you use stdin as a normal file. When you hit the end of stdin, the stdio gensio will return GE_REMCLOSE and you may shut down the gensio and possibly lose any output going to stdout. Use the file gensio if you can.</p>
<p>For connecting gensios, in the forked process, the code will set the effective (and saved) uid and guid to the current real uid and guid if the effective and real uids are different. This way a user can set the real uid and gid to what they want the program to run under, but keep the effective uid and gid to the (probably root) values so they can be restored to those values after opening the pty. The group list is also set to the groups the real userid is in. Note that nothing is done if the effective and real userids are the same.</p>
<p>If you have both stdin/stdout and stderr opened, you must close both of them to completely close the gensio. You cannot re-open the gensio until both are closed.</p>
<p>The connecting gensio support the GENSIO_CONTROL_ENVIRONMENT control to allow the environment to be set for the new process.</p>
<p>An accepting gensio immediately does a connection when started and connection stdin and stdout of the running program to the gensio.</p> <h3>Options</h3>
<p>In addition to readbuf, a connecting stdio takes the following options:</p>
<dl> 
<dt><b>self[=true|false]</b></dt> 
<dd>Instead of starting a program, connect to the running program's stdio. This is the same as an accepting stdio gensio, except you don't have to go through the accept process.</dd> 
<dt><b>console[=true|false]</b></dt> 
<dd>Like self, except connect to the running program's console device, /dev/tty on Unix and CONIN$/CONOUT$ on Windows. Useful for reading passwords and such.</dd> 
<dt><b>start-dir=path</b></dt> 
<dd>Start the subprogram in the given path instead of the current directory.</dd> 
<dt><b>raw[=true|false]</b></dt> 
<dd>For a &quot;self&quot;, console, or accepter version of the gensio, put the I/O in &quot;raw&quot; mode, meaning character at a time, turn off ^C, etc. This will fail on pipes or files.</dd> 
<dt><b>stderr-to-stdout</b></dt> 
<dd>Send standard error output to standard out instead of having a separate channel for it.</dd> 
<dt><b>noredir-stderr</b></dt> 
<dd>Do not modify the stderr for the program, use the calling program's stderr. This can be useful if you want to see stderr output from a program.</dd>
</dl> <h3>Channels</h3>
<p>The stdio connecting gensio that start another program does not provide stderr as part of the main gensio. You must create a channel with <b>gensio_alloc_channnel()</b> and then open it get stderr output. The args for <b>gensio_alloc_channel()</b> may be an optional &quot;readbuf=&lt;num&gt;&quot; and sets the size of the input buffer.</p> <h3>Remote Address String</h3>
<p>The remote address string is either &quot;stdio,&lt;args&gt;&quot; for the main channel or &quot;stderr,&lt;args&gt;&quot; for the error channel. The args will be a set of quoted strings with a space between each string, one for each argument, with '&quot;' around each argument, each '&quot;' in the string converted to '\&quot;' and each '\' in the string converted to '\\'.</p> <h3>Remote ID</h3>
<p>The remote ID is the pid for the remote device, only for connecting gensios that start a program, not for any other type.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const char * const args[]&quot; for the gensio. gdata is not used for the accepter.</p> <h2>echo</h2>
<p>connecting = <b>echo[(options)]</b></p>
<p>The echo gensio just echos back all the data written to it. Useful for testing.</p> <h3>Options</h3>
<p>In addition to readbuf, a connecting echo takes the following options:</p>
<dl> 
<dt><b>noecho[=true|false]</b></dt> 
<dd>Instead of echoing the data, just become a data sink.</dd> 
<dt><b>data=&lt;str&gt;</b></dt> 
<dd>Supply the given data as the data to be read. When combined with noecho, it will create a gensio that just supplies the given data then returns a GE_REMCLOSE when done.</dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address string is &quot;echo&quot;.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio, gdata is not used.</p> <h2>file</h2>
<p>connecting = <b>file[(options)]</b></p>
<p>The file gensio opens an (optional) input file and (optional) output file for the gensio. If you need to read/write a file in gensio, you <b>must</b> use this. Semantics on files for stdio do not alway work correctly.</p>
<p>If an input file is specified, data will be read from the input file and delivered on the read interface of the gensio until end of file, when the GE_REMCLOSE error will be returned.</p>
<p>If an output file is specified, data will be written to the output file on writes. The output file is always ready to receive data.</p> <h3>Options</h3>
<p>In addition to readbuf, a connecting file takes the following options:</p>
<dl> 
<dt><b>infile=filename</b></dt> 
<dd>Set the input filename.</dd> 
<dt><b>outfile=filename</b></dt> 
<dd>Set the output filename.</dd> 
<dt><b>read_close[=true|false]</b></dt> 
<dd>If this is true (the default), cause a GE_REMCLOSE error on read when all the file data is ready. If false, just stop returning data and don't do the GE_REMCLOSE. This is useful if you just want to inject a bunch of data then do nothing.</dd> 
<dt><b>create[=true|false]</b></dt> 
<dd>Create the output file if it does not exist. Ignored for read.</dd> 
<dt><b>append[=true|false]</b></dt> 
<dd>Open the file in append mode. If not specified, it will be opened at the beginning of the file and if writing, it will overwrite. Ignored for read.</dd> 
<dt><b>trunc[=true|false]</b></dt> 
<dd>Truncate the file on open. All data will be deleted from the file when opened. Ignored for read.</dd> 
<dt><b>binary[=true|false]</b></dt> 
<dd>Open the file in binary mode. This is ignored on *nix systems, but for Windows it affects how newlines are handled.</dd> 
<dt><b>umode=[0-7|[rwx]*]</b></dt> 
<dd>Set the user file mode for the file if the file is created. This is the usual read(4)/write(2)/execute(2) bitmask per chmod, but only for the user portion. If a mode is specified, all other modes default to &quot;6&quot; (rw) +unless they are specified, and the final mode is modified by the umask +per standard *nix semantics. If no mode is specified, it is set to +the default and not modified. Note that the perm option below is +probably a better way to set this.</dd> 
<dt><b>gmode=[0-7|[rwx]*]</b></dt> 
<dd>Set the group file mode for the file if the file is created, see umode for details.</dd> 
<dt><b>omode=[0-7|[rwx]*]</b></dt> 
<dd>Set the other file mode for the file if the file is created, see umode for details.</dd> 
<dt><b>perm=[0-7][0-7][0-7]</b></dt> 
<dd>Set the full mode for the file per standard *nix semantics, modified by umask as the above mode operations are.</dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address string is &quot;file([infile=&lt;filename][,][outfile=&lt;filename&gt;])&quot;.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio, gdata is not used.</p> <h2>dummy</h2>
<p>accepter = <b>dummy</b></p>
<p>The dummy gensio accepter is useful for place holding, where you don't want a real working accepter but need to put something.</p>
<p>As you might guess, it doesn't do anything.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio, gdata is not used.</p> <h2>ipmisol</h2>
<p><b>ipmisol[(options)],&lt;openipmi arguments&gt;[,ipmisol option[,...]]</b></p>
<p>An ipmisol gensio creates an IPMI Serial Over LAN connection to an IPMI server. See the OpenIPMI documentation for information on the arguments.</p>
<p>This is a serial gensio, but the baud rate settings are fairly limited.</p> <h3>Options</h3>
<p>In addition to readbuf, the ipmisol gensio takes the following options:</p>
<dl> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>to set the size of the write buffer.</dd> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd>
</dl>
<p>It also takes the following ipmisol options:</p>
<dl> 
<dt><b>9600, 19200, 38400, 57600, 115200</b></dt> 
<dd>Baud rate, 9600 by default. Anything after the number is ignored, for compatibility with things like &quot;N81&quot;. You cannot set those values for ipmisol, they are fixed at &quot;N81&quot;.</dd> 
<dt><b>nobreak[=true|false]</b></dt> 
<dd>Disable break processing. False by default.</dd> 
<dt><b>authenticated[=true|false]</b></dt> 
<dd>Enable or disable authentication. True by default.</dd> 
<dt><b>encrypted[=true|false]</b></dt> 
<dd>Enable or disable encrypted. True by default.</dd> 
<dt><b>deassert-CTS-DCD-DSR-on-connect[=true|false]</b></dt> 
<dd>False by default</dd> 
<dt><b>shared-serial-alert=fail|deferred|succeed</b></dt> 
<dd>Behavior of handling serial alerts. fail by default.</dd> 
<dt><b>ack-timeout=&lt;number&gt;</b></dt> 
<dd>The time (in microseconds) when an ack times out. 1000000 by default.</dd> 
<dt><b>ack-retries=&lt;number&gt;</b></dt> 
<dd>The number of times (ack-timeouts) an ack is re-sent before giving up. 10 by default.</dd>
</dl> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const char *&quot;.</p> <h2>telnet</h2>
<p>accepter = <b>telnet[(options)]</b> <br/> connecting = <b>telnet[(options)]</b></p>
<p>A telnet gensio is a filter that sits on top of another gensio. It runs the standard telnet protocol andn support RFC2217.</p> <h3>Options</h3>
<p>In addition to readbuf, the telnet gensio takes the following options:</p>
<dl> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>set the size of the write buffer.</dd> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>rfc2217[=true|false]</b></dt> 
<dd>enable or disable RFC2217 mode for this gensio. If this is enabled and the remote end of the connection supports RFC2217 also, the gensio will be set up as a serial gensio and you can do normal serial gensio handling on it.</dd> 
<dt><b>winsize[=true|false]</b></dt> 
<dd>enable or disable RFC1073, window size change notification. Default is false.</dd> 
<dt><b>mode=client|server</b></dt> 
<dd>Set the telnet mode to client or server. This lets you run a telnet server on a connecting gensio, or a telnet client on an accepter gensio.</dd>
</dl> <h3>Remote info</h3>
<p>telnet passes remote id, remote address, and remote string to the child gensio.</p> <h2>ssl</h2>
<p>accepter = <b>ssl[(options)]</b> <br/> connecting = <b>ssl[(options)]</b></p>
<p>An SSL gensio runs the SSL/TLS protocol on top of another gensio. That gensio must be reliable.</p>
<p>Use is pretty straightforward. The hardest part about using the SSL gensio is the certificates. A server SSL gensio must be given a certificate and a key. A client SSL gensio must be given a certificate authority. A client will user the certificate authority to verify that the server has the proper certificate and keys.</p>
<p>The gensio has options to have the server request the certificate from the client and validate it.</p>
<p>SSL gensios are reliable. They are also packet-oriented.</p> <h3>Options</h3>
<p>In addition to readbuf, the SSL gensio takes the following options:</p>
<dl> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>set the size of the write buffer.</dd> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>CA=&lt;filepath&gt;</b></dt> 
<dd>Set a place to look for certificates for authorization. If this ends in a &quot;/&quot;, then this is expected to be a directory that contains files with certificates that must be hashed per OpenSSL (see the &quot;openssl rehash&quot; command for details. Otherwise it is a single file that contains one or more certificates. The default CA path is used if not specified. Note that setting this to an empty string disables it, so you can override a default value if necessary.</dd> 
<dt><b>key=&lt;filename&gt;</b></dt> 
<dd>Specify the file to get the private key for the server. This is required for servers. It may be specified for clients, and is required for the client if the server requires a certificate (it has CA set).</dd> 
<dt><b>cert=&lt;filename&gt;</b></dt> 
<dd>Specify the file that contains the certificate used for the connection. If this is not specified, the certificate is expected to be in the key file. Note that setting this to an empty string disables it, so you can override a default value if necessary.</dd> 
<dt><b>mode=client|server</b></dt> 
<dd>Normally an accepter gensio is in server mode and a connecting gensio is in client mode. This can be used to switch the roles and run in SSL server mode on a connecting gensio, or vice versa.</dd> 
<dt><b>con-timeout=&lt;gtime&gt;</b></dt> 
<dd>Set the timeout for a connection to complete. If the connect process does not complete in this amount of time, the connection will be dropped. The default is 60 seconds. See the &quot;gtime&quot; section for more info on how to set the time. Note that the default setting for con-timeout is not a gtime, it is an integer in seconds.</dd> 
<dt><b>clientauth[=true|false]</b></dt> 
<dd>Normally a client is not authorized by the server. This requires that the client provide a certificate and authorizes that certificate. Ignored for client mode.</dd> 
<dt><b>allow-authfail[=true|false]</b></dt> 
<dd>Normally if the remote end certificate is not valid, the SSL gensio will close the connection. This open allows the open to succeed with an invalid or missing certificate. Note that the user should verify that authentication is set using gensio_is_authenticated(). <p>Verification of the common name is <b>not</b> done. The application should do this, it can fetch the common name and other certificate data through a control interface.</p> <p>You can use self-signed certificates in this interface. Just be aware of the security ramifications. This gensio is fairly flexible, but you must use it carefully to have a secure interface.</p> <p>The SSL gensio will call the gensio event callback (client) or the gensio acceptor event callback (server) after the certificate is received but before it is validated with the GENSIO_EVENT_PRECERT_VERIFY or GENSIO_ACC_EVENT_PRECERT_VERIFY events. This allows the user to validate data from the certificate (like common name) with GENSIO_CONTROL_GET_PEER_CERT_NAME or set a certificate authority for the validation with GENSIO_CONTROL_CERT_AUTH.</p> </dd>
</dl> <h3>Remote info</h3>
<p>ssl passes remote id, remote address, and remote string to the child gensio.</p> <h2>certauth</h2>
<p>accepter = <b>certauth[(options)]</b> <br/> connecting = <b>certauth[(options)]</b></p>
<p>A certauth gensio runs an authentication protocol to on top of another gensio. That gensio must be reliable and encrypted.</p>
<p>This is like the reverse of SSL. The client has a key and certificate, the server has a certificate authority (CA). This also supports password authentication.</p>
<p>Once authentication occurs, this gensio acts as a passthrough. The readbuf option is not available in the gensio.</p> <h3>Options</h3>
<p>The certauth gensio takes the following options:</p>
<dl> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>CA=&lt;filepath&gt;</b></dt> 
<dd>Set a place to look for certificates for authorization. If this ends in a &quot;/&quot;, then this is expected to be a directory that contains files with certificates that must be hashed per OpenSSL, see the gensio-keygen(1) in the rehash section for details. Otherwise it is a single file that contains one or more certificates. The default CA path for openssl is used if not specified. This is used on the server only, it is ignored on clients. Note that setting this to an empty string disables it, so you can override a default value if necessary.</dd> 
<dt><b>key=&lt;filename&gt;</b></dt> 
<dd>Specify the file to get the private key for the client. This is required for clients. It is ignored on server.</dd> 
<dt><b>cert=&lt;filename&gt;</b></dt> 
<dd>Specify the file to get the private key for the client. This is required for clients. It is ignored on server. If this is not specified, the certificate is expected to be in the key file. Note that setting this to an empty string disables it, so you can override a default value if necessary.</dd> 
<dt><b>username=&lt;name&gt;</b></dt> 
<dd>Specify a username to authenticate with on the remote end. This is required for the client. It is ignored on the server.</dd> 
<dt><b>service=&lt;string&gt;</b></dt> 
<dd>Set the remote service requested by the client. Optional, but the other end may reject the connection if it is not supplied. Ignored on the server.</dd> 
<dt><b>password=&lt;string&gt;</b></dt> 
<dd>Specify the password to use for password authentication. This is not recommended, the callback is more secure to use.</dd> 
<dt><b>mode=client|server</b></dt> 
<dd>Normally an accepter gensio is in server mode and a connecting gensio is in client mode. This can be used to switch the roles and run in server mode on a connecting gensio, or vice versa.</dd> 
<dt><b>allow-authfail[=true|false]</b></dt> 
<dd>Normally if the remote end certificate is not valid, the certauth gensio will close the connection. This open allows the open to succeed with an invalid or missing certificate. Note that the user should verify that authentication is set using gensio_is_authenticated().</dd> 
<dt><b>use-child-auth[=true|false]</b></dt> 
<dd>If the child gensio is authenticated, then do not run the protocol, just go straight into passthrough mode and don't do any authentication.</dd> 
<dt><b>enable-password[=true|false]</b></dt> 
<dd>On the server, allow passwords for login. On the client, send a password if asked for one. By default passwords are disabled. Use of passwords is much less secure than certificates, so this is discouraged.</dd> 
<dt><b>require-password[=true|false]</b></dt> 
<dd>On the server, also require a password for login if certificates pass. This is useful on Windows systems where a password is pretty much required to log in but you still want certificate authentication.</dd> 
<dt><b>enable-2fa[=true|false]</b></dt> 
<dd>On the server, request 2-factor authentication data from the client. This is only useful for situations where the 2-factor data is known before startup, like Google Authenticator or other things of that nature. It is not useful for text/email types of things that send the data after the connection is initiated. But those are usually interactive and can be handled with interactive methods.</dd> 
<dt><b>2fa=&lt;string&gt;</b></dt> 
<dd>On the client, provide the given 2-factor authentication data to the server if it asks for it.</dd>
</dl>
<p>Verification of the common name is <b>not</b> done. The application should do this, it can fetch the common name and other certificate data through a control interface. It may also use the username fetched through the control interface.</p>
<dl> 
<dt><b>con-timeout=&lt;gtime&gt;</b></dt> 
<dd>Set the timeout for a connection to complete. If the connect process does not complete in this amount of time, the connection will be dropped. The default is 60 seconds. See the &quot;gtime&quot; section for more info on how to set the time. Note that the default setting for con-timeout is not a gtime, it is an integer in seconds. <p>You can use self-signed certificates in this interface. Just be aware of the security ramifications. This gensio is fairly flexible, but you must use it carefully to have secure authentication.</p> <p>The certauth gensio has 4 major callbacks dealing with authentication of the user. They may or may not be called depending on the circumstances. The normal events come in if you have allocated a gensio and are doing an open. The _ACC_ events come in if it is coming in from an accept and there is no gensio reported yet. In the _ACC_ case, be careful, do not use the given gensio for anything but checking certificate and username parameters, and do not save it.</p> <p>All these calls should return 0 if they want the authentication to immediately succeed, EKEYREJECTED if they reject the authentication, ENOTSUP if they want certauth to ignore that part of the authentication, or any other errno will result in the connetion being shut down.</p> <p>The callbacks are:</p> </dd> 
<dt><b>GENSIO_EVENT_AUTH_BEGIN / GENSIO_ACC_EVENT_AUTH_BEGIN</b></dt> 
<dd>On the server side, this is called when to authentication is requested buy the client. The username will be available if the user provided it via GENSIO_CONTROL_USERNAME.</dd> 
<dt><b>GENSIO_EVENT_PRECERT_VERIFY / GENSIO_ACC_EVENT_PRECERT_VERIFY</b></dt> 
<dd>On the server side, thi is called after the certificate has been received but before it is verified. The user can use this to query the certificate and update the certificate authority based on username or certificate information.</dd> 
<dt><b>GENSIO_EVENT_VERIFY_PASSWORD / GENSIO_ACC_EVENT_VERIFY_PASSWORD</b></dt> 
<dd>On the server side, this is called if the certificate verification has failed and after the password has been requested from the remote end. The password is passed in, it is cleared immediately after this call.</dd> 
<dt><b>GENSIO_EVENT_REQUEST_PASSWORD / GENSIO_ACC_EVENT_REQUEST_PASSWORD</b></dt> 
<dd>On the client side, this is called if the server requests that a password be sent and the password is not already set for the gensio. The requested password is immediately cleared after being sent to the server.</dd>
</dl> <h3>Remote info</h3>
<p>certauth passes remote id, remote address, and remote string to the child gensio.</p> <h2>mux</h2>
<p>accepter = <b>mux[(options)]</b> <br/> connecting = <b>mux[(options)]</b></p>
<p>A mux gensio is a gensio filter that allows one or more channels to be created on top of a single gensio, multiplexing the connection. Each channel has full individual flow-control. The channels are message oriented as described above, and use can use a mux without additional channels to just do message demarcation. They also support out-of-bounds messages.</p> <h3>Options</h3>
<p>A mux gensio takes the following options:</p>
<dl> 
<dt><b>max_channels=&lt;n&gt;</b></dt> 
<dd>Allow at most &lt;n&gt; channels to be created in the mux. The default is 1000. The minimum value of &lt;n&gt; is 1, the maximum is 65536.</dd> 
<dt><b>service=&lt;string&gt;</b></dt> 
<dd>Set the remote service requested by the client. Optional, but the other end may reject the connection if it is not supplied. Ignored on the server.</dd> 
<dt><b>mode=client|server</b></dt> 
<dd>By default a mux accepter is a server and a mux connecter is a client. The protocol is mostly symmetric, but it's hard to kick things off properly if both sides try to start things. This option lets you override the default mode in case you have some special need to do so.</dd>
</dl>
<p>When the open is complete on the mux gensio, it will work just like a transparent filter with message demarcation. In effect, you have one channel open.</p> <h3>Creating Channels</h3>
<p>To create a channel, call the <b>gensio_alloc_channel()</b> function on the mux gensio. This will return a new gensio that is a channel on the mux gensio. You can pass in arguments, which is an array of strings, currently <b>readbuf, writebuf,</b> and <b>service</b> are accepted. The service you set here will be set on the remote channel so the other end can fetch it. The new channel needs to be opened with <b>gensio_open()</b> before it can be used.</p>
<p>As you might imaging, the other end of a mux needs to know about the new channel. If one end (either end, doesn't matter) calls <b>gensio_alloc_channel()</b> and then opens the new channel, the other end will get a <i>GENSIO_EVENT_NEW_CHANNEL</i> event as described in the <b>Streams and Channels</b> section. You can call it using any mux channel. The first element in the auxdata is the service.</p>
<p>You can modify the service value after you allocate the channel but before you open it.</p> <h3>Out Of Band Messages</h3>
<p>mux support out of band (oob) data, which is data that will be delivered normally. This comes in a normal read, but with &quot;oob&quot; in the auxdata. You can send oob data by adding &quot;oob&quot; to the write auxdata. You should normally use the &quot;eom&quot; flag so the end of the out of band messages ismarked.</p>
<p>This is so you can send special data outside of the normal processing of data.</p> <h3>Mux Events</h3>
<p>As you might imaging, normal data events come through the gensio channel they are associated with. Close events will, too. If a mux gensio closes abnormally (like the underlying connection fails) you will get a read error on each channel.</p>
<p>New channel events (and other global events coming from lower gensios, like if you are running over ssl or telnet) come in through the original gensio normally. However, you can close that, another channel will be chosen to receive those event. In general, it's best to handle the global events on all channels and not assume.</p> <h3>Closing and Freeing a Mux</h3>
<p>To close a mux gensio, just close all channels associated with it. There is no global close mechanism (you would not believe the complexity that adds). Once you have closed a mux gensio, you can re-open it with <b>gensio_open().</b> It will not recreate all the channels for you, you will have one channel, and the channel you use to call <b>gensio_open()</b> will become the first channel.</p>
<p>You cannot re-open individual channels.</p>
<p>To free a mux gensio, you must free all the channels on it.</p> <h2>pty</h2>
<p>connecting = <b>pty[(options)][,&lt;program&gt;]</b></p>
<p>Create a pty and optionally run a program on the other end of it. With a program specified, this is sort of like stdio, but the program is running on a terminal. Only connection gensios are supported.</p>
<p>pty has some unusual handling to allow execution of login shells of users from root.</p>
<p>In Unix type systems, if the first character of the program is '-', it is removed from the execution of the command but left in argv[0]. This will cause a shell to act as a login shell.</p>
<p>On Unix type systems, in the forked process, the code will set the effective (and saved) uid and guid to the current real uid and guid if the effective and real uids are different. This way a user can set the real uid and gid to what they want the program to run under, but keep the effective uid and gid to the (probably root) values so they can be restored to those values after opening the pty. The group list is also set to the groups the real userid is in. Note that nothing is done if the effective and real userids are the same.</p>
<p>On Windows, the new process is set to the user in the impersonation token if it is set. In that case, the new process will be run in a new process group. If no impersonation token is set, the new process will run as the user of calling process in the same process group as the calling process.</p>
<p>The pty gensio supports the GENSIO_CONTROL_ENVIRONMENT control to allow the environment to be set for the new process. GENSIO_CONTROL_ARGS sets the arguments as an argv array. GENSIO_CONTROL_WIN_SIZE sets the terminal size in characters. GENSIO_CONTROL_START_DIR sets the directory the new process runs in.</p>
<p>If no program is specified, when the pty gensio is opened it will just create the pty but won't attach anything to it. Another program can open the pty. You can get the slave pty device by getting the local address string.</p> <h3>Options</h3>
<p>In addition to readbuf, the pty gensio takes the following options. These options are only allowed if the pty is unattached. ptys with programs run on them need to follow the standard semantics.</p>
<dl> 
<dt><b>link=&lt;filename&gt;</b></dt> 
<dd>create a symbolic link from filename to the pty name. This way you can have a fixed reference to refer to the pty. Standard permissions apply. Without forcelink the open will file if filename already exists. Unix only.</dd> 
<dt><b>forcelink[=true|false]</b></dt> 
<dd>if link is specified, if a file already exists where the symbolic link is, replace it. Be careful, it deletes whatever is there indiscriminately.</dd> 
<dt><b>start-dir=path</b></dt> 
<dd>Start the subprogram in the given path instead of the current directory.</dd> 
<dt><b>raw[=true|false]</b></dt> 
<dd>causes the pty to be set in raw mode at startup. This is important for anything that will start writing immediately to the pty. If you don't set this, echo will be on and writes on the master will be echoed back. In general, this is useful for unattached ptys. It was added for testing, but will be usedful in many situations.</dd> 
<dt><b>umode=[0-7|[rwx]*]</b></dt> 
<dd>Set the user file mode for the pty slave. This is the usual read(4)/write(2)/execute(2) bitmask per chmod, but only for the user portion. If a mode is specified, all other modes default to &quot;6&quot; (rw) +unless they are specified, and the final mode is modified by the umask +per standard *nix semantics. If no mode is specified, it is set to +the default and not modified. Note that the perm option below is +probably a better way to set this.</dd> 
<dt><b>gmode=[0-7|[rwx]*]</b></dt> 
<dd>Set the group file mode for the pty slave, see umode for details.</dd> 
<dt><b>omode=[0-7|[rwx]*]</b></dt> 
<dd>Set the other file mode for the pty slave, see umode for details.</dd> 
<dt><b>perm=[0-7][0-7][0-7]</b></dt> 
<dd>Set the full mode for the pty per standard *nix semantics, modified by umask as the above mode operations are.</dd> 
<dt><b>owner=&lt;name&gt;</b></dt> 
<dd>Set the owner of the slave pty to the given user.</dd> 
<dt><b>group=&lt;name&gt;</b></dt> 
<dd>Set the group of the slave pty to the given group.</dd> 
<dt><b>user=&lt;name&gt;</b></dt> 
<dd>Windows only, create the process under the given user instead of the calling process' user. This generally required special privileges.</dd> 
<dt><b>passwd=&lt;name&gt;</b></dt> 
<dd>Windows only, user must be specified to use. Log on the user with the given password. If a password is not given, an S4U logon will be attempted, but that may not work so well as some things are missing from the access token of the user. <p>NOTE: There are significant security issues with passing a password this way. You must use proper password handling. <b>module=&lt;name&gt;</b> Windows only, user must be specified to use. Create the new user token with the given module. If not specified, &quot;gensio&quot; is used.</p> </dd>
</dl> <h3>Remote Address String</h3>
<p>The remote address string the program and arguments run on the pty. The argiuments will be a set of quoted strings with a space between each string, one for each argument, with '&quot;' around each argument, each '&quot;' in the string converted to '\&quot;' and each '\' in the string converted to '\\'.</p> <h3>Remote Address</h3>
<p>The address is a pointer to an integer, the ptym file descriptor is returned. addrlen must be set to sizeof(int) when passed in.</p> <h3>Local Address String</h3>
<p>This returns the device of the pty, generally /dev/pts/&lt;n&gt;. This is useful for pty gensios with no program, it allows you to get the value for the other end to connect to. Note that if you close and re-open a pty gensio, you may be a different local address string.</p> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const char * const args[]&quot;.</p> <h2>msgdelim</h2>
<p>accepter = <b>msgdelim[(options)]</b> <br/> connecting = <b>msgdelim[(options)]</b></p>
<p>A message delimiter converts an unreliable stream (like a serial port) into an unreliable packet interface. This is primarily to allow a reliable packet interface like relpkt to run on top of a serial port. It does not support streaming of data, so it's not very useful by itself.</p>
<p>Messages are delimited with a start of message and end of message and have a CRC16 on the end of them.</p>
<p>This is primarily for use on serial ports and other streams that can munge up the data. Use the mux gensio for TCP and such.</p>
<p>The default buffer size is 128 bytes, which is ok for a reasonably fast serial port interface.</p> <h3>Options</h3>
<p>In addition to readbuf, the msgdelim gensio takes the following options:</p>
<dl> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>set the size of the write buffer.</dd> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>crc[=on|off]</b></dt> 
<dd>Enable/disable the CRC at the end of the packet. Useful if you are running over a reliable protocol, and especially for testing relpkt so you can fuzz it and bypass the crc errors.</dd>
</dl> <h2>relpkt</h2>
<p>accepter = <b>relpkt[(options)]</b> <br/> connecting = <b>relpkt[(options)]</b></p>
<p>Converts an unreliable packet interface (currently only UDP and msgdelim) into a reliable packet interface. This lets you have a reliable connection over a serial port (with msgdelim) or UDP.</p>
<p>Note that UDP is not recommended, it doesn't handle flow control and such in a friendly manner.</p>
<p>relpkt is unusual in dealing with clients and servers. The protocol is symmetric, for the most part, you can start two clients and they will connect to each other, if they are started relatively close in time to avoid one timing out. A relpkt server will simply wait forever for an incoming connection on an open.</p>
<p>relpkt does not support readbuf. It supports the following:</p>
<dl> 
<dt><b>max_pktsize=&lt;n&gt;</b></dt> 
<dd>Sets the maximum size of a packet. This may be reduced by the remote end, but will never be exceeded. This must be at least 5 bytes shorter than the maximum packet size of the interface below it. This defaults to 123 (msgdelim max packet size - 5). If run over UDP, this should probably be increased for performance.</dd> 
<dt><b>max_packets=&lt;n&gt;</b></dt> 
<dd>Sets the maximum number of outstanding packets. This may be reduced by the remote end, but will never be exceeded.</dd> 
<dt><b>mode=client|server</b></dt> 
<dd>By default a relpkt is a server on an accepter and a client on a connecter. See the discussion above on clients and servers.</dd> 
<dt><b>timeout=&lt;gtime&gt;</b></dt> 
<dd>Specify the time for a timeout. If relpkt sends a message requiring an ack, it will wait this long before resending the packet. See the &quot;gtime&quot; section for more info on how to set the time. If you don't specify a time modifier, the default is in seconds. The default is one second.</dd> 
<dt><b>max_timeouts=&lt;n&gt;</b></dt> 
<dd>The maximum number of timeouts before giving up on a connection. The default is 5.</dd>
</dl> <h2>ratelimit</h2>
<p>accepter = <b>ratelimit[(options)]</b> <br/> connecting = <b>ratelimit[(options)]</b></p>
<p>Limit the transmit rate of data going through this filter gensio. A number of bytes is let through, then transmit is delayed until the given delay has passed. Receive is not currently rate limited, but that may be added in the future.</p> <h3>Options</h3>
<p>The ratelimit gensio takes the following options:</p>
<dl> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>xmit_len=&lt;n&gt;</b></dt> 
<dd>The number of bytes to allow before a delay. Note that the delay occurs after a single write succeeds, so if a single byte is written it will delay. If a write is done of more than this length, it will be limited to this length. Defaults to one.</dd> 
<dt><b>xmit_delay=&lt;gtime&gt;</b></dt> 
<dd>The amount of time to wait between writes. See the &quot;gtime&quot; section for information for this time specification. This must be supplied.</dd>
</dl> <h2>trace</h2>
<p>accepter = <b>trace[(options)]</b> <br/> connecting = <b>trace[(options)]</b></p>
<p>A transparent gensio that allows the data passing through it to be sent to a file. Useful for debugging. It can also block data in either direction.</p>
<p>Note that the trace gensio with the dir option only prints data that is accepted by the other end. So, for instance, if the trace gensio receives 100 bytes of read data, it will deliver it immediately to the gensio above it. If that only accepts 40 bytes, trace will only print 40 bytes and will only accept 40 bytes from the gensio below it. Same for sent data. If you want to se the data before delivery to the gensio/user above/below, use the b4dir option, but remember all the data may not be accepted. You can use dir and b4dir at the same time.</p> <h3>Options</h3>
<p>trace does not support readbuf. It supports the following options:</p>
<dl> 
<dt><b>dir=none|read|write|both</b></dt> 
<dd>Sets what data is traced. &quot;none&quot; means no data is traced (the default), &quot;read&quot; traces data flowing up the gensio stack (read by the parent), write traces data flowing down the gensio stack (written by the parent), and &quot;both&quot; traces reads and writes.</dd> 
<dt><b>b4dir=none|read|write|both</b></dt> 
<dd>Like dir, but traces the data before the handler is called with all the data presented to the output. All the data may not be accepted, as mentioned above, but it will let you see the data before the handler in case that's useful.</dd> 
<dt><b>block=none|read|write|both</b></dt> 
<dd>Blocks data in one or both directions. &quot;none&quot; means data flows both directions (the default), &quot;read&quot; means data flowing up the gensio stack is discarded, write means data flowing down the gensio stack is discarded, and &quot;both&quot; discards both reads and writes. Data that is discarded is not traced.</dd> 
<dt><b>raw[=yes|no]</b></dt> 
<dd>If set, traced data will be written as raw bytes. If not set, traced data will be written in human-readable form.</dd> 
<dt><b>file=&lt;filename&gt;</b></dt> 
<dd>The filename to write trace data to. If not supplied, tracing is disabled. Note that unless <b>delold</b> is specified, the file is opened append, so it will add new trace data onto the end of an existing file.</dd> 
<dt><b>stderr[=yes|no]</b></dt> 
<dd>Send the trace output to standard error. Overrides file.</dd> 
<dt><b>stdout[=yes|no]</b></dt> 
<dd>Send the trace output to standard output. Overrides file and stderr.</dd> 
<dt><b>delold[=yes|no]</b></dt> 
<dd>Delete the old data in the file instead of appending to the file.</dd>
</dl> <h2>perf</h2>
<p>accepter = <b>perf[(options)]</b> <br/> connecting = <b>perf[(options)]</b></p>
<p>A gensio for measuring throughput for a connection. This allows the performance of a connection to be measured. It does not pass any data through. Instead, it writes raw data to the lower layer (if <b>write_len</b> is set) and reads data from the lower layer, counting the bytes and measuring the time.</p>
<p>To the upper layer, perf prints out statistics about the data transfer. It prints out the number of bytes written and read each second, and at the end it prints a total.</p>
<p>If <b>write_len</b> and/or <b>expect_len</b> is non-zero, then the filter will return GE_REMCLOSE when it runs out of write data and has received all expected data. If both are zero, the connection will not be closed by the gensio.</p> <h3>Options</h3>
<p>perf does not support readbuf. It supports the following options:</p>
<dl> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>Sets the size of the buffer to write to the child gensio. Each write will be this size. This defaults to zero.</dd> 
<dt><b>write_len=&lt;n&gt;</b></dt> 
<dd>The number of bytes to write.</dd> 
<dt><b>expect_len=&lt;n&gt;</b></dt> 
<dd>The number of bytes to expect from the other end.</dd>
</dl> <h2>conacc</h2>
<p>accepter = <b>conacc[(options)],&lt;gensio string&gt;</b></p>
<p><b>conacc</b> is a gensio accepter that takes a gensio as a child. When the accepter is started, it opens the child gensio. When the child gensio finishes the open, it reports a new child for the accepter. The reported gensio can be used normally.</p>
<p>When the gensio is closed, when the close completes the accepter will attempt to re-open the gensio immediately and will disable itself if the connect fails, unless retry-time is set. This means that if the gensio has some sort of random address (like a pty or a tcp address with the port set to zero) you can get a different address for the re-opened gensio. So you must refetch the local address or local port in this case.</p> <h3>Options</h3>
<p>The readbuf option is not accepted.</p>
<dl> 
<dt><b>retry-time=&lt;gtime&gt;</b></dt> 
<dd>Instead of restarting a closed connection immediately, this will cause a delay between the close and the re-open. Also, if the connect fails, it will not disable itself, it will wait another retry-time period and try the connect again. See the section on gtime above. The unit defaults to milliseconds. The default value is zero.</dd>
</dl> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const char *&quot;. That is the specification of the gensio below it.</p> <h2>mdns</h2>
<p>connecting = <b>mdns[(options)][,&lt;name&gt;]</b></p>
<p>This gensio uses mDNS to find a service and then attempts to connect to it. This can be convenient, it finds the connection type, address, and port for you, automatically adds telnet and rfc2217 if it's available. The mDNS name can be set as an option or as the string after the comma show above.</p>
<p>The name, type, host, and domain strings can be wildcarded in various ways. See &quot;STRING VALUES FOR WATCHES&quot; in gensio_mdns(3) for details.</p> <h3>Options</h3>
<p>The readbuf option is accepted, but if it is not specified the default value for readbuf will be taken for the sub-gensio is taken. In addition to readbuf, the mdns gensio takes the following options:</p>
<dl> 
<dt><b>nostack[=true|false]</b></dt> 
<dd>By default the mdns gensio will attempt to use the &quot;gensiostack&quot; text string from the mDNS service. If you don't want it to do this, setting this option will turn it off.</dd> 
<dt><b>ignore-v6-link-local[=true|false]</b></dt> 
<dd>Ignore IPv6 link local addresses, ones starting with &quot;fe80:&quot;. They cause problems on some systems.</dd> 
<dt><b>mdnstimeout=&lt;gtime&gt;</b></dt> 
<dd>Set the amount of time to wait for mdns to find the item. See the &quot;gtime&quot; section for more info on how to set the time. The default unit is milliseconds, default time is 1 second. The default setting for mdnstimeout is not a gtime, it is in integer in milliseconds. You may also use &quot;timeout&quot; instead of &quot;mdnstimeout&quot;, but not in the default.</dd> 
<dt><b>name=&lt;mdnsstr&gt;</b></dt> 
<dd>Set the mdns name to search for. You generally want to set this, otherwise you will get the first thing that comes up from the search.</dd> 
<dt><b>type=&lt;mdnsstr&gt;</b></dt> 
<dd>Set the mdns type to search for.</dd> 
<dt><b>domain=&lt;mdnsstr&gt;</b></dt> 
<dd>Set the mdns domain to search for. You generally don't use this.</dd> 
<dt><b>host=&lt;mdnsstr&gt;</b></dt> 
<dd>Set the mdns host to search for. You generally don't use this.</dd> 
<dt><b>interface=&lt;num&gt;</b></dt> 
<dd>Set the network interface number to search on. The default is -1, which means all interfaces.</dd> 
<dt><b>nettype=unspec|ipv4|ipv6</b></dt> 
<dd>The network type to search for. unspec means any type, otherwise you can choose to limit it to ipv4 and ipv6.</dd> 
<dt><b>nodelay[=true|false]</b></dt> 
<dd>Sets nodelay on the socket. This will be ignored for udp. Note that the default value for mdns is ignored, if you don't set it here it will take the default value for the sub-gensio that gets chosen. <b>laddr=&lt;addr&gt;</b> An address specification to bind to on the local socket to set the local address.</dd>
</dl> <h3>Direct Allocation</h3>
<p>Allocated as a terminal gensio with gdata as a &quot;const char *&quot;. That is the specification of the mdns as a string.</p> <h2>kiss</h2>
<p>accepter = <b>kiss[(options)]</b> <br/> connecting = <b>kiss[(options)]</b></p>
<p>A gensio that implements the KISS amateur radio protocol for transferring data between a TNC and AX25. See http://www.ax25.net/kiss.aspx for details. It contains a number of tunable parameters, you probably shouldn't mess with most of them.</p>
<p>This is a normal packet-oriented interface.</p>
<p>KISS supports multiple TNCs underneath it. To write to a specific TNC, you must use the auxdata string &quot;tnc:&lt;n&gt;&quot; when writing. If you don't set that, the TNC is assumed to be zero. On reading, &quot;tnc:&lt;n&gt;&quot; will always be in one of the auxdata fields. You shouldn't set a TNC larger than the configured number of TNCs.</p>
<p>There is a 8-bit protocol field in the AX25 frame call the PID. This is not passed in the data, it is also in the auxdata with the format &quot;pid:&lt;n&gt;&quot;. And to set the pid, pass it in the auxdata on write. If you don't set the pid, it defaults to 240 (0xf0).</p>
 <h3>Options</h3>
<p>kiss supports the following options:</p>
<dl> 
<dt><b>readbuf=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be read from the TNC. Defaults to 256.</dd> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be written to the TNC. Defaults to 256.</dd> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>tncs=&lt;n&gt;</b></dt> 
<dd>The number of supported TNCs. Defaults to 1.</dd> 
<dt><b>server[=yes|no]</b></dt> 
<dd>Is this a KISS server or client. A client will set the tunable parameters on the TNC. A server is expected to be a TNC, but this isn't fully implemented yet as you can't get the tunable parameters.</dd> 
<dt><b>setupstr=&lt;string&gt;</b></dt> 
<dd>Send the given string at startup to set up the device.</dd> 
<dt><b>setup-delay=&lt;n milliseconds&gt;</b></dt> 
<dd>Wait for the given number of milliseconds after sending the setup string before continuing operation.</dd> 
<dt><b>d710[=yes|no]</b></dt> 
<dd>If set to yes or just &quot;d710&quot; is given, set the setupstr to a value for the Kenwood D710 radio. This is the same as doing: setupstr='xflow on\rhbaud 1200\rkiss on\rrestart\r'</dd> 
<dt><b>d710-9600[=yes|no]</b></dt> 
<dd>If set to yes or just &quot;d710-9600&quot; is given, set the setupstr to a value for the Kenwood D710 radio at 9600 bps. This is the same as doing: setupstr='xflow on\rhbaud 9600\rkiss on\rrestart\r'</dd> 
<dt><b>txdelay=&lt;n&gt;</b></dt> 
<dd>The KISS txdelay parameter, in milliseconds, rounded to the nearest power of ten. The maximum values is 2550. Default is 50ms.</dd> 
<dt><b>persist=&lt;n&gt;</b></dt> 
<dd>The KISS &quot;P&quot; parameter, ranging from 0-255. I don't know what this means, the spec isn't clear. You'll have to figure it out on your own. Default is 63.</dd> 
<dt><b>slottime=&lt;n&gt;</b></dt> 
<dd>The KISS slot time parameter, in milliseconds, rounded to the nearest power of 10. The maximum value is 2550ms, the default is 100ms.</dd> 
<dt><b>fullduplex[=yes|no]</b></dt> 
<dd>Set's full duplex on the connection.</dd> 
<dt><b>sethardware=&lt;n&gt;</b></dt> 
<dd>A hardware-specific control value ranging from 0-255. It's meaning depends on the hardware. By default it is not set.</dd>
</dl> <h2>ax25</h2>
<p>accepter = <b>ax25[(options)]</b> <br/> connecting = <b>ax25[(options)]</b></p>
<p>A gensio that implements the AX25 amateur radio protocol for transferring data. You would generally run this on top of a KISS gensio. See http://www.ax25.net for details.</p>
<p>This is a normal packet-oriented interface.</p>
<p>It is also a channel-based implementation. Each AX25 connection to a remote system is implemented as a channel. You can also have an unconnected channel if you want to just receive UI frames.</p>
<p>There is no server/client setting on an ax25 gensio. The protocol is symmetric, so it's not necessary. An ax25 accepter will take the first connection that comes in and deliver it as a gensio, but after that there's really no difference.</p>
<p>When running as an accepter, incoming connections will be delivered as new connections, not new channels. This allows you to use an ax25 gensio more naturally underneath a server without having to know about ax25 in the code. For instance, to create a simple AX25 server that reflects all incoming data, you could create a reflector:</p>
<dl> 
 
<dd>greflector -t kiss,tcp,1234</dd>
</dl>
<p>then you could create the server:</p>
<dl> 
 
<dd>gensiot -i 'echo' --server -a \ <br/> 'ax25(laddr=test-1),conacc,kiss,tcp,localhost,1234'</dd>
</dl>
<p>then you could connect to it:</p>
<dl> 
 
<dd>gensiot 'ax25(laddr=test-2,addr=&quot;0,test-1,test-2&quot;),kiss,tcp,localhost,1234'</dd>
</dl>
<p>So to use this, allocate an ax25 gensio. If you want to make a connection, you must set the addr to a destination address. By default the laddr will be set from the addr if the addr is supplied. If you just want UI frames, you don't need to set an address (more on that later). Then you open the gensio. An ax25 gensio without an address will just open immediately and start receiving UI packets as directed. With an addr set, it will attempt to make a connection. Once that is up (or fails), the open callback is called.</p> <h3>AX25 Addresses</h3>
<p>A gensio AX25 address string is in the form:</p>
<dl> 
 
<dd>[ax25:]tncport,dest[:c|r],src[:c|r][,extra1[:h] <br/> [,extra2[:h][..]]]</dd>
</dl>
<p><b>tncport</b> is a number from 0-15 specifying which TNC to use. <b>dest</b> and <b>src</b> and subaddresses specifying the destination and source addresses. Note that the source address better match an laddr, or the connection won't work. <b>extra</b> fields are also subaddresses. These are used for routing (a function that is deprecated and no longer use) and by APRS for it's own purposes, see the APRS spec for details. The <b>c, r,</b> and <b>h</b> values are bits in the address that you generally don't care about, except for the <b>h</b> field for APRS.</p>
<p>Subaddresses are in the form</p>
<dl> 
 
<dd>callsign-n</dd>
</dl>
<p>where <b>callsign</b> is a set of alphanumeric digits (a-zA-Z0-9) and <b>n</b> is a number 0-15. Lower case digits are converted to upper case in the address and not converted back on receipt.</p> <h3>Handling unconnected packets (UI frames)</h3>
<p>To receive UI frames, you must enable the <b>GENSIO_CONTROL_ENABLE_OOB</b> control on the gensio. If you set the value to 1, you will receive UI frames where the destination matches one of your laddrs. If you set it to 2, you will receive all UI frames (promiscuous mode). 0 disables receipt of UI frames.</p>
<p>UI frames are reported with the &quot;oob&quot; in the auxdata, like out of band data. Note that you must completely handle all the UI frame in the call. If you don't consume all the data, it will not be called again.</p>
<p>You can have a channel that receives both connected data and UI frames, but you would generally have a separate channel with no addr set for receiving UI frames. If you don't set the laddr field, that channel can only be used for promiscuous mode.</p>
<p>On received packets, the auxdata will contain a field starting with &quot;addr:&quot; and the rest is the gensio AX25 address in the packet. When sending a UI frame, you must set &quot;oob&quot; and &quot;addr:&quot; fields in the auxdata, with a valid address in the &quot;addr:&quot; field.</p> <h3>Raw Data</h3>
<p>If you set the raw option, raw data will be reported in the read callback as explained by the option docs. If you set a &quot;raw&quot; auxdata when writing to the channel, it will send the raw data you give. A CRC will be added, but nothing else.</p> <h3>Options</h3>
<p>Option values for channels are all inherited from the options used to create the first channel, except for addr (which must be supplied for each channel if you care) and laddr (which is only used on the first channel. ax25 supports the following options:</p>
<dl> 
<dt><b>readbuf=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be read. Defaults to 256.</dd> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be written. Defaults to 256.</dd> 
<dt><b>readwindow=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be received and unacked. Defaults to 7 for extended and 4 for non-extended.</dd> 
<dt><b>writewindow=&lt;n&gt;</b></dt> 
<dd>Sets the maximum number of packets that can be sent unacked to the remote side. Defaults to 7 for extended and 4 for non-extended.</dd> 
<dt><b>extended=&lt;n&gt;</b></dt> 
<dd>Set the extended mode. Setting it to 1 will enable 7-bit sequence numbers, the connection will first attempt to use 7-bit sequence number. If that fails, it will fall back to 3-bit sequence numbers. <p>Setting the value to 2 will enable a non-standard operation that will add parameter negotiation to the connection startup. Setting the readbuf, writebuf, readwindow, and writewindow without extended=2 really isn't very useful as without the negotiation it will be forced to fall back to the defaults. If extended=2 fails, it will fall back to extended=1.</p> </dd> 
<dt><b>laddr=&lt;subaddr&gt;[;&lt;subaddr[...]]</b></dt> 
<dd>Set the addresses the ax25 gensio will receive connections. Except for UI frames and raw mode, the destination of a packet must match one of these addresses to be handled. This can only be set on the accepter or on the first connection and applies to all channels. <p>These can also be added and removed with the GENSIO_CONTROL_ADD_LADDR and GENSIO_CONTROL_DEL_LADDR controls.</p> </dd> 
<dt><b>uiaddr=&lt;subaddr&gt;[;&lt;subaddr[...]]</b></dt> 
<dd>Set the addresses for the channel that will receive UI addresses. If not in promisuous UI mode, it will only receive UI frames sent to addresses in this list. These can also be added with controls. <p>These can also be added and removed with the GENSIO_CONTROL_ADD_MCAST and GENSIO_CONTROL_DEL_MCAST controls.</p> </dd> 
<dt><b>addr=&lt;ax25addr&gt;</b></dt> 
<dd>Set the address of the remote end of the connection. Packets will be sent to this address.</dd> 
<dt><b>crc[=yes|no]</b></dt> 
<dd>Enable CRC checking. Default is off.</dd> 
<dt><b>ign_emb_ua[=yes|no]</b></dt> 
<dd>Some AX.25 stacks do not properly reset themselves when they get a second SABM (due to a timeout) but they still send a UA. If you are getting errors about receiving a UA while connected and the connection hangs, try enabling this option.</dd> 
<dt><b>srt=&lt;n&gt;</b></dt> 
<dd>The initial smoothed round trip time for the connection, in milliseconds. See the spec for details, you probably don't need to mess with it. Note that this value you set here is multiplied by the number of digipeaters between the source and the destination for the actual value. Defaults to 1500.</dd> 
<dt><b>t2=&lt;n&gt;</b></dt> 
<dd>The timer 2 value for the connection, in milliseconds. See the spec for details, you probably don't need to mess with it. Defaults to 2 seconds.</dd> 
<dt><b>t3=&lt;n&gt;</b></dt> 
<dd>The timer 3 value for the connection, in milliseconds. See the spec for details, you probably don't need to mess with it. Defaults to 300 seconds.</dd> 
<dt><b>retries=&lt;n&gt;</b></dt> 
<dd>Number of retries on a send before giving up and dropping the connection. See the spec for details, you probably don't need to mess with it. Defaults to 10.</dd> 
<dt><b>heard[=yes|no]</b></dt> 
<dd>When any packet is heard from the TNC, report the address on the read callback. There will be no data, and &quot;oob&quot;, &quot;heard&quot;, and &quot;addr:&quot; fields will be in the auxdata. Note that if you disable read, any heard reports that come in will be dropped and not reported. Any UI packets reported will not be reported as heard packets, you have all the information you need in the UI report.</dd> 
<dt><b>raw[=yes|no]</b></dt> 
<dd>When any packet is heard from the TNC, report the raw data in the read callback. This is the full packet, including the address, but without the CRC. &quot;oob&quot; and &quot;raw&quot; fields will be in the auxdata. Note that if you disable read, any raw reports that come in will be dropped and not reported.</dd>
</dl> <h2>xlt</h2>
<p>accepter = <b>xlt[(options)]</b> <br/> connecting = <b>xlt[(options)]</b></p>
<p>A gensio that translates characters. This is primarily for translating line feeds and carraige returns, but may eventually be extended to do string substitutions and such.</p>
<p>The readbuf option is not available in this gensio.</p> <h3>Options</h3>
<dl> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>in=&lt;n&gt;:&lt;m&gt;</b></dt> 
<dd>Translate character n (a number, 0xnn for hex, 0nnn for octal, or nn for decimal) to character m on data read from the gensio.</dd> 
<dt><b>out=&lt;n&gt;:&lt;m&gt;</b></dt> 
<dd>Like in, but translate character n to character m on data written to the gensio.</dd> 
<dt><b>nlcr</b></dt> 
<dd>Translate new lines to carraige returns on data read from the gensio, and carraige returns to new lines on data written to the gensio.</dd> 
<dt><b>crnl</b></dt> 
<dd>Translate carraige returns to new lines on data read from the gensio, and new lines to carraige returns on data written to the gensio.</dd>
</dl> <h2>keepopen</h2>
<p>connecting = <b>keepopen[(options)]</b></p>
<p>A filter gensio that makes it appear to the user that the gensios below it are always open. If the gensio below it goes away, this will attempt to re-open it periodically.</p>
<p>The readbuf option is not available in this gensio.</p> <h3>Options</h3>
<dl> 
<dt><b>retry-time=&lt;gtime&gt;</b></dt> 
<dd>Set the retry interval. See the section on gtime for detail on this. Defaults to milliseconds it no unit given. The default is 1 second.</dd> 
<dt><b>discard-badwrites[=yes|no]</b></dt> 
<dd>Normally this gensio will flow-control the upper layer when the lower gensio is not open. If you enable this, it will just throw write data away if the lower gensio is not open.</dd>
</dl> <h2>script</h2>
<p>connecting = <b>script[(options)]</b> accepting = <b>script[(options)]</b></p>
<p>A filter gensio that allows an external program to interact with the child gensio before reporting that it is open. The external program runs with its stdio connected to the child of this gensio, so writes from the external program get written to the child and reads from the child get written to the external program's stdin. If the program returns without error, the open for this gensio succeeds. If the program returns an error, GE_LOCALCLOSED is reported as an open error.</p>
<p>The readbuf option is not available in this gensio.</p> <h3>Options</h3>
<dl> 
<dt><b>script=&lt;string&gt;</b></dt> 
<dd>Run the program given in the string as the external program. This is equivalent to doing: gensio=stdio(noredir-stderr),&lt;string&gt;, it just a shortcut.</dd> 
<dt><b>gensio=&lt;string&gt;</b></dt> 
<dd>Instead of running a program, run the given gensio. When the gensio closes, handle an error. If the gensio supported getting an error code, that is done.</dd>
</dl> <h2>sound</h2>
<p>connecting = <b>sound[(options)],&lt;device&gt;</b></p>
<p>The sound gensio provides access to sound devices on the platform. It's an unusual gensio in many respects. It's not terribly useful for normal streaming operation. It is a streaming operation, though, so it still fits. But to avoid underruns and overruns, the stream has to be continuously supplied or consumed.</p>
<p>The stream consists of bytes of binary data in the host's byte order. If the low-level sound interface uses a different byte order, it is converted to the host's order in the gensio. The gensio can also convert data types. If you ask for a float format and the low level driver can only do integers, the gensio will convert for you. Each data item (byte, int16, etc) is called a sample. So the driver has a user format (what the user sees) and a PCM format (what the driver uses).</p>
<p>A stream has a number of channels, at least one. Stereo, for instance, has two channels. A frame consists of samples for all channels. Frames are always interleaved; the individual channels appear as successive data items in the stream. So in stereo, sample1 is channel 1 in the first frame, sample2 is channel 2 in the first frame, sample 3 is channel 1 in the second frame, etc.</p>
<p>A buffer is a set of frames. A buffers's size is specified in frames, not bytes. Reads are always provided in buffer size chunks. If you do not comsume all the data in a buffer, it will give you the rest of the buffer the next read, until the buffer is consumed. Writes can be written in any size, but it's generally most efficient to always write buffer sized chunks.</p>
<p>A number of buffers can also be specified. You generally want a large enough number that data can be smoothly written into the device without delay if the program lags a bit, but too large and you end up with lag if you want to change the data being written..</p>
<p>A sound gensio may have input, output, or both. You specify which you want by setting the number of channels to a non-zero value. Most of the parameters can be prefixed with &quot;in&quot; or &quot;out&quot; to specify that the parameter only applies to the input and output device. If you don't have that prefix, it will apply to both the input and output. Note that the input and output streams are completely independent; they can have different type, format, rates, etc.</p>
<p>Different sound interfaces are available on platforms. For Linux, alsa and file interfaces are available, and possibly portaudio, depending on how it is compiled. On Windows, win and file interfaces are available and possibly portaudio. On Macos portaudio and file are available.</p>
<p>The device is specified on the command line. The name is system-dependent. For alsa, the name must match exactly the first line of the output of the aplay/gsound list. You can use &quot;aplay -L&quot; or &quot;arecord -L&quot; to list input and output devices available. Or you can use the &quot;gsound -L&quot; program.</p>
<p>For Windows and portaudio, the name just has to match part of the device's name. Windows names always start with a number. So, for instance, if the output of &quot;gsound -L&quot; on your windows platform is:</p>
<dl> 
 
<dd>0:Microphone (Realtek(R) Audio) input,inchans=2 <br/> 0:Speakers (Realtek(R) Audio) output,outchans=2</dd>
</dl>
<p>The numbers at the beginning are subject to change, so it's better to use part of the name like &quot;Realtek&quot;, which will match both input and output. It will not select an output-only device for input or an input-only device for output.</p>
<p>On MacOS with portaudio you might see:</p>
<dl> 
 
<dd>0:USB Audio CODEC output,outchans=2 <br/> 1:USB Audio CODEC input,inchans=2 <br/> 2:Mac mini Speakers output,outchans=2 where you could use &quot;USB Audio&quot; for the name. <p>For file type, the device name is a filename; data is streamed to/from the file in the PCM format. If the filename is &quot;-&quot;, then stdio is used instead of opening a file.</p> <p>The readbuf option is not available in this gensio, obviously.</p> </dd>
</dl> <h3>Options</h3>
<dl> 
<dt><b>&lt;samplerate&gt;-&lt;channels&gt;-&lt;format&gt;</b></dt> 
<dd>For simple applications, the sound gensio takes a compact and simple format as an option. It specifies those things for both the input and output channel. So, for instance, &quot;sound(44100-2-float)&quot; would be CD-rate two channel using floating point numbers.</dd> 
<dt><b>list[=yes|no]</b></dt> 
<dd>Instead of opening a sound device, the gensio will provide data about the various sound interfaces available. Every other option but &quot;type&quot; is ignored. If &quot;type&quot; is supplied, list the interfaces for that type. If &quot;type&quot; is not supplied, list the interfaces for the default one. <p>The data will be a string with each interfaces separated by a newline. There will be an interface name, a tab, and the interface specification.</p> </dd> 
<dt><b>outdev=&lt;str&gt;</b></dt> 
<dd>If the output device has a different name than the input device, it must be specified separately.</dd> 
<dt><b>inbufsize=&lt;n&gt;, outbufsize=&lt;n&gt;, bufsize=&lt;n&gt;</b></dt> 
<dd>Specify the buffer size, in samples. This defaults to 1024.</dd> 
<dt><b>innbufs=&lt;n&gt;, outnbufs=&lt;n&gt;, nbufs=&lt;n&gt;</b></dt> 
<dd>Specify the number of buffers to use. This may or may not be used depending on the interface type. It's ignored for file, for instance. Defaults to 100.</dd> 
<dt><b>chans=&lt;n&gt;, inchans=&lt;n&gt;, outchans=&lt;n&gt;</b></dt> 
<dd>Set the number of input and output channels. One of these must be specified, if you say <b>chans</b> it will set both the input and output number of channels. If you only specify in or out, the other is not enabled.</dd> 
<dt><b>inrate=&lt;n&gt;, outrate=&lt;n&gt;, rate=&lt;n&gt;</b></dt> 
<dd>The sample rate, in samples per second. Common ones are 44100 (CD), 48000 (DAT).</dd> 
<dt><b>inhwrateonly=&lt;n&gt;, outhwrateonly=&lt;n&gt;, hwrateonly=&lt;n&gt;</b></dt> 
<dd>Only allow hardware-supported sample rates. Only supported by ALSA.</dd> 
<dt><b>intype=&lt;n&gt;, outtype=&lt;n&gt;, type=&lt;n&gt;</b></dt> 
<dd>Set the interface type. Must be &quot;alsa&quot; (Linux only), &quot;win&quot; (Windows only), &quot;portaudio&quot; (MacOS, generally) or &quot;file&quot;. If not set, this default to alsa on Linux, win on Windows, and portaudio no Macos.</dd> 
<dt><b>informat=&lt;n&gt;, outformat=&lt;n&gt;, format=&lt;n&gt;</b></dt> 
<dd>Set the type of data to supply to the user. This is one of: float64, float, s32, s32, s16, or s8. User samples are always signed and either floating point or integer. Floating point is normalized from -1.0 to 1.0. You must specify this.</dd> 
<dt><b>inpformat=&lt;n&gt;, outpformat=&lt;n&gt;, pformat=&lt;n&gt;</b></dt> 
<dd>The data format on the PCM size. You have all the data formats specified for format above. The integer ones can be prefixed with &quot;u&quot; instead of &quot;s&quot; to make them unsigned (like u16), and all may be suffixed with &quot;le&quot; or &quot;be&quot; to make them little or big endian (like float64_le). If you do not specify this, the gensio will attempt the same format as the user format. If that doesn't work, it will attempt to pick the best matching format and convert.</dd>
</dl> <h2>afskmdm</h2>
<p>connecting = <b>afskmcm[(options)]</b></p>
<p>A filter gensio that sits on top of the sound gensio and implements an Audio Frequency Shift Keying modem, like is used on AX.25 amateur radio. It must sit on top of a sound gensio. Or, more accurately a gensio that implements the GENSIO_CONTROL_IN_BUFSIZE, GENSIO_CONTROL_OUT_BUFSIZE, GENSIO_CONTROL_IN_FORMAT, and GENSIO_CONTROL_OUT_FORMAT controls.</p>
<p>Note that the sound gensio must supply a float user format.</p> <h3>Keying the Transmitter</h3>
<p>By default, <b>afskmcm</b> will not do anything specific to turn the transmitter on and off. In this case the keying must be VOX, like a SignaLink.</p>
<p>If you need some other way to key the transmitter, afskmcm provide a <b>key</b> option. This create a gensio that is used to turn the transmitter on and off. Different types of keying options exist, specified by <b>keytype.</b></p>
<p>If keytype is <b>rw,</b> which is the default, then it will open the key gensio and send the <b>keyon</b> string and the <b>keyoff</b> string for this purpose.</p>
<p>If keytype is one of <b>rts, rtsinv, dts, dtsinv</b> then it will open the key gensio as a serial device and set the RTS/DTR lines appropriately. The &quot;inv&quot; options mean that setting the line &quot;on&quot; will turn off the transmitter, setting it &quot;off&quot; will enable the transmitter.</p>
<p>You could do</p>
<dl> 
 
<dd>keytype=rts,key=&quot;serialdev,/dev/serial/by-path/pci-0000:00:14.0-usb-0:4.4.2.4.2:1.0-port0&quot;</dd>
</dl>
<p>to set up an RTS-base serial control on a port.</p>
<p>There is a cm108 soundcard GPIO gensio available. See that gensio for details, but you would generally do something like:</p>
<dl> 
 
<dd>keytype=cm108</dd>
</dl>
<p>and this gensio will fetch the sound card identifier from the sound device and use the cm108gpio gensio to key the device. If you have some special setup where the default won't work, you can use</p>
<dl> 
 
<dd>keytype=rw,key=&quot;cm108gpio,&lt;dev&gt;&quot;</dd>
</dl>
<p>See the cm108gpio gensio docs for details.</p>
<p>If you need something more sophisicated, you could create your own program to do the keying and add:</p>
<dl> 
 
<dd>key=&quot;stdio,mykeyprog --parm1 --parm2&quot;,keyon=&quot;1&quot;,keyoff=&quot;0&quot;</dd>
</dl>
<p>to your <b>afskmdm</b> option and it would run the mykeyprog program when opened. When it needed to transmit, it would write a &quot;1&quot; (no newline or anything sent) to the stdin of the program. When the transmission was complete, it would write a &quot;0&quot;. Not numbers, these are &quot;0&quot; and &quot;1&quot; characters.</p>
<p>If you program sends output to stderr, you probably want to add stderr-to-stdout to the stdin so the stderr buffers doesn't fill up and block the program. Then stderr data will be ignored.</p>
<p>You can use rigctld with this. I have the following rigctld setup on my system:</p>
<dl> 
 
<dd>rigctld -m 1022 -r /dev/ttyUSB0 -s 4800 -P CM108 -p /dev/hidraw1</dd>
</dl>
<p>And I use the following in my configuration:</p>
<dl> 
 
<dd>afskmdm(key=&quot;tcp,localhost,4532&quot;,keyon=&quot;T 1\n&quot;,keyoff=&quot;T 0\n&quot;)</dd>
</dl>
<p>You have to be careful of the quoting here, as the key specification must be in quotes because it will have commas. Notice the use of &quot;\n&quot; in the strings for a new line. Normal C &quot;\&quot; escape sequences are handled. Also, since the defaults for <b>keyon</b> and <b>keyoff</b> are what's given above, you don't have to specify those here.</p>
<p>Anything read in from the key gensio is ignored.</p> <h3>Options</h3>
<dl> 
<dt><b>readbuf=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be read. Defaults to 256.</dd> 
<dt><b>writebuf=&lt;n&gt;</b></dt> 
<dd>Sets the maximum packet size that can be written. Defaults to 256.</dd> 
<dt><b>drain_timeout=&lt;n&gt;</b></dt> 
<dd>See the section on Drain Timeout.</dd> 
<dt><b>nchans=&lt;n&gt;, in_nchans=&lt;n&gt;, out_nchans=&lt;n&gt;</b></dt> 
<dd>Specify how many channels are coming from/going to the sound gensio. The sound gensio interleaves the sound for multiple channels. By default this is fetched from the sound gensio.</dd> 
<dt><b>chan=&lt;n&gt;, in_chan=&lt;n&gt;, out_chan=&lt;n&gt;</b></dt> 
<dd>Which specific channel to use. One one channel is used for input sound and output sound, the others are ignored or filled with zeros. By default this is zero.</dd> 
<dt><b>out_chans=&lt;n&gt;</b></dt> 
<dd>Specify a bitmask of which channels to output sound on. The same sound will be output for all selected channel. So n=1 will only output on channel 0, n=3 will output on channels 0 and 1, etc. By default only channel 0 is output on.</dd> 
<dt><b>samplerate=&lt;n&gt;, in_samplerate=&lt;n&gt;, out_samplerate=&lt;n&gt;</b></dt> 
<dd>The sample rate, samples per second, of the data. By default this is fetched from the sound gensio.</dd> 
<dt><b>checkax25[=true|false]</b></dt> 
<dd>Check that the packet is a valid AX.25 packet, that it has valid AX25 length and address. Normally the AX.25 layer does this, but this can be used when testing without an AX.25 layer to reject bad packets. Default to false. Note that if you set <b>crc</b> to false, this option will not work.</dd> 
<dt><b>crc[=true|false]</b></dt> 
<dd>Check and send CRCs on packets. Normally you want the afskmdm code to do this, but can be useful for testing. Default to true.</dd> 
<dt><b>wmsgs=&lt;n&gt;</b></dt> 
<dd>The number of working messages at the same time. If the bit fails the certainty test (see below), for every current working message, two are created, one with each bit possibility, up to the count specified in this option. These are kept until a message is correctly received (with CRC) or the series of bits is not valid. <p>This way, if wmsg is 2^n, a message can be correctly decoded if up to n bits are wrong. So it's sort of an error correction code without a code. Defaults to 32.</p> </dd> 
<dt><b>wmsg-extra=&lt;n&gt;</b></dt> 
<dd>Sets the number of extra amplification levels for the mark and space frequencies to try. If set to 1, an extra complete detection is done with the space frequency amplified by 3db, then the mark frequency amplified by 3db. If set to 2, it will do this with3db then 6db, and so on. This can help compensate for filtering on the different frequencies. Defaults to 1.</dd> 
<dt><b>min-certainty=&lt;float&gt;</b></dt> 
<dd>A floating point number that specifies the minimum certainty above which a bit is considered good. The ratio of the signal power for the mark and space frequencies is calculated as the certainty. If that certainty is below min-certainty, it does the wmsgs procedure above. Defaults to 2.0.</dd> 
<dt><b>filttype=[fir|iir|none]</b></dt> 
<dd>A 2nd-order low-pass Butterworth IIR filter or a low-pass FIR filter is implemented on the input. This selects which filter, or no filter. The IIR filter doesn't use very much CPU, the FIR filter uses a lot of CPU at higher sample rates. This is mostly for experimentation. The default is IIR for sample rates above 30000Hz and FIR for lower sample rates. Lower sample rates don't work well with the IIR filter, but there's not much difference at higher sample rates.</dd> 
<dt><b>lpcutoff=&lt;n&gt;</b></dt> 
<dd>This sets the cutoff frequency for the input filter. Setting it to zero disables it. The default is 2500Hz.</dd> 
<dt><b>trfreq=&lt;n&gt;</b></dt> 
<dd>This sets the transition frequency width for the FIR filter. This is ignored for the IIR filter. The default is 500Hz. Smaller numbers make a sharper cutoff but result in more CPU being used.</dd> 
<dt><b>tx-preamble=&lt;n&gt;</b></dt> 
<dd>The time in milliseconds at the beginning of a message that is just flags. This lets the receiver turn on and the other end synchronize. Default is 300.</dd> 
<dt><b>tx-tail=&lt;n&gt;</b></dt> 
<dd>The time in milliseconds at the end of the message that is just flags. Default is 100.</dd> 
<dt><b>tx-predelay=&lt;n&gt;</b></dt> 
<dd>The amount of time to wait after another sender has finished sending a message before the transmit is started. Default is 500ms.</dd> 
<dt><b>volume=&lt;float&gt;</b></dt> 
<dd>Sets the transmit volume, from 0.0-1.0. Values above 1.0 will clip. Default is .75.</dd> 
<dt><b>key=&lt;gensio string&gt;</b></dt> 
 
<dt>This creates a gensio that will be used to key the transmitter on and</dt> 
<dd>off. See the discussion above on keying for more details. <b>keytype=rw|rts|rtsinv|dtr|dtrinv|cm108</b> This sets the type of keying done, per the discussion above. This is <b>rw</b> by default. <b>keyon=&lt;string&gt;, keyoff=&lt;string&gt;</b></dd> 
<dt>The strings to send to the key gensio to turn the transmitter on and</dt> 
<dd>off. For <b>keytype=rw</b> only. The default to &quot;T 10 and &quot;T 00 by default, which is what rigctld takes. <b>keybit=&lt;n&gt;</b></dd> 
<dt>This sets the bit number to use on the cm108 keytype. This is 3 by</dt> 
<dd>default. <b>full-duplex[=yes|no]</b></dd> 
<dt>Treat the read and write streams as completely independent. Transmit</dt> 
<dd>does not check if something is being received before sending, all sends just start immediately.</dd>
</dl> <h2>cm108gpio</h2>
<p>connecting = <b>cm108gpio[(options)],&lt;soundcard&gt;</b></p>
<p>This allows a GPIO on a cm108 soundcard to be controlled. Some radio sound card devices use one of these bits to key the transmitter. Any write with a '1' in it will enable the GPIO, any write with a '0' in it will disable the GPIO. There are 8 available GPIOs, ranging 1-8, most devices use 3.</p>
<p>For Linux, &lt;soundcard&gt; is the soundcard number or device name given to open the sound device, generally what's right after the &quot;:&quot;, like &quot;plughw,1,0&quot; would be &quot;1&quot;. If it was &quot;plughw,Device,0&quot;, it would be &quot;Device&quot;.</p>
<p>For Windows, &lt;soundcard&gt; is the same thing you put for the soundcard, like &quot;USB PnP Sound&quot;, or whatever &quot;gsound -L&quot; returns for your device.</p>
<p>The readbuf option is not available in this gensio.</p> <h3>Options</h3>
<dl> 
<dt><b>bit=1-8</b></dt> 
<dd>The bit number to control. The default is 3.</dd>
</dl> <h2>Forking and gensios</h2>
<p>Unlike normal file descriptors, when you fork with a gensio, you now have two unassociated copies of the gensios. So if you do operations on one, it might mess up the other. Even a close might cause issues, if you close an SSL connection, it sends data to the other end to close the connection, even if the other fork doesn't want that.</p>
<p>To avoid issues with this, you should generally first make sure that no thread is in a wait, service call, or any type of thing that would examine file descriptors or timers and act on them. This is <b>very</b> important, and you must do it <b>before</b> you fork.</p>
<p>Then after you fork, you should call:</p>
<dl> 
 
<dd>gensio_disable(io)</dd>
</dl>
<p>on all the gensios that fork is not using, then free the gensios. Don't use close, use free. Then you should call:</p>
<dl> 
 
<dd>gensio_acc_disable(acc)</dd>
</dl>
<p>on every gensio accepter that fork is not using, then free them. If a connection is in progress and has not been reported to the user, it will be disabled then closed.</p>
<p>You cannot share a gensio between two different processes. If a gensio is used in one fork, it must be disabled and closed in the other fork.</p>
<p>Another issue with forking on Linux is epoll. An epoll fd is not duplicated on a fork, both forks get the same epoll fd. If you close the epoll fd in one for, it will close it for the other. To avoid this issue, the os handler has a handle_fork() function that you must call after a fork in the new fork (not the old one). It will handle any cleanup required after the fork. Other systems may require other cleanups after a fork, so you should always call this after a fork.</p> <h2>SEE ALSO</h2>
<p>gensiot(1), <a href="/docs/linux/man/7-sctp/">sctp</a>(7), <a href="/docs/linux/man/7-udp/">udp</a>(7), <a href="/docs/linux/man/7-tcp/">tcp</a>(7), <a href="/docs/linux/man/7-unix/">unix</a>(7), gensio_open(3), gensio_close(3), gensio_control(3), gensio_set_sync(3), gensio_write(3), gensio_acc_set_sync(3), gensio_acc_control(3), gensio_os_funcs(3), str_to_gensio(3), str_to_gensio_accepter(3), gensio_set_read_callback_enable(3), gensio_err(3), gensio_mdns(3), gensio_get_type(3), gensio_acc_get_type(3), gensio_acc_set_accept_callback_enable(3), gensio_event(3), gensio_accepter_event(3), gensio_acc_shutdown(3), gensio_set_callback(3) gensio_acc_set_callback(3), gensio_add_default(3), gensio_alloc_channel(3), gensio_set_log_mask(3), gensio_acc_startup(3), gensio_acc_shutdown(3), gensio_bswap(3), gensio_atomics(3), gensio_refcount(3)</p> <h2>KNOWN PROBLEMS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
