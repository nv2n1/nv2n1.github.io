---
title: "gensio_str_to_flowcontrol(3)"
name: "gensio_str_to_flowcontrol"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_str_to_flowcontrol/"
description: "gensio_control – Perform gensio-specific actions"
---

<p>gensio_control – Perform gensio-specific actions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_control(struct gensio *io, int depth, bool get,</b></dt> 
<dd><b>unsigned int option,</b> <br/> <b>char *data, gensiods *datalen);</b></dd> 
<dt><b>typedef void (*gensio_control_done)(struct gensio *io, int err,</b></dt> 
<dd><b>const char *buf, gensiods len,</b> <br/> <b>void *cb_data);</b></dd> 
<dt><b>int gensio_acontrol(struct gensio *io, int depth, bool get,</b></dt> 
<dd><b>unsigned int option,</b> <br/> <b>char *data, gensiods datalen,</b> <br/> <b>gensio_control_done done, void *cb_data,</b> <br/> <b>gensio_time *timeout);</b></dd> 
<dt><b>int gensio_acontrol_s(struct gensio *io, int depth, bool get,</b></dt> 
<dd><b>unsigned int option,</b> <br/> <b>char *data, gensiods *datalen,</b> <br/> <b>gensio_time *timeout);</b></dd> 
<dt><b>int gensio_acontrol_s_intr(struct gensio *io, int depth, bool get,</b></dt> 
<dd><b>unsigned int option,</b> <br/> <b>char *data, gensiods *datalen,</b> <br/> <b>gensio_time *timeout);</b></dd> 
<dt><b>const char *gensio_parity_to_str(unsigned int ival);</b></dt> 
 
<dt><b>int gensio_str_to_parity(char *sval);</b></dt> 
 
<dt><b>const char *gensio_flowcontrol_to_str(unsigned int ival);</b></dt> 
 
<dt><b>int gensio_str_to_flowcontrol(char *sval);</b></dt> 
 
<dt><b>const char *gensio_onoff_to_str(unsigned int ival);</b></dt> 
 
