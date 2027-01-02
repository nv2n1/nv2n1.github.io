---
title: "NET_CreateServer(3)"
name: "net_createserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_createserver/"
description: "NET_CreateServer – Create a server, which listens for connections to accept."
---

<p>NET_CreateServer – Create a server, which listens for connections to accept.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Server * NET_CreateServer(NET_Address *addr, Uint16 port, SDL_PropertiesID props);
#define NET_PROP_SERVER_REUSEADDR_BOOLEAN     "NET.server.reuseaddr"</code></pre><h2>DESCRIPTION</h2>
<p>An app that initiates connection to a remote computer is called a &quot;client,&quot; and the thing the client connects to is called a &quot;server.&quot;</p>
<p>Servers listen for and accept connections from clients, which spawns a new stream socket on the server's end, which it can then send/receive data on.</p>
<p>Use this function to create a server that will accept connections from other systems.</p>
<p>This function does not block, and is not asynchronous, as the system can decide immediately if it can create a server or not. If this returns success, you can immediately start accepting connections.</p>
<p>You can specify an address to listen for connections on; this address must be local to the system, and probably one returned by <b>NET_GetLocalAddresses</b>(), but almost always you just want to specify NULL here, to listen on any address available to the app.</p>
<p>After creating a server, you get stream sockets to talk to incoming client connections by calling <b>NET_AcceptClient</b>().</p>
<p>Stream sockets don't employ any protocol (above the TCP level), so they can accept connections from clients that aren't using SDL_net, but if you want to speak any protocol beyond an abritrary stream of bytes, such as HTTP, you'll have to implement that yourself on top of the stream socket.</p>
<p>Unlike BSD sockets or WinSock, you specify the port as a normal integer; you do not have to byteswap it into &quot;network order,&quot; as the library will handle that for you.</p>
<p>The caller may supply properties to customize behavior. This is optional, and a value of zero for <b>props</b> will request defaults for all properties.</p>
<p>These are the supported properties:</p>
<p>• <b>NET_PROP_SERVER_REUSEADDR_BOOLEAN</b>: true if the server should be created even if a previous server has recently used this address. For various reasons, networks prefer that there be some delay between apps reusing the same address, but this can be problematic when iterating quickly, for software development purposes or just restarting a crashed service. This property defaults to true (although it should be noted that, at the operating system level, this defaults to false!). If this property is false and the OS feels that not enough time has elapsed, server creation will fail and this function will report an error.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>addr</i></dt> 
<dd>the _local_ address to listen for connections on, or NULL.</dd> 
<dt><i>port</i></dt> 
<dd>the port on the local address to listen for connections on.</dd> 
<dt><i>props</i></dt> 
<dd>properties of the new server. Specify zero for defaults.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>NET_Server</b>, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetLocalAddresses</b>(3), <b>NET_AcceptClient</b>(3), <b>NET_DestroyServer</b>(3)</p>
