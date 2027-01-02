---
title: "NET_WaitUntilInputAvailable(3)"
name: "net_waituntilinputavailable"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_waituntilinputavailable/"
description: "NET_WaitUntilInputAvailable – Block on multiple sockets until at least one has data available."
---

<p>NET_WaitUntilInputAvailable – Block on multiple sockets until at least one has data available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
int NET_WaitUntilInputAvailable(void **vsockets, int numsockets, Sint32 timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This is a complex function that most apps won't need, but it could be used to implement a more efficient server or i/o thread in some cases.</p>
<p>This allows you to give it a list of objects and wait for new input to become available on any of them. The calling thread is put to sleep until such a time.</p>
<p>The following things can be specified in the <b>vsockets</b> array, cast to <b>void *</b>:</p>
<p>• <b>NET_Server</b> (reports new input when a connection is ready to be accepted with <b>NET_AcceptClient</b>())</p>
<p>• <b>NET_StreamSocket</b> (reports new input when the remote end has sent more bytes of data to be read with <b>NET_ReadFromStreamSocket</b>, or if the socket finished making its initial connection).</p>
<p>• <b>NET_DatagramSocket</b> (reports new input when a new packet arrives that can be read with <b>NET_ReceiveDatagram</b>).</p>
<p>This function takes a timeout value, represented in milliseconds, of how long to wait for resolution to complete. Specifying a timeout of -1 instructs the library to wait indefinitely, and a timeout of 0 just checks the current status and returns immediately.</p>
<p>This returns the number of items that have new input, but it does not tell you which ones; since access to them is non-blocking, you can just try to read from each of them and see which are ready. If nothing is ready and the timeout is reached, this returns zero. On error, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>vsockets</i></dt> 
<dd>an array of pointers to various objects that can be waited on, each cast to a void pointer.</dd> 
<dt><i>numsockets</i></dt> 
<dd>the number of pointers in the <b>vsockets</b> array.</dd> 
<dt><i>timeout</i></dt> 
<dd>Number of milliseconds to wait for new input to become available. -1 to wait indefinitely, 0 to check once without waiting.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of items that have new input, or -1 on error.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateDatagramSocket</b>(3), <b>NET_SendDatagram</b>(3), <b>NET_ReceiveDatagram</b>(3)</p>
