---
title: "libreswan(7)"
name: "libreswan"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libreswan/"
description: "libreswan – Internet Key Exchange (IKE) Manager for IPsec"
---

<p>libreswan – Internet Key Exchange (IKE) Manager for IPsec</p> <h2>DESCRIPTION</h2>
<p>Libreswan is an Internet Key Exchange (IKE) manager. It consists of the Internet Key Exchange Daemon <b>pluto</b> (see <b>ipsec-pluto</b>(8)), the auxiliary command <b>ipsec</b> that provides a way to manipulate <b>pluto</b> (see <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8)), and the configuration file ipsec.conf (see <b>ipsec.conf</b>(5)). For authentication, Libreswan uses an NSS trust store containing X.509 certificates and raw private keys, or a separate file containing preshared secrets (see <b>ipsec.secrets</b>(5)).</p>
<p>Libreswan is used to negotiate and create shared Security Associations (SA) on a system that has IPsec, the secure IP protocol using the IKE protocol. The actual transmission of IPsec packets is the responsibility of the kernel. Libreswan can talk to various IPsec kernel implementations, such as the Linux XFRM and BSD KAME IPsec stacks.</p>
<p>Libreswan implements IKE version 1 (RFC 2409) and IKE version 2 (RFC 7296). IKEv1 is considered Deprecated (RFC 9395) and it is strongly recommended to migrate all existing IKEv1 configurations to IKEv2. Currently, to enable IKEv1 at all, the <i>ipsec.conf</i> section <i>config setup</i> must contain the line <i>ikev1-policy=yes</i>. The default is to not accept IKEv1 packets. Each connection configuration needs to specify to use IKEv1 as well using the keyword <i>keyexchange=ikev1</i>. Finally, libreswan must have been compiled with <i>USE_IKEv1=true</i>. While this is the currently the default, it is expected to change in the near future. Unless the peer does not support IKEv2, IKEv1 SHOULD NOT be used. Peers that do not support IKEv2 at this point are likely running on &quot;end of life&quot; software or hardware. The IKEv1 code is in maintenance mode and no new features will be considered.</p> <h3>Internet Key Exchange Protocol version 2</h3>
<p>A <i>Security Association</i> (<i>SA</i>) is an agreement between two network nodes on how to process certain traffic between them. This processing may involve encapsulation, authentication, encryption, and compression. The Internet Key Exchange Protocol (IKE) provides a standardized way to establish these associations dynamically.</p>
<p>IKE can be deployed on a network node to negotiate Security Associations for that node. These IKE implementations can only negotiate with other IKE implementations, so IKE must be on each node that is to be an endpoint of an IKE-negotiated Security Association. No other nodes need to be running IKE.</p>
<p>An IKE instance (i.e. an IKE implementation on a particular network node) communicates with other IKE instance using either UDP or TCP packets, so there must be a route between the nodes in each direction.</p>
<p>The negotiation of Security Associations requires a number of choices that involve tradeoffs between security, convenience, trust, and efficiency. These are policy issues and are normally specified to the IKE instance by the system administrator.</p>
<p>IKE deals with two kinds of Security Associations. The first part of a negotiation between IKE instances is to build an IKE SA. An IKE SA is used to establish an authenticated and private communication channel between the two IKE nodes. This communication channel is used to negotiate the actually Child SAs, which are the actual IPsec SAs. The IPsec SAs carry protected IP traffic between the systems.</p>
<p>Negotiating an IKE SA (referred to as the The Initial Exchanges) consists of at least the IKE_SA_INIT exchange to establish a private channel, and the IKE_AUTH exchange to authenticate the channel. Extensions, such as EAP and INTERMEDIATE, may add further exchanges.</p>
<p>Negotiating a Child SA requires a single CREATE_CHILD_SA exchange. As an optimization, the first Child SA's negotiation may be piggybacked on the IKE_AUTH exchange.</p>
<p>IKE negotiation can be initiated by any instance with any other instance. If both can find an agreeable set of characteristics for a Security Association, and both recognize each others authenticity, they can set up a Security Association. The standards do not specify what causes an IKE instance to initiate a negotiation.</p>
<p>In summary, an IKE instance is prepared to automate the management of Security Associations in an IPsec environment, but a number of issues are considered policy and are left in the system administrator's hands.</p> <h3>Libreswan</h3>
<p>Libreswan implements the Internet Key Exchange (both versions 1 and 2). It runs as a daemon (called <b>pluto</b>) on a network node. Currently, this network node must be a Linux, NetBSD, FreeBSD, or OpenBSD system.</p>
<p>The policy for acceptable characteristics for Security Associations are specified using the configuration file ipsec.conf (see <b>ipsec.conf</b>(5)).</p>
<p>Libreswan can be configured to authenticate its peer using shared secrets or using public and private keys (see <b>ipsec.conf</b>(5)). Shared secrets are stored in the file ipsec.secrets (see <b>ipsec.secrets</b>(5)). Public keys (for instance, X.509 certificates) are stored in either Libreswan's NSS trust store, obtained from the peer, or using DNS(SEC). Corresponding Private keys are always stored in the Libreswan's NSS trust store.</p>
<p>Libreswan initiates negotiation of a Security Association when:</p>

