---
title: "NET_CreateClient(3)"
name: "net_createclient"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_createclient/"
description: "NET_CreateClient – Begin connecting a socket as a client to a remote server."
---

<p>NET_CreateClient – Begin connecting a socket as a client to a remote server.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_StreamSocket * NET_CreateClient(NET_Address *address, Uint16 port, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>Each <b>NET_StreamSocket</b> represents a single connection between systems. Usually, a client app will have one connection to a server app on a different computer, and the server app might have many connections from different clients. Each of these connections communicate over a separate stream socket.</p>
<p>Connecting is an asynchronous operation; this function does not block, and will return before the connection is complete. One has to then use <b>NET_WaitUntilConnected</b>() or <b>NET_GetConnectionStatus</b>() to see when the operation has completed, and if it was successful.</p>
<p>Once connected, you can read and write data to the returned socket. Stream sockets are a mode of _reliable_ transmission, which means data will be received as a stream of bytes in the order you sent it. If there are problems in transmission, the system will deal with protocol negotiation and retransmission as necessary, transparent to your app, but this means until data is available in the order sent, the remote side will not get any new data. This is the tradeoff vs datagram sockets, where data can arrive in any order, or not arrive at all, without waiting, but the sender will not know.</p>
<p>Stream sockets don't employ any protocol (above the TCP level), so they can connect to servers that aren't using SDL_net, but if you want to speak any protocol beyond an abritrary stream of bytes, such as HTTP, you'll have to implement that yourself on top of the stream socket.</p>
<p>This function will fail if <b>address</b> is not finished resolving.</p>
<p>When you are done with this connection (whether it failed to connect or not), you must dispose of it with <b>NET_DestroyStreamSocket</b>().</p>
<p>Unlike BSD sockets or WinSock, you specify the port as a normal integer; you do not have to byteswap it into &quot;network order,&quot; as the library will handle that for you.</p>
<p>There are currently no extra properties for creating a client, so <b>props</b> should be zero. A future revision of SDL_net may add additional (optional) properties.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>the address of the remote server to connect to.</dd> 
<dt><i>port</i></dt> 
<dd>the port on the remote server to connect to.</dd> 
<dt><i>props</i></dt> 
<dd>properties of the new client. Specify zero for defaults.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>NET_StreamSocket</b>, pending connection, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WaitUntilConnected</b>(3), <b>NET_GetConnectionStatus</b>(3), <b>NET_DestroyStreamSocket</b>(3)</p>
