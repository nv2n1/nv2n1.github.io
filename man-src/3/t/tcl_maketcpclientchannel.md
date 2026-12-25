---
title: "tcl_maketcpclientchannel(3)"
name: "tcl_maketcpclientchannel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_maketcpclientchannel/"
description: "Tcl_OpenTcpClient, Tcl_MakeTcpClientChannel, Tcl_OpenTcpServer – procedures to open channels using TCP sockets"
---

<p>Tcl_OpenTcpClient, Tcl_MakeTcpClientChannel, Tcl_OpenTcpServer – procedures to open channels using TCP sockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt; 
Tcl_Channel
Tcl_OpenTcpClient(interp, port, host, myaddr, myport, async)
Tcl_Channel
Tcl_MakeTcpClientChannel(sock)
Tcl_Channel
Tcl_OpenTcpServer(interp, port, myaddr, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter to use for error reporting. If non-NULL and an error occurs, an error message is left in the interpreter's result.</dd> 
<dt>int <i>port</i> (in)</dt> 
<dd>A port number to connect to as a client or to listen on as a server.</dd> 
<dt>const char <i>*host</i> (in)</dt> 
<dd>A string specifying a host name or address for the remote end of the connection.</dd> 
<dt>int <i>myport</i> (in)</dt> 
<dd>A port number for the client's end of the socket. If 0, a port number is allocated at random.</dd> 
<dt>const char <i>*myaddr</i> (in)</dt> 
<dd>A string specifying the host name or address for network interface to use for the local end of the connection. If NULL, a default interface is chosen.</dd> 
<dt>int <i>async</i> (in)</dt> 
<dd>If nonzero, the client socket is connected asynchronously to the server.</dd> 
<dt>ClientData <i>sock</i> (in)</dt> 
<dd>Platform-specific handle for client TCP socket.</dd> 
<dt>Tcl_TcpAcceptProc <i>*proc</i> (in)</dt> 
<dd>Pointer to a procedure to invoke each time a new connection is accepted via the socket.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These functions are convenience procedures for creating channels that communicate over TCP sockets. The operations on a channel are described in the manual entry for <b>Tcl_OpenFileChannel</b>.</p> <h3>TCL_OPENTCPCLIENT</h3>
<p><b>Tcl_OpenTcpClient</b> opens a client TCP socket connected to a <i>port</i> on a specific <i>host</i>, and returns a channel that can be used to communicate with the server. The host to connect to can be specified either as a domain name style name (e.g. <b>www.sunlabs.com</b>), or as a string containing the alphanumeric representation of its four-byte address (e.g. <b>127.0.0.1</b>). Use the string <b>localhost</b> to connect to a TCP socket on the host on which the function is invoked.</p>
<p>The <i>myaddr</i> and <i>myport</i> arguments allow a client to specify an address for the local end of the connection. If <i>myaddr</i> is NULL, then an interface is chosen automatically by the operating system. If <i>myport</i> is 0, then a port number is chosen at random by the operating system.</p>
<p>If <i>async</i> is zero, the call to <b>Tcl_OpenTcpClient</b> returns only after the client socket has either successfully connected to the server, or the attempted connection has failed. If <i>async</i> is nonzero the socket is connected asynchronously and the returned channel may not yet be connected to the server when the call to <b>Tcl_OpenTcpClient</b> returns. If the channel is in blocking mode and an input or output operation is done on the channel before the connection is completed or fails, that operation will wait until the connection either completes successfully or fails. If the channel is in nonblocking mode, the input or output operation will return immediately and a subsequent call to <b>Tcl_InputBlocked</b> on the channel will return nonzero.</p>
<p>The returned channel is opened for reading and writing. If an error occurs in opening the socket, <b>Tcl_OpenTcpClient</b> returns NULL and records a POSIX error code that can be retrieved with <b>Tcl_GetErrno</b>. In addition, if <i>interp</i> is non-NULL, an error message is left in the interpreter's result.</p>
<p>The newly created channel is not registered in the supplied interpreter; to register it, use <b>Tcl_RegisterChannel</b>. If one of the standard channels, <b>stdin</b>, <b>stdout</b> or <b>stderr</b> was previously closed, the act of creating the new channel also assigns it as a replacement for the standard channel.</p> <h3>TCL_MAKETCPCLIENTCHANNEL</h3>
<p><b>Tcl_MakeTcpClientChannel</b> creates a <b>Tcl_Channel</b> around an existing, platform specific, handle for a client TCP socket.</p>
<p>The newly created channel is not registered in the supplied interpreter; to register it, use <b>Tcl_RegisterChannel</b>. If one of the standard channels, <b>stdin</b>, <b>stdout</b> or <b>stderr</b> was previously closed, the act of creating the new channel also assigns it as a replacement for the standard channel.</p> <h3>TCL_OPENTCPSERVER</h3>
<p><b>Tcl_OpenTcpServer</b> opens a TCP socket on the local host on a specified <i>port</i> and uses the Tcl event mechanism to accept requests from clients to connect to it. The <i>myaddr</i> argument specifies the network interface. If <i>myaddr</i> is NULL the special address INADDR_ANY should be used to allow connections from any network interface. Each time a client connects to this socket, Tcl creates a channel for the new connection and invokes <i>proc</i> with information about the channel. <i>Proc</i> must match the following prototype:</p>
 <pre>typedef void <b>Tcl_TcpAcceptProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Channel <i>channel</i>,
        char *<i>hostName</i>,
        int <i>port</i>);</pre> <p>The <i>clientData</i> argument will be the same as the <i>clientData</i> argument to <b>Tcl_OpenTcpServer</b>, <i>channel</i> will be the handle for the new channel, <i>hostName</i> points to a string containing the name of the client host making the connection, and <i>port</i> will contain the client's port number. The new channel is opened for both input and output. If <i>proc</i> raises an error, the connection is closed automatically. <i>Proc</i> has no return value, but if it wishes to reject the connection it can close <i>channel</i>.</p>
<p><b>Tcl_OpenTcpServer</b> normally returns a pointer to a channel representing the server socket. If an error occurs, <b>Tcl_OpenTcpServer</b> returns NULL and records a POSIX error code that can be retrieved with <b>Tcl_GetErrno</b>. In addition, if the interpreter is non-NULL, an error message is left in the interpreter's result.</p>
<p>The channel returned by <b>Tcl_OpenTcpServer</b> cannot be used for either input or output. It is simply a handle for the socket used to accept connections. The caller can close the channel to shut down the server and disallow further connections from new clients.</p>
<p>TCP server channels operate correctly only in applications that dispatch events through <b>Tcl_DoOneEvent</b> or through Tcl commands such as <b>vwait</b>; otherwise Tcl will never notice that a connection request from a remote client is pending.</p>
<p>The newly created channel is not registered in the supplied interpreter; to register it, use <b>Tcl_RegisterChannel</b>. If one of the standard channels, <b>stdin</b>, <b>stdout</b> or <b>stderr</b> was previously closed, the act of creating the new channel also assigns it as a replacement for the standard channel.</p> <h2>PLATFORM ISSUES</h2>
<p>On Unix platforms, the socket handle is a Unix file descriptor as returned by the <b>socket</b> system call. On the Windows platform, the socket handle is a <b>SOCKET</b> as defined in the WinSock API.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_openfilechannel/">Tcl_OpenFileChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_registerchannel/">Tcl_RegisterChannel</a>(3tcl), vwait(3tcl)</p> <h2>KEYWORDS</h2>
<p>channel, client, server, socket, TCP</p>
