---
title: "NET_CreateDatagramSocket(3)"
name: "net_createdatagramsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_createdatagramsocket/"
description: "NET_CreateDatagramSocket – Create and bind a new datagram socket."
---

<p>NET_CreateDatagramSocket – Create and bind a new datagram socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_DatagramSocket * NET_CreateDatagramSocket(NET_Address *addr, Uint16 port, SDL_PropertiesID props);
#define NET_PROP_DATAGRAM_SOCKET_REUSEADDR_BOOLEAN         "NET.datagram_socket.reuseaddr"
#define NET_PROP_DATAGRAM_SOCKET_ALLOW_BROADCAST_BOOLEAN   "NET.datagram_socket.allow_broadcast"</code></pre><h2>DESCRIPTION</h2>
<p>Datagram sockets follow different rules than stream sockets. They are not a reliable stream of bytes but rather packets, they are not limited to talking to a single other remote system, they do not maintain a single &quot;connection&quot; that can be dropped, and they are more nimble about network failures at the expense of being more complex to use. What makes sense for your app depends entirely on what your app is trying to accomplish.</p>
<p>Generally the idea of a datagram socket is that you send data one chunk (&quot;packet&quot;) at a time to any address you want, and it arrives whenever it gets there, even if later packets get there first, and maybe it doesn't get there at all, and you don't know when anything of this happens by default.</p>
<p>This function creates a new datagram socket.</p>
<p>This function does not block, and is not asynchronous, as the system can decide immediately if it can create a socket or not. If this returns success, you can immediately start talking to the network.</p>
<p>You can specify an address to listen for connections on; this address must be local to the system, and probably one returned by <b>NET_GetLocalAddresses</b>(), but almost always you just want to specify NULL here, to listen on any address available to the app.</p>
<p>If you need to bind to a specific port (like a server), you should specify it in the <b>port</b> argument; datagram servers should do this, so they can be reached at a well-known port. If you only plan to initiate communications (like a client), you should specify 0 and let the system pick an unused port. Only one process can bind to a specific port at a time, so if you aren't acting as a server, you should choose 0. Datagram sockets can send individual packets to any port, so this just declares where data will arrive for your socket.</p>
<p>Datagram sockets don't employ any protocol (above the UDP level), so they can talk to apps that aren't using SDL_net, but if you want to speak any protocol beyond arbitrary packets of bytes, such as WebRTC, you'll have to implement that yourself on top of the stream socket.</p>
<p>Unlike BSD sockets or WinSock, you specify the port as a normal integer; you do not have to byteswap it into &quot;network order,&quot; as the library will handle that for you.</p>
<p>The caller may supply properties to customize behavior. This is optional, and a value of zero for <b>props</b> will request defaults for all properties.</p>
<p>These are the supported properties:</p>
<p>• <b>NET_PROP_DATAGRAM_SOCKET_REUSEADDR_BOOLEAN</b>: true if the socket should be created even if a previous socket has recently used this address. For various reasons, networks prefer that there be some delay between apps reusing the same address, but this can be problematic when iterating quickly, for software development purposes or just restarting a crashed service. This property defaults to true (although it should be noted that, at the operating system level, this defaults to false!). If this property is false and the OS feels that not enough time has elapsed, socket creation will fail and this function will report an error.</p>
<p>• <b>NET_PROP_DATAGRAM_SOCKET_ALLOW_BROADCAST_BOOLEAN</b>: true if the socket should allow broadcasting. At the lower level, this will set <b>SO_BROADCAST</b> for IPv4 sockets, to allow sending to the subnet's broadcast address at the OS level. For IPv6, it'll join the all-nodes link-local multicast group, ff02::1, allowing sending and receiving there, more or less simulating the usual IPv4 broadcast semantics. Other protocols take similar approaches. If you do not intend to send or receive broadcast packets on this socket, set this property to false, or omit it, as it defaults to false. Note: IPv4 will still be able to receive broadcast packets without this option, but IPv6 will not. Also see notes about sending to a broadcast address in <b>NET_SendDatagram</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>addr</i></dt> 
<dd>the local address to listen for connections on, or NULL to listen on all available local addresses.</dd> 
<dt><i>port</i></dt> 
<dd>the port on the local address to listen for connections on, or zero for the system to decide.</dd> 
<dt><i>props</i></dt> 
<dd>properties of the new socket. Specify zero for defaults.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>NET_DatagramSocket</b>, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetLocalAddresses</b>(3), <b>NET_DestroyDatagramSocket</b>(3)</p>