<dt><b>int gensio_str_to_onoff(char *sval);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_control</b> performs a gensio-specific operation on the gensio (if <i>depth</i> is 0) or one of its children ( <i>depth &gt; 0). If depth is</i> <i>GENSIO_CONTROL_DEPTH_ALL,</i> then call all the children with the data. <i>GE_NOTSUP</i> error returns from individual gensios are ignored in that case, but it will stop at the first error besides that. If depth is GENSIO_CONTROL_DEPTH_FIRST, it will return on the first gensio that doesn't return <i>GE_NOTSUP.</i> It returns <i>GE_NOTFOUND</i> if nothing handled it.</p>
<p>If you specify a depth &gt;= 0, and depth is greater than the number of gensios in the stack, this will return <i>GE_NOTFOUND.</i> This way you can know if you reached the bottom of the stack.</p>
<p>Most controls use normal strings for configuration, a control will be this way unless othersise specified. Some controls allow binary information to be passed.</p>
<p>If <i>get</i> is <i>GENSIO_CONTROL_GET</i> (true), attempt to fetch the option. You cannot use <i>GENSIO_CONTROL_DEPTH_ALL</i> with a fetch. To fetch an option, you must pass in data long enough to hold the output and set <i>datalen</i> to the number of bytes available in <i>data</i> for the output. It will return the length of the string (like strlen, not including the terminating nil) or binary data in <i>datalen.</i></p>
<p>An operation with <i>get</i> set to <i>GENSIO_CONTROL_SET</i> (false) is a set operation, it will set values or controls in the gensio. For string values, <i>datalen</i> is not used in a put operation or for determining the length of the input string in <i>data,</i> it must be a nil terminated string. For binary values, <i>datalen</i> must be provided.</p>
<p>All normal controls fetch data immediately and do not block.</p>
<p><b>gensio_acontrol</b> does a control that is asynchronous, meaning that it is not finished when the function returns. If it returns zero, the done callback will be called with the result when the operation completes. All asynchronous control options start with <b>GENSIO_ACONTROL_xxx.</b> Asynchronous controls do not allow GENSIO_CONTROL_DEPTH_ALL, they can only be called on a single gensio in the stack.</p>
<p><b>gensio_acontrol_s</b> does an asynchronous control, but waits until the operation completes using an os function waiter.</p>
<p>The timeout values on the acontrol functions is a hint to the code, it may or may not have any effect. It is not necessarily updated to the remaining time, either. For telnet, this updates the default time to wait for a result. For serialdev it has no effect, as those operations are immediate. It is ignored for ipmisol.</p>
<p>A get operation is alway indepotent (it won't change anything, so multiple calls will not have any effect on the state of the system). A get operation may or may not use information passed in <i>data,</i> and returns information in the <i>data</i> field.</p>
<p>If the output does not fit in a get operation, <i>datalen</i> is updated to where it would have been if it had enough bytes (one less than the total number of bytes required for string controls), but the output in <i>data</i> is truncated (and nil terminated if possible for string controls). This can be used to probe to see how long a buffer is required by passing in a zero <i>*datalen,</i> and then allocating <i>*datalen</i> (+ 1 for string gensios) and calling the function again with that data.</p>
<p>gensio control operations in <i>option</i> depend on the particular gensio. Below some are documented, but there may be other controls available. See the gensio documentation in gensio(5) for details.</p> <h3>GENSIO_CONTROL_NODELAY</h3>
<p>Set the enable/disable for any NAGLE type algorithms. For put the <i>data</i> should be a string &quot;1&quot; to disable delay, or &quot;0&quot; to enable delay. Return value from a get is a string &quot;1&quot; or &quot;0&quot;.</p> <h3>GENSIO_CONTROL_STREAMS</h3>
<p>Return information about incoming and outgoing streams for the gensio. This is read(get)-only and returns the value in the data in the form &quot;instream=&lt;n&gt;,ostream=&lt;n&gt;&quot;. Used by SCTP.</p> <h3>GENSIO_CONTROL_SEND_BREAK</h3>
<p>Request that a break be sent over the line (primarily for telnet).</p> <h3>GENSIO_CONTROL_GET_PEER_CERT_NAME</h3>
<p>Return the object from the certificate from the remote end. This is primarily for SSL and certauth so the application can validate the certificate's common name, but it can fetch any object from the certificate.</p>
<p>There are two ways to use this interface: fetch by index or fetch by object type.</p>
<p>To fetch by index, just pass in a number in the data, like &quot;0&quot; and it will fetch the value at that index.</p>
<p>To fetch by object type, pass in a number and the object type separated by a comma. The object type to fetch is SN (short name) or LN (long name) descriptor per /usr/include/openssl/object.h. Like &quot;CN&quot; or &quot;commonName&quot;. The index should be one less than the start search, you should use -1, for instance to fetch the first index.</p>
<p>The data returned is in the form: &quot;&lt;index&gt;,&lt;sn&gt;,&lt;value&gt;&quot;. Where sn is the short name.</p>
<p>In fetch by object type mode, there may be more than one of an object in a certificate, so this interface can handle that. just pass in the index returned by the first into the second call and it will start after that index. For instance, to fetch the first common name, do (with error checking removed for clarity):</p>
<dl> 
 
<dd>strcpy(data, &quot;-1,CN&quot;); <br/> gensio_control(io, 0, true, data, &amp;len)</dd>
</dl>
<p>Say it returns &quot;3,CN,MyName.org&quot; You would use</p>
<dl> 
 
<dd>strcpy(data, &quot;3,CN&quot;); <br/> gensio_control(io, 0, true, data, &amp;len)</dd>
</dl>
<p>to get the next common name, which might be &quot;4,CN,MyName2.org&quot;. You get an GE_NOTFOUND at the end.</p>
<p>Returns <i>GE_NOCERT if there is no remote certificate,</i> <i>GE_CERTINVAL</i> if the passed in object name is not valid, and <i>GE_NOTFOUND</i> if the object was not available in the certificate.</p> <h3>GENSIO_CONTROL_CERT_AUTH</h3>
<p>Set the certificate authority file to the string in <i>data.</i> If it ends in '/', it is assumed to be a directory, otherwise it is assumed to be a file. This generally must be done before authorization is done, generally before open or in the <i>GENSIO_EVENT_PRECERT_VERIFY</i> event (see gensio_event(3) for details).</p> <h3>GENSIO_CONTROL_USERNAME</h3>
<p>Get/set the username for the gensio, generally the username sent from the client end on a certauth gensio. This is always a string.</p> <h3>GENSIO_CONTROL_PASSWORD</h3>
<p>Get/set the password for the gensio, generally the password sent from the client end on a certauth gensio. This is always a string. On the server side this will only be available in the <i>GENSIO_EVENT_PASSWORD_VERIFY</i> event. and is cleared outside of that.</p> <h3>GENSIO_CONTROL_2FA</h3>
<p>Get/set the 2-factor auth data for the gensio, generally the data sent from the client end on a certauth gensio. This is non-nil terminated binary data, generally. On the server side this will only be available in the GENSIO_EVENT_PASSWORD_VERIFY event or the <i>GENSIO_2FA_VERIFY</i> event and is cleared outside of that.</p> <h3>GENSIO_CONTROL_SERVICE</h3>
<p>On a client, set the service data passed by the gensio to the server. On a server, et the service sent from the gensio client, generally available on a certauth server. Returns <i>GE_DATAMISSING</i> if a service was not sent.</p>
<p>This is a binary control, so arbitrary data can be passed in the service.</p> <h3>GENSIO_CONTROL_CERT</h3>
<p>Get the full certificate in text form sent from the other end.</p> <h3>GENSIO_CONTROL_CERT_FINGERPRINT</h3>
<p>Get the fingerprint for the certificate from the other end.</p> <h3>GENSIO_CONTROL_ENVIRONMENT</h3>
<p>Set the environment pointer for an exec. For pty and stdio connecter gensios. The data is a pointer to an argv array (char * const envp[])</p> <h3>GENSIO_CONTROL_ARGS</h3>
<p>Set the arguments for an exec. For pty and stdio connecter gensios. The data is a pointer to an argv array (char * const argv[])</p> <h3>GENSIO_CONTROL_MAX_WRITE_PACKET</h3>
<p>On a packet gensio, return the maximum packet size that can be sent. Any write of this amount or less will be sent as a single message that will be delivered as one read on the other end, or it will not be sent at all (zero-byte send count).</p> <h3>GENSIO_CONTROL_EXIT_CODE</h3>
<p>On a stdio connectors and pty gensios, the exit code of the process that ran. This is only valid after close has completed. An integer string is returned.</p> <h3>GENSIO_CONTROL_KILL_TASK</h3>
<p>Attempt to terminate the task. The passed in string is converted (strtol) to an integer, if if it non-zero, a forced kill (kill -9) is done, otherwise a normal terminate is done.</p> <h3>GENSIO_CONTROL_WAIT_TASK</h3>
<p>On a stdio connectors and pty gensios, do a waitpid on the process. If it has closed, this will return success and the exit code in the string. Otherwise it will return GE_NOTREADY.</p> <h3>GENSIO_CONTROL_ADD_MCAST</h3>
<p>On UDP/AX25 gensios, add a multicast/UI address that the gensio will receive packets on.</p> <h3>GENSIO_CONTROL_DEL_MCAST</h3>
<p>On UDP/AX25 gensios, delete a multicast/UI address that the gensio will receive packets on.</p> <h3>GENSIO_CONTROL_GET_MCAST</h3>
<p>On AX25 gensios, return the given UI address. The <i>data</i> string passed in should be the string representation of a the number (like created with snprintf()) for the particular index you want to fetch. If you specify a number larger than the number of open listen sockets, <i>GE_NOTFOUND</i> is returned. The return data is a string holding the address.</p> <h3>GENSIO_CONTROL_MCAST_LOOP</h3>
<p>On UDP connections, sets whether multicast packets sent on the socket will be received by the same machine. Takes/returns string boolean &quot;true&quot; or &quot;false&quot;. Defaults to false.</p> <h3>GENSIO_CONTROL_MCAST_TTL</h3>
<p>Sets the multicast time-to-live. Takes/returns a string integer. The default is 1, meaning multicast stays in the local network. Increasing this value increases the number of hops over multicast routers a send packet will traverse.</p> <h3>GENSIO_CONTROL_LADDR</h3>
<p>Return the local address for the connection. Only for network connections or sound devices.</p>
<p>For network devices, since a single gensio may have more than one local address, this control provides a means to tell which one. The <i>data</i> string passed in should be the string representation of a the number (like created with snprintf()) for the particular index you want to fetch. If you specify a number larger than the number of open listen sockets, <i>GE_NOTFOUND</i> is returned. The return data is a string holding the address.</p>
<p>Note that a single fetched string may contain more than one address. These will be separated by semicolons. In some cases addresses may change dynamically (like with SCTP), so you get a single set of addresses.</p>
<p>For sound devices, pass in &quot;in&quot; or &quot;out&quot; in the string to get the full card number or name that uniquely identifies the sound card.</p> <h3>GENSIO_CONTROL_ADD_LADDR</h3>
<p>For an AX25 gensio, add the given listen address to the addresses that will accept connections for the gensio.</p> <h3>GENSIO_CONTROL_DEL_LADDR</h3>
<p>For an AX25 gensio, delete the given listen address to the addresses that will accept connections for the gensio. This is the address string, not the instance number.</p> <h3>GENSIO_CONTROL_RADDR</h3>
<p>Like <b>GENSIO_CONTROL_LADDR</b> but gets the remote addresses on a gensio. The gensio may need to be open. This is only implemented on bottom-level gensios, like serialdev, network interfaces, echo, file, ipmisol, etc.</p> <h3>GENSIO_CONTROL_RADDR_BIN</h3>
<p>Return the binary remote address for the given gensio. Only implemented for network gensios and pty.</p> <h3>GENSIO_CONTROL_LPORT</h3>
<p>Return the local port for the connection. Only for network connections. This is useful if you pass in &quot;0&quot; for the port to let the OS chose; you can get the actual port chosen.</p> <h3>GENSIO_CONTROL_CLOSE_OUTPUT</h3>
<p>Close writing to the gensio, but leave reading along. This is only for stdio gensios; it lets you close stdin to the subprogram without affecting the subprogram's stdout.</p> <h3>GENSIO_CONTROL_CONNECT_ADDRESS_STR</h3>
<p>Return the address the connection was made to. For SCTP. <b>gensio_raddr_to_str()</b> returns all the remote addresses in SCTP's current state. This will return the addresses that the original connectx was done to.</p> <h3>GENSIO_CONTROL_REMOTE_ID</h3>
<p>Return some sort of remote id for what is on the other end of the connection. Not implemented for most gensios, only for getting the pid on a pty and stdio and the file descriptor on serialdev.</p> <h3>GENSIO_CONTROL_AUX_DATA</h3>
<p>Return auxiliary sent on the connection. On certauth, this will be sent to the remote end and be available for them.</p> <h3>GENSIO_CONTROL_REM_AUX_DATA</h3>
<p>Return auxiliary received from the other end of the connection. On certauth, this will be received from the remote end.</p> <h3>GENSIO_CONTROL_IOD</h3>
<p>Used to get the IOD pointer for the gensio as a raw pointer. For gensios that have more than one IOD, the string you pass in will be a string number representing which IOD, &quot;0&quot; for the first (stdin), &quot;1&quot; for the second (stdout), and &quot;2&quot; for the third, (stderr).</p> <h3>GENSIO_CONTROL_EXTRAINFO</h3>
<p>This enables extra info to be returned on a received UDP packet. If this is set to non-zero (normal string like &quot;1&quot; passed in), extra fields will be added to the auxdata in received packets. These field are: &quot;daddr:&lt;address&gt;&quot; with the destination address from the packet and &quot;ifidx:&lt;n&gt;&quot; with the integer interface index the packet was received on.</p> <h3>GENSIO_CONTROL_ENABLE_OOB</h3>
<p>Out of band (OOB) data is disabled by default on all gensios and setting this to non-zero (normal string like &quot;1&quot; passed in) will enable it. Note that you should only set this on the gensio you are directly communicating with, it is used between some gensios.</p> <h3>GENSIO_CONTROL_WIN_SIZE</h3>
<p>For pty gensios, sets the window size of the virtual window. The value is a string with four values separated by &quot;:&quot;. The first two are the number of rows and number of columns. The second two are number of horizontal pixels and number of vertical pixels. The pixel values are currently ignored by windows. pixel values do not have to be given, if there are less than 4 values, pixels values are ignored and set to zero. datalen is ignored.</p> <h3>GENSIO_CONTROL_START_DIR</h3>
<p>For pty and stdio gensios (that start another program), this will cause the new program to run in the given directory instead of the current directory.</p> <h3>GENSIO_CONTROL_IN_RATE , GENSIO_CONTROL_OUT_RATE</h3>
<p>For sound gensios, return the sample rate for the gensio for input or output.</p> <h3>GENSIO_CONTROL_IN_BUFSIZE , GENSIO_CONTROL_OUTBUFSIZE</h3>
<p>For sound gensios, return the buffer size in bytes for input our output. The data will be delivered to upper layer in chunks of this size.</p> <h3>GENSIO_CONTROL_IN_NR_CHANS , GENSIO_CONTROL_OUT_NR_CHANS</h3>
<p>For sound gensios, return the number of channels for the interface for input or output.</p> <h3>GENSIO_CONTROL_IN_FORMAT , GENSIO_CONTROL_OUT_FORMAT</h3>
<p>For sound gensios, return the format of the user data. Like &quot;float&quot;, &quot;int16be&quot;, etc.</p> <h3>GENSIO_CONTROL_DRAIN_COUNT</h3>
<p>The amount of data left to be transmitted. For sound, this is in frames.</p>
<p>For ax25, this is the number of pending sent frames. If you pass in a &quot;0&quot;, it will count frames for the current connection. If you pass in &quot;1&quot;, it will count frames for all connections.</p>
<p>For network gensios, this is the number of unacked bytes in the transmit queue, or number of bytes in the receive queue, on the local side.</p> <h3>GENSIO_CONTROL_DRAIN_TIMEOUT</h3>
<p>Set or get the drain timeout for the gensio. This the same as the <b>drain_timeout</b> parameter given when a gensio is created. This does not have any meaning for gensios that do not queue output data in them, but for those that do, this sets the time (in milliseconds) that the gensio will wait for the data to drain before shutting down with pending data. If you set this to a negative value, it will wait forever, which is the default. Though not really forever, some lower layer is going to time out and shut the connection down before you reach this.</p> <h3>SERIAL PORT CONTROLS</h3>
<p>The following set various serial port values.</p>
<p>On the client these set the value or request the value from the other end. When getting the data value is not used. When setting the data value is a string with a number or setting. The response in the done callback reports a string with the set value (which may be different than the requested value) in the same format as the request.</p>
<p>On the server these are used to respond to a client event. The done callback is ignored.</p>
<p>GENSIO_ACONTROL_SER_BAUD <br/> is the baud rate as a number. For instance, setting to &quot;1200&quot; sets 1200 baud. Not all gensio support all baud rates.</p>
<p>GENSIO_ACONTROL_SER_DATASIZE <br/> is the datasize, a number from &quot;5&quot; to &quot;8&quot;. Not all gensio support all data sizes.</p>
<p>GENSIO_ACONTROL_SER_PARITY <br/> sets the parity, one of &quot;none&quot;, &quot;odd&quot;, &quot;even&quot;, &quot;mark&quot; or &quot;space&quot;. You can use <b>gensio_parity_to_str</b> and <b>gensio_str_to_parity</b> to convert between the string and numeric values. <b>gensio_parity_to_str</b> returns NULL if the number isn't value, <b>gensio_str_to_parity</b> returns -1 if the string is not valid.</p>
<p>GENSIO_ACONTROL_SER_STOPBITS <br/> sets the number of stop bits, &quot;1&quot;, or &quot;2&quot;.</p>
<p>GENSIO_ACONTROL_SER_FLOWCONTROL <br/> sets the flow control type, one of &quot;none&quot;, &quot;xonxoff&quot;, or &quot;rtscts&quot;. You can use <b>gensio_flowcontrol_to_str</b> and <b>gensio_str_to_flowcontrol</b> to convert between the string and numeric values. <b>gensio_flowcontrol_to_str</b> returns NULL if the number isn't value, <b>gensio_str_to_flowcontrol</b> returns -1 if the string is not valid.</p>
<p>GENSIO_ACONTROL_SER_IFLOWCONTROL <br/> sets the input flow state, one of &quot;none&quot;, &quot;dcd&quot;, &quot;dtr&quot;, or &quot;dsr&quot;. You use the same conversion functions as <b>GENSIO_ACONTROL_SER_FLOWCONTROL</b> for converting between strings and integers.</p>
<p>GENSIO_ACONTROL_SER_SBREAK <br/> Enables or disables the break condition on a serial port. One of &quot;on&quot; or &quot;off&quot;. You can use <b>gensio_onoff_to_str</b> and <b>gensio_str_to_onoff</b> to convert between the string and numeric values. <b>gensio_onoff_to_str</b> returns NULL if the number isn't value, <b>gensio_str_to_onoff</b> returns -1 if the string is not valid.</p>
<p>GENSIO_ACONTROL_SER_DTR <br/> Enables or disables the DTR line on a serial port. One of &quot;on&quot; or &quot;off&quot;. See GENSIO_ACONTROL_SER_SBREAK for string/integer conversions.</p>
<p>GENSIO_ACONTROL_SER_RTS <br/> Enables or disables the RTS line on a serial port. One of &quot;on&quot; or &quot;off&quot;. See GENSIO_ACONTROL_SER_SBREAK for string/integer conversions.</p>
<p>GENSIO_ACONTROL_SER_CTS <br/> Enables or disables the CTS line on a serial port. One of &quot;on&quot; or &quot;off&quot;. ipmisol only. See GENSIO_ACONTROL_SER_SBREAK for string/integer conversions.</p>
<p>GENSIO_ACONTROL_SER_DCD_DSR <br/> Enables or disables the DCD and DTR lines on a serial port. One of &quot;on&quot; or &quot;off&quot;. ipmisol only. See GENSIO_ACONTROL_SER_SBREAK for string/integer conversions.</p>
<p>GENSIO_ACONTROL_SER_RI <br/> Enables or disables the RI line on a serial port. One of &quot;on&quot; or &quot;off&quot;. ipmisol only. See GENSIO_ACONTROL_SER_SBREAK for string/integer conversions.</p>
<p>GENSIO_ACONTROL_SER_SIGNATURE <br/> Fetches or reports the rfc2217 signature for a serial port. This is an arbitrary string. telnet only.</p>
<p>GENSIO_ACONTROL_SER_FLUSH <br/> Sends a flush to the other end and gets the response.</p>
 <h3>SERIAL PORT REPORT MASKS</h3>
<p>These set (on the client) the mask used to monitor various lines on a serial ports. The bits set will be the ones reported in the corresponding events. These are numbers in strings, you bitwise or the values together.</p>
<p>GENSIO_ACONTROL_SER_SET_MODEMSTATE_MASK <br/> Set the modemstate mask on the other end and get the response. Values to or together are: GENSIO_SER_MODEMSTATE_CTS, GENSIO_SER_MODEMSTATE_DSR, GENSIO_SER_MODEMSTATE_RI, GENSIO_SER_MODEMSTATE_CD.</p>
<p>When you set the modemstate mask, it should always send the current modemstate up.</p>
<p>GENSIO_ACONTROL_SER_SET_LINESTATE_MASK <br/> Set the linestate mask on the other end and get the response. Values to or together are: GENSIO_SER_LINESTATE_DATA_READY, GENSIO_SER_LINESTATE_OVERRUN_ERR, GENSIO_SER_LINESTATE_PARITY_ERR, GENSIO_SER_LINESTATE_FRAMING_ERR, GENSIO_SER_LINESTATE_BREAK, GENSIO_SER_LINESTATE_XMIT_HOLD_EMPTY, GENSIO_SER_LINESTATE_XMIT_SHIFT_EMPTY, GENSIO_SER_LINESTATE_TIMEOUT_ERR.</p>
<p>The RFC2217 spec talks about sending the linestate mask back, but that really doesn't make any sense. These are events, not states. So currently that's not done, but it may change in the future.</p>
 <h3>SENDING STATE STATUS TO THE OTHER END</h3>
<p>If you are a telnet server, you can use these to send modemstate and linestate information to the remote end.</p>
<p>GENSIO_CONTROL_SER_SEND_MODEMSTATE <br/> Send a modemstate message to the other end. In addition to the ones listed for GENSIO_CONTROL_SER_AMODEMSTATE_MASK, you also have bits that tell if the value changed from the last report: GENSIO_SER_MODEMSTATE_CTS_CHANGED, GENSIO_SER_MODEMSTATE_DSR_CHANGED, GENSIO_SER_MODEMSTATE_RI_CHANGED, GENSIO_SER_MODEMSTATE_CD_CHANGED.</p>
<p>GENSIO_CONTROL_SER_SEND_LINESTATE <br/> Send a linestate message to the other end.</p>
 <h3>OTHER SERIAL PORT OPERATIONS</h3>
<p>This is a set of other operations that can be performed on a serial port.</p>
<p>GENSIO_CONTROL_SER_FLOWCONTROL_STATE</p>
<p>GENSIO_CONTROL_SER_SEND_BREAK <br/> requests a serial break (of arbitrary length) be sent. The value is not used.</p>
 <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5)</p>
