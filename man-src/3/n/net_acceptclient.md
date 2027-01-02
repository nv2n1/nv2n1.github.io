---
title: "NET_AcceptClient(3)"
name: "net_acceptclient"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_acceptclient/"
description: "NET_AcceptClient – Create a stream socket for the next pending client connection."
---

<p>NET_AcceptClient – Create a stream socket for the next pending client connection.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
bool NET_AcceptClient(NET_Server *server, NET_StreamSocket **client_stream);</code></pre><h2>DESCRIPTION</h2>
<p>When a client connects to a server, their connection will be pending until the server _accepts_ the connection. Once accepted, the server will be given a stream socket to communicate with the client, and they can send data to, and receive data from, each other.</p>
<p>Unlike <b>NET_CreateClient</b>, stream sockets returned from this function are already connected and do not have to wait for the connection to complete, as server acceptance is the final step of connecting.</p>
<p>This function does not block. If there are no new connections pending, this function will return true (for success, but <b>*client_stream</b> will be set to NULL. This is not an error and a common condition the app should expect. In fact, this function should be called in a loop until this condition occurs, so all pending connections are accepted in a single batch.</p>
<p>If you want the server to sleep until there's a new connection, you can use <b>NET_WaitUntilInputAvailable</b>().</p>
<p>When done with the newly-accepted client, you can disconnect and dispose of the stream socket by calling <b>NET_DestroyStreamSocket</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>server</i></dt> 
<dd>the server object to check for pending connections.</dd> 
<dt><i>client_stream</i></dt> 
<dd>Will be set to a new stream socket if a connection was pending, NULL otherwise.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success (even if no new connections were pending), false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same server from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different servers at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WaitUntilInputAvailable</b>(3), <b>NET_DestroyStreamSocket</b>(3)</p>