<p>•it is manually prodded (see <b>ipsec-up</b>(8))</p>

<p>•it is configured to negotiate on-demand and traffic flow (see <b>ipsec-route</b>(8))</p>

<p>•it is configured to negotiate from startup (see auto=up in <b>ipsec.conf</b>(5))</p>
<p><b>Libreswan</b> implements IKE SAs itself. After it has negotiated the characteristics for a Child SA (IPsec SA), it directs the kernel to install the association. If necessary, it also invokes a script to adjust any firewall or routing rules (see <b>ipsec-updown</b>(5)).</p>
<p>When Libreswan shuts down, it closes all Security Associations.</p> <h3>The updown command</h3>
<p>Whenever libreswan brings a connection up or down, it invokes the <b>updown</b> command. This command is specified either using ipsec.conf configuration file option leftupdown= or the <b>ipsec whack</b> option <b>--updown</b> option. This allows for customized control over routing and firewall manipulation.</p>
<p>The <b>updown</b> script is invoked for five different operations. The operation name, with -host, -client and -v6, appended is passed to the <b>updown</b> script using the environment variable <i>PLUTO_VERB</i> (see below) The operations, in the order they are normally invoked, are as follows:</p>
<p>prepare</p>
<p>is run before bringing up a new connection if no other connection with the same clients is up. Generally, this is useful for deleting a route that might have been set up before libreswan was started or perhaps by some agent not known to libreswan.</p>
<p>route</p>
<p>is run when bringing up a connection for a new peer client subnet (even if prepare was run). The command should install a suitable route. Routing decisions are based only on the destination (peer's client) subnet address, unlike kernel policy (SPDs) which discriminate based on source too.</p>
<p>up</p>
<p>is run when first bringing up the IPsec tunnel for a pair of client subnets. This command should install firewall rules as appropriate. It is generally a good idea to allow IKE messages (UDP port 500) travel between the hosts.</p>
<p>down</p>
<p>is run when bringing down the IPsec tunnel for a pair of client subnets. This command should delete firewall rules as appropriate. Note that there may remain some inbound IPsec SAs with these client subnets.</p>
<p>unroute</p>
<p>is run when bringing down the last connection for a particular peer client subnet. It should undo what route did.</p>
<p>The script is passed a large number of environment variables to specify what needs to be done:</p>
<p><b>PLUTO_VERB</b></p>
<p>specifies the name of the operation to be performed (prepare-host, prepare-client, prepare-host-v6, prepare-client-v6; route-host, route-client, route-host-v6, route-client-v6; up-host, up-client, up-host-v6, up-client-v6; down-host, down-client, down-host-v6, down-client-v6; unroute-host, unroute-client, unroute-host-v6, unroute-client-v6). If the address family for security gateway to security gateway communications is IPv6, then a suffix of -v6 is added to the verb.</p>
<p><b>PLUTO_CONNECTION</b></p>
<p>is the name of the connection for which we are routing.</p>
<p><b>PLUTO_NEXT_HOP</b></p>
<p>is the next hop to which packets bound for the peer must be sent.</p>
<p><b>PLUTO_INTERFACE</b></p>
<p>is the name of the ipsec interface to be used.</p>
<p><b>PLUTO_ME</b></p>
<p>is the IP address of our host.</p>
<p><b>PLUTO_MY_CLIENT</b></p>
<p>is the IP address / count of our client subnet. If the client is just the host, this will be the host's own IP address / max (where max is 32 for IPv4 and 128 for IPv6).</p>
<p><b>PLUTO_MY_CLIENT_NET</b></p>
<p>is the IP address of our client net. If the client is just the host, this will be the host's own IP address.</p>
<p><b>PLUTO_MY_CLIENT_MASK</b></p>
<p>is the mask for our client net. If the client is just the host, this will be 255.255.255.255.</p>
<p><b>PLUTO_PEER</b></p>
<p>is the IP address of our peer.</p>
<p><b>PLUTO_PEER_CLIENT</b></p>
<p>is the IP address / count of the peer's client subnet. If the client is just the peer, this will be the peer's own IP address / max (where max is 32 for IPv4 and 128 for IPv6).</p>
<p><b>PLUTO_PEER_CLIENT_NET</b></p>
<p>is the IP address of the peer's client net. If the client is just the peer, this will be the peer's own IP address.</p>
<p><b>PLUTO_PEER_CLIENT_MASK</b></p>
<p>is the mask for the peer's client net. If the client is just the peer, this will be 255.255.255.255.</p>
<p><b>PLUTO_MY_PROTOCOL</b></p>
<p>lists the protocols allowed over this IPsec SA.</p>
<p><b>PLUTO_PEER_PROTOCOL</b></p>
<p>lists the protocols the peer allows over this IPsec SA.</p>
<p><b>PLUTO_MY_PORT</b></p>
<p>lists the ports allowed over this IPsec SA.</p>
<p><b>PLUTO_PEER_PORT</b></p>
<p>lists the ports the peer allows over this IPsec SA.</p>
<p><b>PLUTO_MY_ID</b></p>
<p>lists our id.</p>
<p><b>PLUTO_PEER_ID</b></p>
<p>lists our peer's id.</p>
<p><b>PLUTO_PEER_CA</b></p>
<p>lists the peer's CA.</p>
<p>All output sent by the script to stderr or stdout is logged. The script should return an exit status of 0 if and only if it succeeds.</p>
<p><b>pluto</b> waits for the script to finish and will not do any other processing while it is waiting. The script may assume that <b>pluto</b> will not change anything while the script runs. The script should avoid doing anything that takes much time and it should not issue any command that requires processing by <b>pluto</b>. Either of these activities could be performed by a background subprocess of the script.</p> <h2>OLD DESCRIPTION</h2>
<p>What follows is older documentation. Patches to overhaul it welcome.</p> <h3>Before Running Pluto</h3>
<p><b>pluto</b> runs as a daemon with userid root. Before running it, a few things must be set up.</p>
<p><b>pluto</b> requires a working IPsec stack.</p>
<p><b>pluto</b> supports multiple public networks (that is, networks that are considered insecure and thus need to have their traffic encrypted or authenticated). It discovers the public interfaces to use by looking at all interfaces that are configured (the <b>--interface</b> option can be used to limit the interfaces considered). It does this only when <i>whack</i> tells it to --listen, so the interfaces must be configured by then. The <b>--listen</b> can be used to limit listening on only 1 IP address of a certain interface. <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) with the <b>addr</b> option will show the name and status of each network interface.</p>
<p><b>pluto</b> requires a database of preshared secrets and RSA private keys. This is described in the <b>ipsec.secrets</b>(5). <b>pluto</b> is told of RSA public keys via <b>whack</b> commands. If the connection is Opportunistic, and no RSA public key is known, <i>pluto</i> will attempt to fetch RSA keys using the Domain Name System.</p> <h3>Setting up <i>XFRM</i> for <i>pluto</i></h3>
<p>No special requirements are necessary to use XFRM - it ships with all modern versions of Linux 2.4 and later.</p> <h3>ipsec.secrets file</h3>
<p>A <b>pluto</b> daemon and another IKE daemon (for example, another instance of <i>pluto</i>) must convince each other that they are who they are supposed to be before any negotiation can succeed. This authentication is accomplished by using either secrets that have been shared beforehand (manually) or by using RSA signatures. There are other techniques, but they have not been implemented in <i>pluto</i>.</p>
<p>The file /etc/ipsec.secrets is used to keep preshared secret keys and XAUTH passwords. RSA private keys, X.509 certificates, CRLs, OCSP and smartcards are handled via NSS. For debugging, there is an argument to the <i>pluto</i> command to use a different file. This file is described in <b>ipsec.secrets</b>(5).</p> <h3>Running Pluto</h3>
<p>To fire up the daemon, just type <i>pluto</i> (be sure to be running as the superuser). The default IKE port number is 500, the UDP port assigned by IANA for IKE Daemons. <b>pluto</b> must be run by the superuser to be able to use the UDP 500 port. If pluto is told to enable NAT-Traversal, then UDP port 4500 is also taken by pluto to listen on.</p>
<p>Pluto supports different IPstacks on different operating systems. This can be configured using one of the options <b>--use-netkey</b> (Linux), <b>--use-bsdkame</b> (BSD). On startup, pluto might also read the <b>protostack=</b> option to select the IPsec stack to use if <b>--config /etc/ipsec.conf</b> is given as argument to pluto. If both <b>--use-XXX</b> and <b>--config /etc/ipsec.conf</b> are specified, the last command line argument specified takes precedence.</p>
<p>Pluto supports RFC 3947 NAT-Traversal. The allowed range behind the NAT routers is submitted using the <b>--virtual-private</b> option. See <b>ipsec.conf</b>(5) for the syntax. The option <b>--force-keepalive</b> forces the sending of the <i>keep-alive packets</i>, which are send to prevent the NAT router from closing its port when there is not enough traffic on the IPsec connection. The <b>--keep-alive</b> sets the delay (in seconds) of these keep-alive packets. The newer NAT-T standards support <i>port floating</i>, and Libreswan enables this per default.</p>
<p>Pluto supports the use of X.509 certificates and sends certificates when needed. Pluto uses NSS for all X.509 related data, including CAcerts, certs, CRLs and private keys. The <i>Certificate Revocation Lists</i> can also be retrieved from an URL. The option <b>--crlcheckinterval</b> sets the time between checking for CRL expiration and issuing new fetch commands. Pluto logs a warning if no valid CRL was loaded or obtained for a connection. If <b>--crl-strict</b> is given, the connection will be rejected until a valid CRL has been loaded.</p>
<p>Pluto can also use helper children to off-load cryptographic operations. This behavior can be fine tuned using the <b>--nhelpers</b>. Pluto will start <i>(n-1)</i> of them, where <i>n</i> is the number of CPU's you have (including hypherthreaded CPU's). A value of <i>0</i> forces pluto to do all operations in the main process. A value of <i>-1</i> tells pluto to perform the above calculation. Any other value forces the number to that amount.</p>
<p>Pluto uses the NSS crypto library as its random source. Some government Three Letter Agency requires that pluto reads 440 bits from /dev/random and feed this into the NSS RNG before drawing random from the NSS library, despite the NSS library itself already seeding its internal state. As this process can block pluto for an extended time, the default is to not perform this redundant seeding. The <b>--seedbits</b> option can be used to specify the number of bits that will be pulled from /dev/random and seeded into the NSS RNG. This can also be accomplished by specifying seedbits in the &quot;config setup&quot; section of ipsec.conf. This option should not be used by most people.</p>
<p><b>pluto</b> attempts to create a lockfile with the name /run/pluto/pluto.pid. If the lockfile cannot be created, <b>pluto</b> exits - this prevents multiple <b>pluto</b>s from competing Any &quot;leftover&quot; lockfile must be removed before <i>pluto</i> will run. <i>pluto</i> writes its PID into this file so that scripts can find it. This lock will not function properly if it is on an NFS volume (but sharing locks on multiple machines doesn't make sense anyway).</p>
<p><b>pluto</b> then forks and the parent exits. This is the conventional &quot;daemon fork&quot;. It can make debugging awkward, so there is an option to suppress this fork. In certain configurations, pluto might also launch helper programs to assist with DNS queries or to offload cryptographic operations.</p>
<p>All logging, including diagnostics, is sent to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) with facility=authpriv; it decides where to put these messages (possibly in /var/log/secure or /var/log/auth.log). Since this too can make debugging awkward, the option <b>--stderrlog</b> is used to steer logging to stderr.</p>
<p>Alternatively, <b>--logfile</b> can be used to send all logging information to a specific file.</p>
<p>Once <b>pluto</b> is started, it waits for requests from <b>whack</b>.</p> <h3>Pluto's Internal State</h3>
<p>To understand how to use <b>pluto</b>, it is helpful to understand a little about its internal state. Furthermore, the terminology is needed to decipher some of the diagnostic messages.</p>
<p>Pluto supports <i>food groups</i> for Opportunistic IPsec. The policies for these are located in /etc/ipsec.d/policies, or another directory as specified by <b>--ipsecdir</b>.</p>
<p>Pluto supports X.509 Certificates. All certificate handling is done using the NSS library and all certificate material is stored in an NSS database in /var/lib/ipsec/nss or another directory as specified by <b>--nssdir</b>.</p>
<p>Pluto may core dump. It will normally do so into the current working directory. You can specify the --coredir option for pluto, or specify the dumpdir= option in ipsec.conf.</p>
<p>If you are investigating a potential memory leak in pluto, start pluto with the --leak-detective option. Before the leak causes the system or pluto to die, shut down pluto in the regular way. pluto will display a list of leaks it has detected.</p>
<p>If you are investigating a potential use-after-free or double-free in pluto, first build pluto with USE_EFENCE=true and then start pluto with --efence-protect. See <b>efence</b>(2) and EF_PROTECT_BELOW and EF_PROTECT_FREE.</p>
<p>The <i>(potential) connection</i> database describes attributes of a connection. These include the IP addresses of the hosts and client subnets and the security characteristics desired. <b>pluto</b> requires this information (simply called a connection) before it can respond to a request to build an SA. Each connection is given a name when it is created, and all references are made using this name.</p>
<p>During the IKE exchange to build an SA, the information about the negotiation is represented in a <i>state object</i>. Each state object reflects how far the negotiation has reached. Once the negotiation is complete and the SA established, the state object remains to represent the SA. When the SA is terminated, the state object is discarded. Each State object is given a serial number and this is used to refer to the state objects in logged messages.</p>
<p>Each state object corresponds to a connection and can be thought of as an instantiation of that connection. At any particular time, there may be any number of state objects corresponding to a particular connection. Often there is one representing an ISAKMP SA and another representing an IPsec SA.</p>
<p><i>XFRM</i> requires no special routing.</p>
<p>Each connection may be routed, and must be while it has an IPsec SA. The connection specifies the characteristics of the route: the interface on this machine, the &quot;gateway&quot; (the nexthop), and the peer's client subnet. Two connections may not be simultaneously routed if they are for the same peer's client subnet but use different interfaces or gateways (<b>pluto</b>'s logic does not reflect any advanced routing capabilities).</p>
<p>When <b>pluto</b> needs to install a route for a connection, it must make sure that no conflicting route is in use. If another connection has a conflicting route, that route will be taken down, as long as there is no IPsec SA instantiating that connection. If there is such an IPsec SA, the attempt to install a route will fail.</p>
<p>There is an exception. If <b>pluto</b>, as Responder, needs to install a route to a fixed client subnet for a connection, and there is already a conflicting route, then the SAs using the route are deleted to make room for the new SAs. The rationale is that the new connection is probably more current. The need for this usually is a product of Road Warrior connections (these are explained later; they cannot be used to initiate).</p>
<p>When <b>pluto</b> needs to install an eroute for an IPsec SA (for a state object), first the state object's connection must be routed (if this cannot be done, the eroute and SA will not be installed). If a conflicting eroute is already in place for another connection, the eroute and SA will not be installed (but note that the routing exception mentioned above may have already deleted potentially conflicting SAs). If another IPsec SA for the same connection already has an eroute, all its outgoing traffic is taken over by the new eroute. The incoming traffic will still be processed. This characteristic is exploited during rekeying.</p> <h3>Old Examples</h3>
<p>It would be normal to start <b>pluto</b> in one of the system initialization scripts. It needs to be run by the superuser. Generally, no arguments are needed. To run in manually, the superuser can simply type</p>
<p><b>ipsec pluto</b></p>
<p>The command will immediately return, but a <i>pluto</i> process will be left running, waiting for requests from <b>whack</b> or a peer.</p>
<p>Using <b>whack</b>, several potential connections would be described:</p>
<p>ipsec whack --name silly --host 127.0.0.1 --to --host 127.0.0.2 --ikelifetime 900 --ipseclifetime 800 --keyingtries 3</p>
<p>Since this silly connection description specifies neither encryption, authentication, nor tunneling, it could only be used to establish an ISAKMP SA.</p>
<p>ipsec whack --name conn_name --host 10.0.0.1 --client 10.0.1.0/24 --to --host 10.0.0.2 --client 10.0.2.0/24 --encrypt</p>
<p>This is something that must be done on both sides. If the other side is <b>pluto</b>, the same <i>whack</i> command could be used on it (the command syntax is designed to not distinguish which end is ours).</p>
<p>Now that the connections are specified, <i>pluto</i> is ready to handle requests and replies via the public interfaces. We must tell it to discover those interfaces and start accepting messages from peers:</p>
<p>ipsec whack --listen</p>
<p>If we don't immediately wish to bring up a secure connection between the two clients, we might wish to prevent insecure traffic. The routing form asks <b>pluto</b> to cause the packets sent from our client to the peer's client to be routed through the ipsec0 device; if there is no SA, they will be discarded:</p>
<p>ipsec whack --route conn_name</p>
<p>Finally, we are ready to get <b>pluto</b> to initiate negotiation for an IPsec SA (and implicitly, an ISAKMP SA):</p>
<p>ipsec whack --initiate --name conn_name</p>
<p>A small log of interesting events will appear on standard output (other logging is sent to syslog).</p>
<p><b>whack</b> can also be used to terminate <b>pluto</b> cleanly, tearing down all SAs that it has negotiated.</p>
<p>ipsec whack --shutdown</p>
<p>Notification of any IPSEC SA deletion, but not ISAKMP SA deletion is sent to the peer. Unfortunately, such Notification is not reliable. Furthermore, <b>pluto</b> itself ignores Notifications.</p> <h3>XAUTH</h3>
<p>If <b>pluto</b> needs additional authentication, such as defined by the XAUTH specifications, then it may ask <b>whack</b> to prompt the operator for username or passwords. Typically, these will be entered interactively. A GUI that wraps around <b>whack</b> may look for the 041 (username) or 040 (password) prompts, and display them to the user.</p>
<p>For testing purposes, the options <b>--xauthuser</b> <i>user</i> <b>--xauthpass</b> <i>pass</i> may be be given prior to the <b>--initiate</b> to provide responses to the username and password prompts.</p> <h3>Rekeying</h3>
<p>When an SA that was initiated by <i>pluto</i> has only a bit of lifetime left, <i>pluto</i> will initiate the creation of a new SA. This applies to ISAKMP and IPsec SAs. The rekeying will be initiated when the SA's remaining lifetime is less than the rekeymargin plus a random percentage, between 0 and rekeyfuzz, of the rekeymargin.</p>
<p>Similarly, when an SA that was initiated by the peer has only a bit of lifetime left, <b>pluto</b> will try to initiate the creation of a replacement. To give preference to the initiator, this rekeying will only be initiated when the SA's remaining lifetime is half of rekeymargin. If rekeying is done by the responder, the roles will be reversed: the responder for the old SA will be the initiator for the replacement. The former initiator might also initiate rekeying, so there may be redundant SAs created. To avoid these complications, make sure that rekeymargin is generous.</p>
<p>One risk of having the former responder initiate is that perhaps none of its proposals is acceptable to the former initiator (they have not been used in a successful negotiation). To reduce the chances of this happening, and to prevent loss of security, the policy settings are taken from the old SA (this is the case even if the former initiator is initiating). These may be stricter than those of the connection.</p>
<p><b>pluto</b> will not rekey an SA if that SA is not the most recent of its type (IPsec or ISAKMP) for its potential connection. This avoids creating redundant SAs.</p>
<p>The random component in the rekeying time (rekeyfuzz) is intended to make certain pathological patterns of rekeying unstable. If both sides decide to rekey at the same time, twice as many SAs as necessary are created. This could become a stable pattern without the randomness.</p>
<p>Another more important case occurs when a security gateway has SAs with many other security gateways. Each of these connections might need to be rekeyed at the same time. This would cause a high peek requirement for resources (network bandwidth, CPU time, entropy for random numbers). The rekeyfuzz can be used to stagger the rekeying times.</p>
<p>Once a new set of SAs has been negotiated, <i>pluto</i> will never send traffic on a superseded one. Traffic will be accepted on an old SA until it expires.</p> <h3>Selecting a Connection When Responding: Road Warrior Support</h3>
<p>When <b>pluto</b> receives an initial Main Mode message, it needs to decide which connection this message is for. It picks based solely on the source and destination IP addresses of the message. There might be several connections with suitable IP addresses, in which case one of them is arbitrarily chosen. (The ISAKMP SA proposal contained in the message could be taken into account, but it is not.)</p>
<p>The ISAKMP SA is negotiated before the parties pass further identifying information, so all ISAKMP SA characteristics specified in the connection description should be the same for every connection with the same two host IP addresses. At the moment, the only characteristic that might differ is authentication method.</p>
<p>Up to this point, all configuring has presumed that the IP addresses are known to all parties ahead of time. This will not work when either end is mobile (or assigned a dynamic IP address for other reasons). We call this situation &quot;Road Warrior&quot;. It is fairly tricky and has some important limitations, most of which are features of the IKE protocol.</p>
<p>Only the initiator may be mobile: the initiator may have an IP number unknown to the responder. When the responder doesn't recognize the IP address on the first Main Mode packet, it looks for a connection with itself as one end and <i>%any</i> as the other. If it cannot find one, it refuses to negotiate. If it does find one, it creates a temporary connection that is a duplicate except with the <i>%any</i> replaced by the source IP address from the packet; if there was no identity specified for the peer, the new IP address will be used.</p>
<p>When <b>pluto</b> is using one of these temporary connections and needs to find the preshared secret or RSA private key in <i>ipsec.secrets</i>, and the connection specified no identity for the peer, <i>%any</i> is used as its identity. After all, the real IP address was apparently unknown to the configuration, so it is unreasonable to require that it be used in this table.</p>
<p>Part way into the Phase 1 (Main Mode) negotiation using one of these temporary connection descriptions, <i>pluto</i> will receive an Identity Payload. At this point, <b>pluto</b> checks for a more appropriate connection, one with an identity for the peer that matches the payload and would use the same keys as so far used for authentication. If it finds one, it will switch to using this better connection (or a temporary one derived from this, if it has <i>%any</i> for the peer's IP address). It may even turn out that no connection matches the newly discovered identity, including the current connection; if so, <b>pluto</b> terminates negotiation.</p>
<p>Unfortunately, if preshared secret authentication is being used, the Identity Payload is encrypted using this secret, so the secret must be selected by the responder without knowing this payload. This limits there to being at most one preshared secret for all Road Warrior systems connecting to a host. RSA Signature authentication does not require that the responder knows how to select the initiator's public key until after the initiator's Identity Payload is decoded (using the responder's private key, so that must be preselected).</p>
<p>When <b>pluto</b> is responding to a Quick Mode negotiation via one of these temporary connection descriptions, it may well find that the subnets specified by the initiator don't match those in the temporary connection description. If so, it will look for a connection with matching subnets, its own host address, a peer address of <i>%any</i> and matching identities. If it finds one, a new temporary connection is derived from this one and used for the Quick Mode negotiation of IPsec SAs. If it does not find one, <b>pluto</b> terminates negotiation.</p>
<p>Be sure to specify an appropriate nexthop for the responder to send a message to the initiator: <b>pluto</b> has no way of guessing it (if forwarding isn't required, use an explicit <i>%direct</i> as the nexthop and the IP address of the initiator will be filled in; the obsolete notation 0.0.0.0 is still accepted).</p>
<p><b>pluto</b> has no special provision for the initiator side. The current (possibly dynamic) IP address and nexthop must be used in defining connections. These must be properly configured each time the initiator's IP address changes. <i>pluto</i> has no mechanism to do this automatically.</p>
<p>Although we call this Road Warrior Support, it could also be used to support encrypted connections with anonymous initiators. The responder's organization could announce the preshared secret that would be used with unrecognized initiators and let anyone connect. Of course the initiator's identity would not be authenticated.</p>
<p>If any Road Warrior connections are supported, <i>pluto</i> cannot reject an exchange initiated by an unknown host until it has determined that the secret is not shared or the signature is invalid. This must await the third Main Mode message from the initiator. If no Road Warrior connection is supported, the first message from an unknown source would be rejected. This has implications for ease of debugging configurations and for denial of service attacks.</p>
<p>Although a Road Warrior connection must be initiated by the mobile side, the other side can and will rekey using the temporary connection it has created. If the Road Warrior wishes to be able to disconnect, it is probably wise to set <b>--keyingtries</b> to 1 in the connection on the non-mobile side to prevent it trying to rekey the connection. Unfortunately, there is no mechanism to unroute the connection automatically.</p> <h3>Debugging</h3>
<p><b>pluto</b> accepts several optional arguments, useful mostly for debugging. Except for <b>--interface</b>, each should appear at most once.</p>
<p><b>--interface </b><b></b><i>interfacename</i></p>
<p>Specifies that the named real public network interface should be considered. The interface name specified should not be <b>ipsec</b><i>N</i>. If the option doesn't appear, all interfaces are considered. To specify several interfaces, use the option once for each. One use of this option is to specify which interface should be used when two or more share the same IP address.</p>
<p><b>--ikeport </b><b></b><i>port-number</i></p>
<p>Changes the UDP port that <i>pluto</i> will use (default, specified by IANA: 500).</p>
<p><b>--rundir </b><b></b><i>/run/pluto</i></p>
<p>Directory to store control socket, <i>pluto.ctl</i>, the socket through which <b>whack</b> communicates with <b>pluto</b>. <i>pluto.pid</i> is the lockfile to prevent multiple <b>pluto</b> instances. The default is /run/pluto).</p>
<p><b>--secretsfile </b><b></b><i>file</i></p>
<p>Specifies the file for authentication secrets (default: /etc/ipsec.secrets). This name is subject to &quot;globbing&quot; as in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), so every file with a matching name is processed. Quoting is generally needed to prevent the shell from doing the globbing.</p>
<p><b>--nofork</b></p>
<p>Disable &quot;daemon fork&quot; (default is to fork). In addition, after the lock file and control socket are created, print the line &quot;Pluto initialized&quot; to standard out.</p>
<p><b>--uniqueids</b></p>
<p>If this option has been selected, whenever a new ISAKMP SA is established, any connection with the same Peer ID but a different Peer IP address is unoriented (causing all its SAs to be deleted). This helps clean up dangling SAs when a connection is lost and then regained at another IP address.</p>
<p><b>--force-busy</b></p>
<p>If this option has been selected, pluto will be forced to be &quot;busy&quot;. In this state, which happens when there is a Denial of Service attack, will force pluto to use cookies before accepting new incoming IKE packets. Cookies are send and required in ikev1 Aggressive Mode and in ikev2. This option is mostly used for testing purposes, but can be selected by paranoid administrators as well.</p>
<p><b>--stderrlog</b></p>
<p>Log goes to standard out (default is to use <b>syslogd</b>(8)).</p>
<p><b>pluto</b> is willing to produce a prodigious amount of debugging information. There are several classes of debugging output, and <i>pluto</i> may be directed to produce a selection of them. All lines of debugging output are prefixed with &quot;|&quot; to distinguish them from normal diagnostic messages.</p>
<p>When <b>pluto</b> is invoked, it may be given arguments to specify which debug classes to output. The current options are:</p>
<p><b>--debug help</b> (whack only)</p>
<p>List the debugging classes recognised by <i>pluto</i>.</p>
<p><b>--debug none</b></p>
<p>Disable logging for all debugging classes.</p>
<p><b>--debug base</b></p>
<p>Enable debug-logging.</p>
<p><b>--debug cpu-usage</b></p>
<p>Enable cpu-usage logging.</p>
<p><b>--debug </b><b></b><i>class</i>, <b>--no-debug </b><b></b><i>class</i>, <b>--debug no-</b><b></b><i>class</i></p>
<p>Enable (disable) logging of the specified debugging <i>class</i> (<b>--debug help</b> lists debugging classes supported by this version of <b>pluto</b>).</p>
<p>The debug form of the <b>whack</b> command will change the selection in a running <i>pluto</i>. If a connection name is specified, the flags are added whenever <i>pluto</i> has identified that it is dealing with that connection. Unfortunately, this is often part way into the operation being observed.</p>
<p>For example, to start <b>pluto</b> with both <i>base</i> and <i>cpu-usage</i> debug-logging enabled:</p>
<p><b>ipsec pluto --debug base --debug cpu-usage</b></p>
<p>To later change this <b>pluto</b> to disable <i>base</i> debug-logging use either:</p>
<p><b>ipsec whack --no-debug base</b></p>
<p>or:</p>
<p><b>ipsec whack --debug none --debug cpu-usage</b></p> <h3>Impairing</h3>
<p><b>pluto</b> and <i>whack</i> accept several optional arguments that alter (impair) correct behaviour.</p>
<p>These options are solely intended for use by developers when testing <b>pluto</b>.</p>
<p><b>--impair help</b> (whack only)</p>
<p>List all the behaviours that can be altered (impaired).</p>
<p><b>--impair list</b> (whack only)</p>
<p>List all the behaviours that are currently altered (impaired).</p>
<p><b>--impair none</b></p>
<p>Disable all altered (impaired) behaviours.</p>
<p><b>--impair </b><b></b><i>behaviour</i>, <b>--impair </b><b></b><i>behaviour</i><b>:</b><b></b><i>how</i>, <b>--no-impair </b><b></b><i>behaviour</i></p>
<p>Alter (impair) <b>pluto</b> inducing the (possibly erroneous) <i>behaviour</i>.</p> <h3>Pluto's Behaviour When Things Go Wrong</h3>
<p>When <b>pluto</b> doesn't understand or accept a message, it just ignores the message. It is not yet capable of communicating the problem to the other IKE daemon (in the future it might use Notifications to accomplish this in many cases). It does log a diagnostic.</p>
<p>When <b>pluto</b> gets no response from a message, it resends the same message (a message will be sent at most three times). This is appropriate: UDP is unreliable.</p>
<p>When pluto gets a message that it has already seen, there are many cases when it notices and discards it. This too is appropriate for UDP.</p>
<p>Combine these three rules, and you can explain many apparently mysterious behaviours. In a <b>pluto</b> log, retrying isn't usually the interesting event. The critical thing is either earlier (<b>pluto</b> got a message that it didn't like and so ignored, so it was still awaiting an acceptable message and got impatient) or on the other system (<i>pluto</i> didn't send a reply because it wasn't happy with the previous message).</p> <h3>Notes</h3>
<p>Each IPsec SA is assigned an SPI, a 32-bit number used to refer to the SA. The IKE protocol lets the destination of the SA choose the SPI. The range 0 to 0xFF is reserved for IANA. <i>Pluto</i> also avoids choosing an SPI in the range 0x100 to 0xFFF, leaving these SPIs free for manual keying. Remember that the peer, if not <b>pluto</b>, may well chose SPIs in this range.</p> <h3>Policies</h3>
<p>This catalogue of policies may be of use when trying to configure <b>pluto</b> and another IKE implementation to interoperate.</p>
<p>In Phase 1, only Main Mode is supported. We are not sure that Aggressive Mode is secure. For one thing, it does not support identity protection. It may allow more severe Denial Of Service attacks.</p>
<p>No Informational Exchanges are supported. These are optional and since their delivery is not assured, they must not matter. It is the case that some IKE implementations won't interoperate without Informational Exchanges, but we feel they are broken.</p>
<p>No Informational Payloads are supported. These are optional, but useful. It is of concern that these payloads are not authenticated in Phase 1, nor in those Phase 2 messages authenticated with <a href="/docs/linux/man/3-hash/">HASH</a>(3).</p>
<p>•</p>
<p>Diffie Hellman Group MODP 1536 (5) is supported. Groups MODP768 and MODP 1024 (1 and 2) are not supported because those are too weak.</p>
<p>•</p>
<p>Host authentication can be done by RSA Signatures or Pre-Shared Secrets.</p>
<p>•</p>
<p>TODO! This information is outdated. 3DES CBC (Cypher Block Chaining mode) is the only encryption supported, both for ISAKMP SAs and IPSEC SAs.</p>
<p>•</p>
<p>MD5 and SHA1 hashing are supported for packet authentication in both kinds of SAs.</p>
<p>•</p>
<p>The ESP, AH, or AH plus ESP are supported. If, and only if, AH and ESP are combined, the ESP need not have its own authentication component. The selection is controlled by the --encrypt and --authenticate flags.</p>
<p>•</p>
<p>Each of these may be combined with IPCOMP Deflate compression, but only if the potential connection specifies compression.</p>
<p>•</p>
<p>The IPSEC SAs may be tunnel or transport mode, where appropriate. The --tunnel flag controls this when <i>pluto</i> is initiating.</p>
<p>•</p>
<p>When responding to an ISAKMP SA proposal, the maximum acceptable lifetime is eight hours. The default is one hour. There is no minimum. The --ikelifetime flag controls this when <i>pluto</i> is initiating.</p>
<p>•</p>
<p>When responding to an IPSEC SA proposal, the maximum acceptable lifetime is one day. The default is eight hours. There is no minimum. The --ipseclifetime flag controls this when <b>pluto</b> is initiating.</p>
<p>•</p>
<p>PFS is acceptable, and will be proposed if the --pfs flag was specified. The DH group proposed will be the same as negotiated for Phase 1.</p> <h2>SIGNALS</h2>
<p><b>pluto</b> responds to <b>SIGHUP</b> by issuing a suggestion that ``<i>whack</i> --listen'' might have been intended.</p>
<p><b>pluto</b> exits when it receives <b>SIGTERM</b>.</p> <h2>EXIT STATUS</h2>
<p><b>pluto</b> normally forks a daemon process, so the exit status is normally a very preliminary result.</p>
<p>0</p>
<p>means that all is OK so far.</p>
<p>1</p>
<p>means that something was wrong.</p>
<p>10</p>
<p>means that the lock file already exists.</p>
<p>If <b>whack</b> detects a problem, it will return an exit status of 1. If it received progress messages from <b>pluto</b>, it returns as status the value of the numeric prefix from the last such message that was not a message sent to syslog or a comment (but the prefix for success is treated as 0). Otherwise, the exit status is 0.</p> <h2>FILES</h2>
<p>/run/pluto/pluto.pid /run/pluto/pluto.ctl /etc/ipsec.secrets /dev/urandom</p> <h2>ENVIRONMENT</h2>
<p>pluto does not use any environment variables</p> <h2>SEE ALSO</h2>
<p>The rest of the Libreswan distribution, in particular <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8).</p>
<p><b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8) is designed to make using <b>pluto</b> more pleasant. Use it!</p>
<p><b>ipsec.secrets</b>(5) describes the format of the secrets file.</p>
<p>For more information on IPsec, the mailing list, and the relevant documents, see:</p>
<p><i></i><b>https://datatracker.ietf.org/wg/ipsecme/charter/</b></p>
<p>At the time of writing, the latest IETF IKE RFC is:</p>
<p>RFC 7296 Internet Key Exchange Protocol Version 2 (IKEv2)</p>
<p>The Libreswan web site <i></i><b>https://libreswan.org</b> and the mailing lists described there.</p>
<p>The Libreswan wiki <i></i><b>https://libreswan.org/wiki</b> includes documentation.</p>
<p>The Libreswan list of implemented RFCs <i></i><b>https://libreswan.org/wiki/Implemented_Standards</b>.</p> <h2>HISTORY</h2>
<p>This code is released under the GPL terms. See the accompanying files CHANGES COPYING and CREDITS.* for more details.</p>
<p>Detailed history (including FreeS/WAN and Openswan) can be found in the docs/ directory.</p> <h2>BUGS</h2>
<p>Please see &lt;<b>https://github.com/libreswan/libreswan/issues</b>&gt; for a list of currently known bugs and missing features.</p>
<p>Bugs should be reported to the &lt;swan-dev@lists.libreswan.org&gt; mailing list.</p> <h2>AUTHOR</h2>
<p>Paul Wouters, Andrew Cagney</p>
